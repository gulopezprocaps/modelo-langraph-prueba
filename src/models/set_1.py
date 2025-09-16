from pydantic import BaseModel, Field
from typing import Literal, Optional

class Set1ExtractionModel(BaseModel):
    fabricante_razon_social_dmf: Optional[str] = Field(..., description="Razon social del fabricante. Tomado del DMF")
    fei_duns_dmf: Optional[str] = Field(..., description="Codigo FEI/DUNS del fabricante. Tomado del DMF")
    direccion_site_dmf: Optional[str] = Field(..., description="Dirección del sitio de fabricacion. Tomado del DMF")
    
    fabricante_razon_social_cofa: Optional[str] = Field(..., description="Razon social del fabricante. Tomado del CofA")
    fei_duns_dmf_cofa: Optional[str] = Field(..., description="Codigo FEI/DUNS del fabricante. Tomado del Tomado del CofA")
    direccion_site_dmf_cofa: Optional[str] = Field(..., description="Dirección del sitio de fabricacion. Tomado del CofA")
    
    fabricante_razon_social_ra: Optional[str] = Field(..., description="Razon social del fabricante. Tomado del RA")
    fei_duns_dmf_ra: Optional[str] = Field(..., description="Codigo FEI/DUNS del fabricante. Tomado del Tomado del RA")
    direccion_site_dmf_ra: Optional[str] = Field(..., description="Dirección del sitio de fabricacion. Tomado del RA")

class Set1RenderModel(BaseModel):
    fabricante_razon_social: str = Field(..., description="Razon social del fabricante")
    fei_duns: str = Field(..., description="Codigo FEI/DUNS del fabricante")
    direccion_site: str = Field(..., description="Dirección del sitio de fabricacion")

class Set1StructuredOutputSupervisor(BaseModel):
    fabricante_razon_social: str = Field(..., description="Razon social del fabricante")
    fei_duns: str = Field(..., description="Codigo FEI/DUNS del fabricante")
    direccion_site: str = Field(..., description="Dirección del sitio de fabricacion")
