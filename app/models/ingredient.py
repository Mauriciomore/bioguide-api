from sqlalchemy import Integer, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Ingredient(Base):
    __tablename__ = "ingredientes"

    id:         Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre:     Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    beneficios: Mapped[str | None] = mapped_column(Text, nullable=True)

    producto_ingredientes: Mapped[list["ProductIngredient"]] = relationship(
        "ProductIngredient", back_populates="ingrediente"
    )


class ProductIngredient(Base):
    __tablename__ = "producto_ingredientes"

    id:             Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    producto_id:    Mapped[int] = mapped_column(Integer, ForeignKey("productos.id"), nullable=False)
    ingrediente_id: Mapped[int] = mapped_column(Integer, ForeignKey("ingredientes.id"), nullable=False)
    cantidad:       Mapped[str | None] = mapped_column(String(100), nullable=True)  # ej: "500mg"

    producto:    Mapped["Product"]    = relationship("Product",    back_populates="producto_ingredientes")
    ingrediente: Mapped["Ingredient"] = relationship("Ingredient", back_populates="producto_ingredientes")
