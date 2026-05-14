from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Category(Base):
    __tablename__ = "categorias"

    id:          Mapped[int]  = mapped_column(Integer, primary_key=True, index=True)
    nombre:      Mapped[str]  = mapped_column(String(100), nullable=False)
    icono:       Mapped[str]  = mapped_column(String(50), default="🌿")
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relacion inversa para obtener productos de esta categoria
    productos: Mapped[list["Product"]] = relationship("Product", back_populates="categoria")
