from pydantic import BaseModel, Field
from typing import Literal

class Set8ExtractionModel(BaseModel):
    pass

class Set8RenderModel(BaseModel):
    concepto_ruta_sintesis: Literal["C", "NC", "NA"] = Field(..., description="Concepto de la ruta sintesis")
    obs_ruta_sintesis: str = Field(..., description="Observaciones de la ruta sintesis")

class Set8StructuredOutputSupervisor(BaseModel):
    concepto_ruta_sintesis: Literal["C", "NC", "NA"] = Field(..., description="Concepto de la ruta sintesis")
    obs_ruta_sintesis: str = Field(..., description="Observaciones de la ruta sintesis")
   