Mistral Document Extractor — estructura alineada al repo de ejemplo

Resumen
- Extrae contenido de documentos (Word, Excel, PDF) y lo convierte a JSON nativo unificado. Usa Mistral para estructuración opcional.

Requisitos
- Python 3.10+
- `MISTRAL_API_KEY` (si usas LLM)

Instalación rápida
- python -m venv .venv
- .venv\\Scripts\\activate
- pip install -r requirements.txt
- pip install -e .
- Configura `.env` o exporta `MISTRAL_API_KEY`.

Estructura (alineada al ejemplo)
- / (raíz)
  - README.md, requirements.txt, pyproject.toml
  - langgraph.json, TEMPLATE_CONSOLIDATION_GUIDE.md, Template_Consolidated_Structure.md
  - .gitignore, .env, __init__.py
  - tests/
  - tmp_files/
- src/
  - __init__.py
  - extractor/
    - __init__.py, cli.py, pipeline.py
    - config/
      - __init__.py, configuration.py, container.py
    - agents/
      - create_react_agent.py, create_supervisor.py
    - databases/
      - __init__.py (placeholder)
    - graph/
      - builder.py, state.py
      - nodes/
        - agent_ui.py, render_validation_report.py
        - supervisor_research_validation/
          - builder.py, state.py
          - nodes/ agent_extraction.py, agent_load.py, agent_reason.py, agent_vectorstore.py
    - models/
      - __init__.py, validation_data.py
    - services/
      - services.py (DocumentExtractionService), render_service.py
    - utils/
      - file_utils.py
    - ingestors/
      - base.py, registry.py, docx_ingestor.py, xlsx_ingestor.py, pdf_ingestor.py
    - llm/
      - mistral_client.py, prompts.py

Uso (CLI)
- python -m extractor.cli extract --input sample.docx --out output
- o: doc-extractor extract -i sample.docx -o output

Salida
- Un JSON por documento en `--out` y activos en `--out/assets`.

Patrones aplicados
- Strategy (ingestors), Factory (registry), Dependency Injection (container), Facade (servicio de extracción).

Siguientes pasos
- Añadir extracción de imágenes PDF y OCR opcional.
- Completar nodos/graph si se integra LangGraph.
