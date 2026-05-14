from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from app.schemas.search import SearchRequest, SearchResult, CompatibilityRequest
from app.schemas.product import ProductDetail
from app.services.search_service import search_by_symptoms, _product_to_detail
from app.services.scoring_service import calculate_score
from app.models.product import Product
from fastapi import HTTPException

router = APIRouter(prefix="/search", tags=["Motor de busqueda"])

@router.post("/symptoms", response_model=SearchResult)
def search_symptoms(request: SearchRequest, db: Session = Depends(get_db)):
    """
    Motor inteligente de busqueda por sintomas.
    Recibe texto libre y el perfil del usuario, devuelve
    productos ordenados por score de compatibilidad.
    """
    return search_by_symptoms(db, request)

@router.post("/compatibility", tags=["Compatibilidad"])
def check_compatibility(request: CompatibilityRequest, db: Session = Depends(get_db)):
    """
    Verifica la compatibilidad de un producto especifico con el perfil del usuario.
    Devuelve score y lista de alertas personalizadas.
    """
    product = db.query(Product).filter(Product.id == request.producto_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    score, alertas = calculate_score(product, [], request.perfil)
    return {
        "producto_id": request.producto_id,
        "score":       score,
        "alertas":     alertas,
        "compatible":  score >= 50
    }
