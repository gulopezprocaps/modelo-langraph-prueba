"""Constructor del grafo principal (placeholder)."""

from __future__ import annotations
from langgraph.graph import StateGraph
from dotenv import load_dotenv

from src.graph.state import EPHIState
from src.graph.nodes import (
    EPHIAgentUI,
    document_research_supervisor_wrapper,
    RenderAssessmentReport
)

# Cargar variables de ambiente
load_dotenv()

# Crear el grafo principal
ephi_builder = StateGraph(EPHIState)

# Añadir nodos al grafo
ephi_builder.add_node("ephi_agent_ui", EPHIAgentUI().run)

ephi_builder.add_node("document_research_supervisor", document_research_supervisor_wrapper)

ephi_builder.add_node("render_assessment_report", RenderAssessmentReport().run)

## Añadir conexiones
ephi_builder.set_entry_point("ephi_agent_ui")

# Compilar grafo
ephi_graph = ephi_builder.compile()