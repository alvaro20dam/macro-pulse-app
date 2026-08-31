from datetime import datetime
from sqlalchemy import Integer, String, Float, DateTime, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from app.database import Base


class IndicatorModel(Base):
    __tablename__ = "indicators"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True, autoincrement=True
    )
    indicator_code: Mapped[str] = mapped_column(String(50), index=True, nullable=False)
    value: Mapped[float] = mapped_column(Float, nullable=False)
    period: Mapped[str] = mapped_column(String(20), nullable=False)

    # Atributo de auditoría temporal profesional
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    # BLOQUE DE OPTIMIZACIÓN AÑADIDO:
    # Restricción de unicidad y índice compuesto para cronología eficiente
    __table_args__ = (
        UniqueConstraint("indicator_code", "period", name="uq_indicator_period"),
        Index("idx_indicator_code_period", "indicator_code", "period"),
    )

    def __repr__(self) -> str:
        return f"<IndicatorModel(id={self.id}, code='{self.indicator_code}', value={self.value})>"
