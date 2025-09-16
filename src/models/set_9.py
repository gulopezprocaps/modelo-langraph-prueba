from pydantic import BaseModel, Field
from typing import Literal

class Set9ExtractionModel(BaseModel):
    pass

class Set9RenderModel(BaseModel):
    concepto_patente: Literal["C", "NC", "NA"] = Field(..., description="Concepto sobre estado de la patente")
    obs_patente: str = Field(..., description="Observaciones sobre estado de la patente")

class Set9StructuredOutputSupervisor(BaseModel):
    concepto_patente: Literal["C", "NC", "NA"] = Field(..., description="Concepto sobre estado de la patente")
    obs_patente: str = Field(..., description="Observaciones sobre estado de la patente")   
   