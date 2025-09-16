from pydantic import BaseModel, Field
from typing import Literal, Optional, List

class ETs(BaseModel):
    parameter: str = Field(..., description="Name of the Parameter that defines a technical specification of the ingredient")
    specification: str = Field(..., description="Specification (could be a range, value, NMT, NLT, etc) in which the parameter should be to comply the technical specification of the ingredient")
    result: Optional[str] = Field(..., description="Evaluated physico-chemical parameter in the CofA.")
    analytical_reference: Optional[str] = Field(..., description="Analytical reference taken as a basis to define the technical specification. For example '<USP 4>'.")

class Set3ExtractionModel(BaseModel):
    ets_dmf: Optional[List[ETs]] = Field(..., description= "Physcochemical parameter list that defines the technical specification of the ingredient extracted from the DMF.")
    ets_dmf_sustitute: Optional[List[ETs]] = Field(..., description= "Physcochemical parameter list that defines the technical specification of the ingredient extracted from the sustitute DMF.")
    ets_cofa: Optional[List[ETs]] = Field(..., description= "Physcochemical parameter list that defines the technical specification of the ingredient extracted from the certificate of analysis.")
    ets_ra: Optional[List[ETs]] = Field(..., description= "Physcochemical parameter list that defines the technical specification of the ingredient extracted from the analytical report.")
    ets_ma: Optional[List[ETs]] = Field(..., description= "Physcochemical parameter list that defines the technical specification of the ingredient extracted from the analytical method.")

class Set3RenderModel(BaseModel):
    concepto_especificaciones_tecnicas: Literal["C", "NC", "NA"] = Field(..., description="Concepto de especificaciones tecnicas")
    obs_especificaciones_tecnicas: str = Field(..., description="Observaciones de especificaciones tecnicas")
    concepto_coa: Literal["C", "NC", "NA"] = Field(..., description="Concepto de COA")
    obs_coa: str = Field(..., description="Observaciones de COA")
    concepto_metodo_analitico: Literal["C", "NC", "NA"] = Field(..., description="Concepto del metodo analitico")
    obs_metodo_analitico: str = Field(..., description="Observaciones del método analítico")
    concepto_muestras_lotes: Literal["C", "NC", "NA"] = Field(..., description="Concepto de muestras/lotes")
    obs_muestras_lotes: str = Field(..., description="Observaciones de muestras/lotes")

class Set3StructuredOutputSupervisor(BaseModel):
    concepto_especificaciones_tecnicas: Literal["C", "NC", "NA"] = Field(..., description="Concepto de especificaciones tecnicas")
    obs_especificaciones_tecnicas: str = Field(..., description="Observaciones de especificaciones tecnicas")
    concepto_coa: Literal["C", "NC", "NA"] = Field(..., description="Concepto de COA")
    obs_coa: str = Field(..., description="Observaciones de COA")
    concepto_metodo_analitico: Literal["C", "NC", "NA"] = Field(..., description="Concepto del metodo analitico")
    obs_metodo_analitico: str = Field(..., description="Observaciones del método analítico")
    concepto_muestras_lotes: Literal["C", "NC", "NA"] = Field(..., description="Concepto de muestras/lotes")
    obs_muestras_lotes: str = Field(..., description="Observaciones de muestras/lotes")
