from pydantic import BaseModel, Field
from typing import Literal, Optional

class Set5ExtractionModel(BaseModel):
    std_ra: Optional[str] = Field(..., description="Standard in the analytical report")
    std_cofa: Optional[str] = Field(..., description="Standard in the manufacturer certificate")

class Set5RenderModel(BaseModel):
    concepto_estandar_trabajo: Literal["C", "NC", "NA"] = Field(..., description="Concepto de estandar de trabajo")
    obs_estandar_trabajo: str = Field(..., description="Observaciones de estandar de trabajo")

class Set5StructuredOutputSupervisor(BaseModel):
    concepto_estandar_trabajo: Literal["C", "NC", "NA"] = Field(..., description="Concepto de estandar de trabajo")
    obs_estandar_trabajo: str = Field(..., description="Observaciones de estandar de trabajo")
