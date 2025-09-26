"""import pytest
from httpx import AsyncClient
from fastapi.testclient import TestClient

from app.main import app as fastapi_app


@pytest.mark.asyncio
async def test_healthz() -> None:
    with AsyncClient(app=fastapi_app, base_url="http://test") as client:
        resp = client.get("/healthz")
        assert resp.status_code == 200
        assert resp.json() == {"status": "ok"}"""
from fastapi.testclient import TestClient
from app.main import app as fastapi_app

def test_healthz() -> None:
    with TestClient(fastapi_app) as client:
        response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

