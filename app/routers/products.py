from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import get_db
from app.models.product import Product
from app.schemas.product import ProductCard, ProductDetail, ProductCreate, ProductUpdate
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
    query = db.query(Product).filter(Product.activo == True)
    if disponible:
        query = query.filter(Product.disponible == True)
    if categoria_id is not None:
        query = query.filter(Product.categoria_id == categoria_id)
    return query.offset(skip).limit(limit).all()

@router.get("/{product_id}", response_model=ProductDetail)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(
        Product.id == product_id, Product.activo == True
    ).first()
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return _product_to_detail(product)

@router.post("/", response_model=ProductCard, status_code=201)
def create_product(data: ProductCreate, db: Session = Depends(get_db)):
    try:
        product = Product(**data.model_dump())
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    except IntegrityError as e:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Conflicto de datos: {e.orig}")

@router.put("/{product_id}", response_model=ProductCard)
def update_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    try:
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(product, field, value)
        db.commit()
        db.refresh(product)
        return product
    except IntegrityError as e:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Conflicto de datos: {e.orig}")

@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    product.activo = False
    db.commit()
