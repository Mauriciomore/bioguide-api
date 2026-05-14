from pydantic import BaseModel, ConfigDict
from typing import Optional

class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:     int
    nombre: str
    icono:  str

class IngredientOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    nombre:     str
    beneficios: Optional[str] = None

class ContraOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    condicion:   str
    riesgo:      str
    descripcion: Optional[str] = None

class InteractionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    medicamento: str
    riesgo:      str
    descripcion: Optional[str] = None

# Vista compacta para tarjetas de catalogo
class ProductCard(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:               int
    nombre:           str
    descripcion:      str
    precio:           float
    imagen_principal: Optional[str] = None
    disponible:       bool
    stock:            int
    categoria_id:     Optional[int] = None

# Vista completa para la pantalla de detalle
class ProductDetail(ProductCard):
    descripcion_larga:   Optional[str] = None
    sku:                 Optional[str] = None
    marca:               Optional[str] = None
    modo_uso:            Optional[str] = None
    advertencias:        Optional[str] = None
    ingredientes:        list[IngredientOut]    = []
    sintomas:            list[str]              = []
    beneficios:          list[str]              = []
    contraindicaciones:  list[ContraOut]        = []
    interacciones:       list[InteractionOut]   = []
    imagenes:            list[str]              = []
