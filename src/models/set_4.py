from pydantic import BaseModel, Field
from typing import Literal, Optional

class Set4ExtractionModel(BaseModel):
    impurities_DMF: Optional[str] = Field(..., description="Impurities list extracted from the DMF")
    impurities_statement: str = Field(..., description="Impurities list extracted from the statement")
    impurities_substitute_DMF: Optional[str] = Field(..., description="Impurities list extracted from the Substitute DMF")

class Set4RenderModel(BaseModel):
    concepto_impurezas_proceso: Literal["C", "NC", "NA"] = Field(..., description="Concepto de impurezas de proceso")
    obs_impurezas_proceso: str = Field(..., description="Observaciones de impurezas de proceso")

class Set4StructuredOutputSupervisor(BaseModel):
    concepto_impurezas_proceso: Literal["C", "NC", "NA"] = Field(..., description="Concepto de impurezas de proceso")
    obs_impurezas_proceso: str = Field(..., description="Observaciones de impurezas de proceso")
