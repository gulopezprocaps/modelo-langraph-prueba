from pydantic import BaseModel, Field
from typing import Literal

class Set2ExtractionModel(BaseModel):
    tipo_material: str = Field(..., description="Tipo de material")
    nombre_material: str = Field(..., description="Nombre del material")
    codigo_material: str = Field(..., description="Codigo del material")
    producto_uso: str = Field(..., description="Producto en el que se usa el material")
    codigo_producto: str = Field(..., description="Codigo del producto")
    paises_comercializacion: str = Field(..., description="Países de comercializacion del material")

class Set2RenderModel(BaseModel):
    tipo_material: str = Field(..., description="Tipo de material")
    nombre_material: str = Field(..., description="Nombre del material")
    codigo_material: str = Field(..., description="Codigo del material")
    producto_uso: str = Field(..., description="Producto en el que se usa el material")
    codigo_producto: str = Field(..., description="Codigo del producto")
    paises_comercializacion: str = Field(..., description="Países de comercializacion del material")

class Set2StructuredOutputSupervisor(BaseModel):
    tipo_material: str = Field(..., description="Tipo de material")
    nombre_material: str = Field(..., description="Nombre del material")
    codigo_material: str = Field(..., description="Codigo del material")
    producto_uso: str = Field(..., description="Producto en el que se usa el material")
    codigo_producto: str = Field(..., description="Codigo del producto")
    paises_comercializacion: str = Field(..., description="Paises de comercializacion del material")

