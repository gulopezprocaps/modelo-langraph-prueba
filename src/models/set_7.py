from pydantic import BaseModel, Field
from typing import Literal, Optional

class Set7ExtractionModel(BaseModel):
    holder_dmf: Optional[str] = Field(..., description="DMF Holder extracted from the DMF")
    subject_dmf: Optional[str] = Field(..., description="DMF subject (Which is the ingredient name ~ approximate) extracted from the DMF")
    dmf_status: Optional[Literal["I", "A"]] = Field(..., description="DMF status extracted from the DMF list. I for Inactive, A for Active")

class Set7RenderModel(BaseModel):
    concepto_dmf_open: Literal["C", "NC", "NA"] = Field(..., description="Concepto sobre el dmf")
    obs_dmf_open: str = Field(..., description="Observaciones sobre el dmf")
    concepto_inspecciones_fda: Literal["C", "NC", "NA"] = Field(..., description="concepto de inspecciones de la fda")
    obs_inspecciones_fda: str = Field(..., description="Observaciones concepto de inspecciones de la fda")

class Set7StructuredOutputSupervisor(BaseModel):
    concepto_dmf_open: Literal["C", "NC", "NA"] = Field(..., description="Concepto sobre el dmf")
    obs_dmf_open: str = Field(..., description="Observaciones sobre el dmf")
    concepto_inspecciones_fda: Literal["C", "NC", "NA"] = Field(..., description="concepto de inspecciones de la fda")
    obs_inspecciones_fda: str = Field(..., description="Observaciones concepto de inspecciones de la fda")   
