import pytest
from httpx import AsyncClient, ASGITransport
from backend.app.main import app


@pytest.mark.asyncio
async def test_get_indicators_cursor_pagination():
    """
    Valida que el endpoint de indicadores con paginación por cursor responda
    correctamente bajo los límites acotados y retorne el puntero next_cursor.
    """
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/indicators?limit=10")
        assert response.status_code == 200
        data = response.json()

        assert "data" in data
        assert "next_cursor" in data
        assert data["count"] <= 10

