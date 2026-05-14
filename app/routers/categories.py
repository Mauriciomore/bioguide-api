from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from app.models.category import Category
from app.schemas.product import CategoryOut

router = APIRouter(prefix="/categories", tags=["Categorias"])

@router.get("/", response_model=list[CategoryOut])
def get_categories(db: Session = Depends(get_db)):
    """Lista todas las categorias de productos."""
    return db.query(Category).all()
