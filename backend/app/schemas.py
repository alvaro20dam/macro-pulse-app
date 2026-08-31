from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field


# Esquema base con los atributos comunes compartidos
class IndicatorBase(BaseModel):
    indicator_code: str = Field(
        ...,
        max_length=50,
        description="Código único de la serie macroeconómica (ej. VIX, PIB_T1)",
    )
    value: float = Field(..., description="Valor numérico actual del indicador")
    period: str = Field(
        ..., max_length=20, description="Marco temporal de la observación (ej. 2026-Q1)"
    )


# Esquema utilizado para validar los datos de entrada en peticiones POST
class IndicatorCreate(IndicatorBase):
    pass


# Esquema utilizado para estructurar las respuestas JSON de la API (Incluye auditoría)
class IndicatorResponse(IndicatorBase):
    id: int
    created_at: datetime

    # Configuración moderna en Pydantic v2 para permitir compatibilidad con ORMs de SQLAlchemy
    model_config = ConfigDict(from_attributes=True)


# Esquema para paginación por cursor
class IndicatorCursorPage(BaseModel):
    data: List[IndicatorResponse]
    count: int
    next_cursor: Optional[int] = None

