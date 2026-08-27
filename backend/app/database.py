from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

# URL de conexión asíncrona a PostgreSQL utilizando el driver asyncpg
DATABASE_URL = "postgresql+asyncpg://postgres:password123@localhost:5432/macropulsetest"

# Creación del motor asíncrono
engine = create_async_engine(DATABASE_URL, echo=True, future=True)

# Fábrica de sesiones asíncronas para las peticiones HTTP
AsyncSessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)


# Base declarativa moderna para los modelos ORM
class Base(DeclarativeBase):
    pass


# Dependencia vital para inyectar la sesión de base de datos en FastAPI
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
