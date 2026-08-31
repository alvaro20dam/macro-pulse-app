from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Optional, Dict, Any

from app.database import get_db, engine, Base
from app.models.indicator import IndicatorModel
from app.schemas import IndicatorResponse, IndicatorCreate, IndicatorCursorPage


# Definición del gestor de ciclo de vida (Lifespan)
@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- CÓDIGO DE ARRANQUE (Startup) ---
    async with engine.begin() as conn:
        # Crea las tablas automáticamente en desarrollo si no existen
        await conn.run_sync(Base.metadata.create_all)
    yield
    # --- CÓDIGO DE APAGADO (Shutdown) ---
    # Aquí puedes liberar recursos globales del motor si es necesario


app = FastAPI(
    title="MacroPulse AI API",
    version="1.0.0",
    description="API asíncrona para análisis macroeconómico con FastAPI, SQLAlchemy y PostgreSQL.",
    lifespan=lifespan,
)


@app.get(
    "/api/v1/indicators",
    response_model=IndicatorCursorPage,
    status_code=status.HTTP_200_OK,
    summary="Obtener indicadores con paginación por cursor",
)
async def get_indicators(
    cursor: int = Query(
        0, description="ID del último registro obtenido para paginación por cursor"
    ),
    limit: int = Query(
        50, le=100, description="Número máximo de registros a retornar por lote"
    ),
    db: AsyncSession = Depends(get_db),
):
    """
    Obtiene indicadores macroeconómicos de forma asíncrona utilizando paginación por cursor
    para garantizar alto rendimiento en series temporales extensas.
    """
    # Consulta optimizada mediante índice compuesto y cursor por ID
    stmt = (
        select(IndicatorModel)
        .where(IndicatorModel.id > cursor)
        .order_by(IndicatorModel.id.asc())
        .limit(limit)
    )
    result = await db.execute(stmt)
    indicators = result.scalars().all()

    # Determinamos el siguiente cursor si existen elementos
    next_cursor = indicators[-1].id if indicators else None

    return {"data": indicators, "count": len(indicators), "next_cursor": next_cursor}


@app.post(
    "/api/v1/indicators",
    response_model=IndicatorResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_indicator(
    indicator: IndicatorCreate, db: AsyncSession = Depends(get_db)
):
    """
    Registra un nuevo indicador macroeconómico validado por Pydantic en PostgreSQL.
    """
    new_indicator = IndicatorModel(
        indicator_code=indicator.indicator_code,
        value=indicator.value,
        period=indicator.period,
    )
    db.add(new_indicator)
    await db.commit()
    await db.refresh(new_indicator)
    return new_indicator
