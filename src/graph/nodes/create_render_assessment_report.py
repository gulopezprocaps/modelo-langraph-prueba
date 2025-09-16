from langchain_core.runnables import RunnableConfig
from langgraph.types import Command
from src.graph.state import EPHIState
from docxtpl import DocxTemplate
from typing import List, Dict, Any
import logging
from pathlib import Path
from datetime import datetime
from langchain_core.messages import HumanMessage

logger = logging.getLogger(__name__)

class RenderAssessmentReport:
    def __init__(self):
        self.template_path = "./src/templates/ephi_template.docx"
    
    def _aggregate_context(self, context_list: List[Any]) -> Dict[str, Any]:
        aggregated: Dict[str, Any] = {}
        if not context_list:
            return aggregated
        
        for item in context_list:
            try:
                ctx = getattr(item, "context_for_set", {}) or {}
                if isinstance(ctx, dict):
                    aggregated.update(ctx)
                else:
                    print(f"Contexto no es un diccionario: {ctx}")
            except Exception as e:
                print(f"Error procesando contexto: {e}")
                continue
        return aggregated
    
    def run(self, state: EPHIState, config: RunnableConfig):
        """
        Ejecuta el renderizado del informe de evaluación del proveedor.

        Args:
            state: Estado actual con tags acumulados
            config: Configuración de ejecución

        Returns:
            Command con estado actualizado y finalización del flujo
        """
         # 1) Aplanar el contexto acumulado de todos los supervisores
        context_list = state.get("context_for_render", [])
        tags_map = self._aggregate_context(context_list)
        
        # 2) Agregar información básica del estado
        basic_context = {
            "tipo_material": state.get("tipo_material", ""),
            "nombre_material": state.get("nombre_material", ""),
            "codigo_material": state.get("codigo_material", ""),
            "producto_uso": state.get("producto_uso", ""),
            "codigo_producto": state.get("codigo_producto", ""),
            "paises_comercializacion": state.get("paises_comercializacion", ""),
        }
        
        # 3) Agregar conceptos de expertos
        expert_context = {
            "Aspectos_tecnicos": state.get("Aspectos_tecnicos", ""),
            "Aspectos_regulatorios": state.get("Aspectos_regulatorios", ""),
            "Aspectos_calidad_GxP": state.get("Aspectos_calidad_GxP", ""),
            "concepto_proveedor": state.get("concepto_proveedor", ""),
        }
        
        # 3) Combinar contexto básico con tags procesados
        final_context = {**basic_context, **tags_map, **expert_context}
        
        # 4) Renderizar y guardar
        tpl_path = Path(self.template_path)
        if not tpl_path.exists():
            logger.error(f"Plantilla no encontrada: {tpl_path}")
            return Command(
                update={
                    "messages": [
                        HumanMessage(
                            content=f"No se encontró la plantilla en {tpl_path}",
                            name="render_assessment_report",
                        )
                    ]
                },
                goto="__end__",
            )
        
        try:
            # Cargar plantilla y renderizar
            doc = DocxTemplate(str(tpl_path))
            doc.render(final_context)
            
            # Guardar archivo de salida
            out_dir = Path("output")
            out_dir.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            fname_out = out_dir / f"assessment_report_{timestamp}.docx"
            doc.save(str(fname_out))
            
            msg = f"Reporte de evaluación generado en: {fname_out}"
            logger.info(msg)
            
            return Command(
                update={
                    "messages": [HumanMessage(content=msg, name="render_assessment_report")],
                    "fname_out": str(fname_out),
                },
                goto="__end__",
            )
            
        except Exception as e:
            logger.exception("Error al renderizar el reporte de evaluación")
            return Command(
                update={
                    "messages": [
                        HumanMessage(
                            content=f"Error al renderizar el reporte: {e}",
                            name="render_assessment_report",
                        )
                    ]
                },
                goto="__end__",
            )
