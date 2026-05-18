from pydantic import BaseModel, ConfigDict, field_validator
from typing import Optional

# Campos opcionales de texto que deben convertirse a None si llegan vacíos.
# Evita que "" viole el UNIQUE de sku u otros constraints de MySQL.
_OPTIONAL_STR_FIELDS = {'sku', 'marca', 'imagen_principal', 'descripcion_larga', 'modo_uso', 'advertencias'}

def _empty_to_none(v: Optional[str]) -> Optional[str]:
    return None if isinstance(v, str) and v.strip() == '' else v

class ProductCreate(BaseModel):
    nombre:           str
    descripcion:      str
    descripcion_larga: Optional[str] = None
    categoria_id:     Optional[int]  = None
    precio:           float
    sku:              Optional[str]  = None
    marca:            Optional[str]  = None
    imagen_principal: Optional[str]  = None
    disponible:       bool           = True
    stock:            int            = 0
    modo_uso:         Optional[str]  = None
    advertencias:     Optional[str]  = None

    @field_validator('sku', 'marca', 'imagen_principal', 'descripcion_larga', 'modo_uso', 'advertencias', mode='before')
    @classmethod
    def optional_str(cls, v): return _empty_to_none(v)

class ProductUpdate(BaseModel):
    nombre:           Optional[str]   = None
    descripcion:      Optional[str]   = None
    descripcion_larga: Optional[str]  = None
    categoria_id:     Optional[int]   = None
    precio:           Optional[float] = None
    sku:              Optional[str]   = None
    marca:            Optional[str]   = None
    imagen_principal: Optional[str]   = None
    disponible:       Optional[bool]  = None
    stock:            Optional[int]   = None
    modo_uso:         Optional[str]   = None
    advertencias:     Optional[str]   = None

    @field_validator('sku', 'marca', 'imagen_principal', 'descripcion_larga',
                     'modo_uso', 'advertencias', 'nombre', 'descripcion', mode='before')
    @classmethod
    def optional_str(cls, v): return _empty_to_none(v)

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
