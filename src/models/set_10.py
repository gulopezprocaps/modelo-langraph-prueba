from pydantic import BaseModel, Field
from typing import Literal

class Set10ExtractionModel(BaseModel):
    pass

class Set10RenderModel(BaseModel):
    concepto_certificacion_calidad: Literal["C", "NC", "NA"] = Field(..., description="Concepto de la certificacion de calidad")
    obs_certificacion_calidad: str = Field(..., description="Observaciones de la certificacion de calidad")


class Set10StructuredOutputSupervisor(BaseModel):
    concepto_certificacion_calidad: Literal["C", "NC", "NA"] = Field(..., description="Concepto de la certificacion de calidad")
    obs_certificacion_calidad: str = Field(..., description="Observaciones de la certificacion de calidad")
