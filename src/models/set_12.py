from pydantic import BaseModel, Field
from typing import Literal

class Set12ExtractionModel(BaseModel):
    pass

class Set12RenderModel(BaseModel):
    concepto_cep: Literal["C", "NC", "NA"] = Field(..., description="Concepto del CEP segun la EDQM")
    obs_cep: str = Field(..., description="Observaciones del CEP segun la EDQM")

class Set12StructuredOutputSupervisor(BaseModel):
    concepto_cep: Literal["C", "NC", "NA"] = Field(..., description="Concepto del CEP segun la EDQM")
    obs_cep: str = Field(..., description="Observaciones del CEP segun la EDQM")
  