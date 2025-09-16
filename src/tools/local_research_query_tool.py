from __future__ import annotations
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import SKLearnVectorStore
from langchain_core.tools import tool
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


def _safe_k(store: SKLearnVectorStore, desired_k: int) -> int:
    """Devuelve min(desired_k, n_samples)."""
    try:
        n_samples = len(store._embeddings)  # atributo privado pero estable
    except Exception:
        # Fallback por si la implementación interna cambia:
        n_samples = getattr(store, "_neighbors", None)
        if isinstance(n_samples, int):
            pass
        else:
            n_samples = 0
    return max(0, min(desired_k, n_samples))


@tool
def local_research_query_tool(query: str, persist_path: str) -> str:
    """
    Consulta de documentos locales usando un retriever robusto.

    Ajusta automáticamente k y fetch_k para evitar:
        ValueError: Expected n_neighbors <= n_samples_fit …
    """
    if not persist_path:
        return "There is no provided documentation to search in."

    # 1. Cargamos el vectorstore
    store = SKLearnVectorStore(
        embedding=OpenAIEmbeddings(model="text-embedding-3-small"),
        persist_path=persist_path,
        serializer="parquet",
    )

    # 2. Calculamos cuántos vectores hay
    n_samples = _safe_k(store, 10)  # no importa el desired_k aquí
    if n_samples == 0:
        return "Vectorstore is empty – no documents to search."

    # 3. Secuencia de degradación: MMR(15) → MMR(n_samples) → similarity(4→1)
    search_plans = [
        ("mmr", 15),
        ("mmr", n_samples),
        ("similarity", min(4, n_samples)),
        ("similarity", 1),
    ]

    for search_type, desired_k in search_plans:
        k = _safe_k(store, desired_k)
        if k == 0:
            continue  # nada que buscar
        try:
            retriever = store.as_retriever(
                search_type=search_type,
                search_kwargs={
                    "k": k,
                    # en MMR conviene que fetch_k ≥ k
                    "fetch_k": max(k * 2, k) if search_type == "mmr" else k,
                },
            )
            relevant_docs = retriever.invoke(query)
            logger.debug("Retriever %s (k=%s) → %s docs", search_type, k, len(relevant_docs))
            break  # éxito
        except ValueError as e:
            logger.warning("Searcher %s (k=%s) failed: %s", search_type, k, e)
            continue
    else:
        return "Search failed – no retriever could be configured."

    # 4. Formateo del resultado
    if not relevant_docs:
        return "No relevant documents found."

    formatted = "\n\n".join(
        f"==DOCUMENT {i+1}==\n{doc.page_content}" for i, doc in enumerate(relevant_docs)
    )
    return formatted
