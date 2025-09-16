"""Estado del subgrafo de investigación (placeholder)."""

from __future__ import annotations

from typing import List, Type
from pydantic import BaseModel
from langgraph.prebuilt.chat_agent_executor import AgentStateWithStructuredResponse
from src.graph.state import SupervisorResearchValidationOutput

class DocumentResearchSupervisorState(AgentStateWithStructuredResponse):
    """Estado global del sistema agentico"""
    set_name: str
    doc_path_list: List[str]
    data_extraction_model: Type[BaseModel]
    data_render_model: Type[BaseModel]
    structured_output_supervisor: Type[BaseModel]
    context_for_render: List[SupervisorResearchValidationOutput]
