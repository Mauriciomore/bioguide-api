from sqlalchemy import Integer, String, Text, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
import enum

class RiskLevel(str, enum.Enum):
    alto  = "alto"
    medio = "medio"
    bajo  = "bajo"

class Contraindication(Base):
    __tablename__ = "contraindicaciones"

    id:          Mapped[int]       = mapped_column(Integer, primary_key=True, index=True)
    producto_id: Mapped[int]       = mapped_column(Integer, ForeignKey("productos.id"), nullable=False)
    condicion:   Mapped[str]       = mapped_column(String(200), nullable=False, index=True)
    riesgo:      Mapped[RiskLevel] = mapped_column(Enum(RiskLevel), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)

    producto: Mapped["Product"] = relationship("Product", back_populates="contraindicaciones")
