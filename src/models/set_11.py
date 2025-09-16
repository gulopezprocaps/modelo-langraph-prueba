from pydantic import BaseModel, Field
from typing import Literal

class Set11ExtractionModel(BaseModel):
    pass

class Set11RenderModel(BaseModel):
    concepto_gdufa: Literal["C", "NC", "NA"] = Field(..., description="Concepto estatus de pago en GDUFA")
    obs_gdufa: str = Field(..., description="Observaciones estatus de pago en GDUFA")

class Set11StructuredOutputSupervisor(BaseModel):
    concepto_gdufa: Literal["C", "NC", "NA"] = Field(..., description="Concepto estatus de pago en GDUFA")
    obs_gdufa: str = Field(..., description="Observaciones estatus de pago en GDUFA")
    
