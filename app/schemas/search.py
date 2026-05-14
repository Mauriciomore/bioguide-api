from pydantic import BaseModel
from typing import Optional
from .product import ProductDetail

# Perfil del usuario enviado desde Flutter para personalizar resultados
class UserProfileIn(BaseModel):
    embarazo:     bool        = False
    condiciones:  list[str]   = []
    medicamentos: list[str]   = []
    alergias:     list[str]   = []

# Request del motor de busqueda
class SearchRequest(BaseModel):
    query:  str                         # texto libre: "tengo varices y cansancio"
    perfil: Optional[UserProfileIn] = None  # si es None, no aplica filtros de perfil

# Un resultado individual con score y alertas
class SearchResultItem(BaseModel):
    producto:       ProductDetail
    score:          int          # 0-100
    alertas:        list[str]    # mensajes de advertencia personales

# Respuesta completa del motor de busqueda
class SearchResult(BaseModel):
    results:             list[SearchResultItem]
    sintomas_detectados: list[str]   # sintomas que el motor identifico en el texto
    total:               int

# Request para verificar compatibilidad de un producto especifico
class CompatibilityRequest(BaseModel):
    producto_id: int
    perfil:      UserProfileIn
