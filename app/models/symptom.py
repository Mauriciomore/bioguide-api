from sqlalchemy import Integer, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Symptom(Base):
    __tablename__ = "sintomas"

    id:                 Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre:             Mapped[str] = mapped_column(String(200), nullable=False)
    # Version normalizada para matching: sin tildes, lowercase, sin espacios extra
    nombre_normalizado: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    descripcion:        Mapped[str | None] = mapped_column(Text, nullable=True)

    producto_sintomas: Mapped[list["ProductSymptom"]] = relationship(
        "ProductSymptom", back_populates="sintoma"
    )


class ProductSymptom(Base):
    __tablename__ = "producto_sintoma"

    id:          Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    producto_id: Mapped[int] = mapped_column(Integer, ForeignKey("productos.id"), nullable=False)
    sintoma_id:  Mapped[int] = mapped_column(Integer, ForeignKey("sintomas.id"), nullable=False)
    # Relevancia 1-5: que tan util es este producto para este sintoma
    # 5 = producto especifico para ese sintoma, 1 = beneficio secundario
    relevancia:  Mapped[int] = mapped_column(Integer, default=3)

    producto: Mapped["Product"] = relationship("Product", back_populates="producto_sintomas")
    sintoma:  Mapped["Symptom"] = relationship("Symptom", back_populates="producto_sintomas")
