from sqlalchemy import Integer, String, Text, Boolean, DECIMAL, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from database import Base

class Product(Base):
    __tablename__ = "productos"

    id:                Mapped[int]   = mapped_column(Integer, primary_key=True, index=True)
    nombre:            Mapped[str]   = mapped_column(String(200), nullable=False, index=True)
    descripcion:       Mapped[str]   = mapped_column(Text, nullable=False)
    descripcion_larga: Mapped[str | None] = mapped_column(Text, nullable=True)
    categoria_id:      Mapped[int | None] = mapped_column(Integer, ForeignKey("categorias.id"), nullable=True)
    precio:            Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
    sku:               Mapped[str | None] = mapped_column(String(50), unique=True, nullable=True)
    marca:             Mapped[str | None] = mapped_column(String(100), nullable=True)
    imagen_principal:  Mapped[str | None] = mapped_column(String(500), nullable=True)
    disponible:        Mapped[bool]  = mapped_column(Boolean, default=True)
    stock:             Mapped[int]   = mapped_column(Integer, default=0)
    modo_uso:          Mapped[str | None] = mapped_column(Text, nullable=True)
    advertencias:      Mapped[str | None] = mapped_column(Text, nullable=True)
    activo:            Mapped[bool]  = mapped_column(Boolean, default=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime, server_default=func.now())

    # Relaciones
    categoria:         Mapped["Category"]         = relationship("Category", back_populates="productos")
    imagenes:          Mapped[list["ProductImage"]]       = relationship("ProductImage", back_populates="producto", cascade="all, delete-orphan")
    producto_ingredientes: Mapped[list["ProductIngredient"]] = relationship("ProductIngredient", back_populates="producto", cascade="all, delete-orphan")
    producto_sintomas: Mapped[list["ProductSymptom"]]     = relationship("ProductSymptom", back_populates="producto", cascade="all, delete-orphan")
    contraindicaciones: Mapped[list["Contraindication"]]  = relationship("Contraindication", back_populates="producto", cascade="all, delete-orphan")
    interacciones:     Mapped[list["DrugInteraction"]]    = relationship("DrugInteraction", back_populates="producto", cascade="all, delete-orphan")


class ProductImage(Base):
    __tablename__ = "producto_imagenes"

    id:          Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    producto_id: Mapped[int] = mapped_column(Integer, ForeignKey("productos.id"), nullable=False)
    url:         Mapped[str] = mapped_column(String(500), nullable=False)
    orden:       Mapped[int] = mapped_column(Integer, default=0)

    producto: Mapped["Product"] = relationship("Product", back_populates="imagenes")
