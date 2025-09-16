from langchain_core.runnables import RunnableConfig
from langgraph.types import Command, Send
from langchain_core.messages import HumanMessage
from typing import Literal
from src.prompts.prompts_agent_ui import HUMAN_MESSAGE_PROMPT
from src.config.configuration import Configuration
from src.config.template_config import TEMPLATE_SETS

multiagent_configuration = Configuration()
template_sets = TEMPLATE_SETS

class EPHIAgentUI:
    def __init__(self):
        self.human_message_prompt = HUMAN_MESSAGE_PROMPT
    
    def run(self, config_overrides: dict | None = None) -> Command[Literal["document_research_supervisor"]]:
                
        return Command(
            update= {
                "messages": [HumanMessage(content="Inicio de proceso de investigación en documentos entregados.")],
            },
            goto = [
                Send(
                    "document_research_supervisor",
                    {
                        "messages": [
                            HumanMessage(
                                content= self.human_message_prompt.format(
                                    reglas_extraccion_razonamiento=template_sets[set_name]["human_message_prompt"],
                                    tags=template_sets[set_name]["tags"],
                                    doc_dir_list=template_sets[set_name]["doc_dir_list"]
                                )
                            )
                        ],
                        "set_name": set_name,
                        "doc_dir_list": template_sets[set_name]["doc_dir_list"],
                        "data_extraction_model": template_sets[set_name]["data_extraction_model"],
                        "structured_output_supervisor": template_sets[set_name]["structured_output_supervisor"],
                        "tags": template_sets[set_name]["tags"],
                    }
                )
                for set_name in template_sets.keys()
            ]
        )
