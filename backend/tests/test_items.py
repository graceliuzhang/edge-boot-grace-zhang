"""import pytest
from httpx import AsyncClient
from fastapi.testclient import TestClient

from app.main import app


@pytest.mark.asyncio
async def test_items_create_and_list_ordering() -> None:
    with TestClient(app) as client:
        # initially empty
        resp = client.get("/items")
        assert resp.status_code == 200
        assert resp.json() == []

        # create two items
        r1 = client.post("/items", json={"text": "first"})
        assert r1.status_code == 201
        item1 = r1.json()
        assert {"id", "text", "created_at"}.issubset(item1.keys())
        assert isinstance(item1["created_at"], str)
        assert "T" in item1["created_at"]

        r2 = client.post("/items", json={"text": "second"})
        assert r2.status_code == 201
        item2 = r2.json()

        # list should return most recent first
        rlist = client.get("/items")
        assert rlist.status_code == 200
        data = rlist.json()
        assert [d["id"] for d in data] == [item2["id"], item1["id"]]


@pytest.mark.asyncio
async def test_items_reject_empty_text() -> None:
    async with AsyncClient(app=app, base_url="http://test") as client:
        r = client.post("/items", json={"text": ""})
        assert r.status_code in (400, 422)"""
from fastapi.testclient import TestClient
from app.main import app

def test_items_create_and_list_ordering() -> None:
    with TestClient(app) as client:
        # Create first item
        create_response1 = client.post("/items", json={"text": "first item"})
        assert create_response1.status_code == 201
        data1 = create_response1.json()
        assert data1["text"] == "first item"
        assert "id" in data1
        assert "created_at" in data1  # Changed from "timestamp" to "created_at"
        
        # Create second item
        create_response2 = client.post("/items", json={"text": "second item"})
        assert create_response2.status_code == 201
        data2 = create_response2.json()
        assert data2["text"] == "second item"
        
        # List items and check ordering (newest first)
        list_response = client.get("/items")
        assert list_response.status_code == 200
        items = list_response.json()
        
        # Should have 2 items
        assert len(items) == 2
        
        # Second item should be first (newest first)
        assert items[0]["text"] == "second item"
        assert items[1]["text"] == "first item"
        
        # Check that created_at timestamps are in descending order
        assert items[0]["created_at"] >= items[1]["created_at"]  # Changed from "timestamp" to "created_at"

def test_items_reject_empty_text() -> None:
    with TestClient(app) as client:
        response = client.post("/items", json={"text": ""})
        # Should return 422 Unprocessable Entity for empty text
        assert response.status_code == 422


