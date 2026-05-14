from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from app.models.product import Product
from app.schemas.product import ProductCard, ProductDetail
from app.services.search_service import _product_to_detail

router = APIRouter(prefix="/products", tags=["Productos"])

@router.get("/", response_model=list[ProductCard])
def get_products(
    categoria_id: int | None = Query(None, description="Filtrar por categoria"),
    disponible:   bool       = Query(True,  description="Solo disponibles"),
    skip:         int        = Query(0,     ge=0),
    limit:        int        = Query(20,    ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Catalogo de productos con filtro por categoria y paginacion."""
    query = db.query(Product).filter(Product.activo == True)
    if disponible:
        query = query.filter(Product.disponible == True)
    if categoria_id is not None:
        query = query.filter(Product.categoria_id == categoria_id)
    products = query.offset(skip).limit(limit).all()
    return products

@router.get("/{product_id}", response_model=ProductDetail)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Detalle completo de un producto con ingredientes, contraindicaciones e interacciones."""
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.activo == True
    ).first()
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return _product_to_detail(product)
