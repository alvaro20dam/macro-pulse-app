from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app.database import get_db, engine, Base
from app.models.indicator import IndicatorModel
from app.schemas import IndicatorResponse, IndicatorCreate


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
    response_model=List[IndicatorResponse],
    status_code=status.HTTP_200_OK,
)
async def get_indicators(db: AsyncSession = Depends(get_db)):
    """
    Obtiene la lista completa de indicadores macroeconómicos de forma asíncrona.
    """
    result = await db.execute(select(IndicatorModel))
    indicators = result.scalars().all()
    return indicators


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
