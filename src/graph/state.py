"""Estado global para el grafo (placeholder)."""

from __future__ import annotations
from langgraph.prebuilt.chat_agent_executor import AgentStateWithStructuredResponse
from typing import List, Annotated
from pydantic import Field, BaseModel
from typing import Dict, Any
import operator

class SupervisorResearchValidationOutput(BaseModel):
    set_name: str = Field(..., description="Name of the tag set")
    context_for_set: Dict[str, Any] = Field(..., description="Context for the tag set")

class EPHIState(AgentStateWithStructuredResponse):
    """Estado global del sistema agentico"""
    # Ingresado por el usuario
    tipo_material: str = Field(..., description="Tipo de material ingresado por el usuario")
    nombre_material: str = Field(..., description="Nombre de material ingresado por el usuario")
    codigo_material: str = Field(..., description="Código de material ingresado por el usuario")
    producto_uso: str = Field(..., description="Nombre de PT del material")
    codigo_producto: str = Field(..., description="Código de PT del material")
    paises_comercializacion: str = Field(..., description="Paises de comercialización")
    
    
    # Listado de Documentos de Entrada del sistema, documentos unicos
    dir_DMF: str = Field(..., description="Directorio del documento DMF segun la FDA")
    dir_DMF_sustitutito: str = Field(..., description="Directorio del documento DMF sustituto segun fabricante")
    dir_CEP: str = Field(..., description= "Directorio del certificado del cumplimiento con monografía Ph. Eur. según la EDQM (si aplica)")
    dir_et: str = Field(..., description= "Especificaciones técnicas del ingrediente activo")
    dir_ASMF: str = Field(..., description= "Directorio del Drug Master File segun la EMA")
    dir_ma: str = Field(..., description="Directorio del metodo analitico del Material")
    dir_ma_validacion: str = Field(..., description="Validación del Método Analítico (si aplica)")
    dir_monografia: str = Field(..., description="Directorio de la monografia segun aplique (USP/Ph. Eur./BP)")
    dir_msds: str = Field(..., description="Directorio del Material Safety Data Sheet del Material")
    dir_estandar_prim: str = Field(..., description="Certificado de estándar primario (si aplica)")
    dir_ra_ws: str = Field(..., description="Reporte analitico de working standar (si aplica)")
    dir_patente: str = Field(..., description="Documento de revisión de patentes (si aplica)")
    
     # --- Statements ---
    dir_stmt_gmp: str = Field(..., description="Statement de cumplimiento GMP")
    dir_stmt_impurezas_elem: str = Field(..., description="Declaración de impurezas elementales")
    dir_stmt_impurezas_elem_risk: str = Field(..., description="Análisis de riesgo de impurezas elementales")
    dir_stmt_solventes_residuales: str = Field(..., description="Declaración de solventes residuales")
    dir_stmt_solventes_residuales_risk: str = Field(..., description="Declaración de solventes residuales")
    dir_stmt_nitrosaminas: str = Field(..., description="Declaración / cuestionario de riesgo de nitrosaminas")
    dir_stmt_melamina: str = Field(..., description="Declaración de melamina del fabricante")
    dir_stmt_bse_tse: str = Field(..., description="Declaración de Encefalopatía Espongiforme Bovina (BSE)/Encefalopatías Espongiformes Transmisibles (TSE) del fabricante")
    dir_stmt_ogm: str = Field(..., description="Declaración de Organismos Genéticamente Modificados OGM)")
    dir_stmt_alergenos: str = Field(..., description="Declaración de alérgenos")
    dir_stmt_botanica: str = Field(..., description="Certificación botánica (si aplica)")
    dir_stmt_pesticidas: str = Field(..., description="Declaración de pesticidas (si aplica)")
    dir_stmt_debarment: str = Field(..., description="FDA Debarment List, carta del fabricante (si aplica a USA)")
    dir_stmt_compendio: str = Field(..., description="statements que contiene varios stataments")
    dir_stmt_3rd_parte_HACCP: str = Field(..., description="Certificaciones HACCP (si lo suministran)")
    dir_stmt_3rd_parte_FSSC: str = Field(..., description="Certificaciones FSSC 2200 (si lo suministran)")
          
     # Listado de Documentos de Entrada del sistema, varios documentos      
    dir_cofa: List[str] = Field(..., description="Listado de Certificados de Analisis del fabricante de 3 lotes diferentes")
    dir_ra: List[str] = Field(..., description="Listado de Reportes Analiticos de procaps correspondientes a los 3 lotes del cofa ")
    dir_stmt_3rd_parte_iso: List[str] = Field(..., description="Listado de Certificaciones de tercera parte de ISO (ej. ISO 9001/14001)")
       
    # Conceptos para implementar en el reporte
    Aspectos_tecnicos: str = Field(..., description="Concepto de Aspectos tecnicos")
    Aspectos_regulatorios: str = Field(..., description="Concepto de Aspectos regulatorios")
    Aspectos_calidad_GxP: str = Field(..., description="Concepto de Aspectos calidad GxP")
    concepto_proveedor: str = Field(..., description="Concepto proveedor")
    
    context_for_render: Annotated[List[SupervisorResearchValidationOutput], operator.add]
    fname_out: str = Field(..., description="Nombre del archivo de salida")
    
