from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_healthcheck():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "healthy"}


def test_create_and_list_items():
    res = client.post("/items", json={"name": "nginx-monitor", "quantity": 2})
    assert res.status_code == 201
    created = res.json()
    assert created["name"] == "nginx-monitor"
    assert created["quantity"] == 2

    res_list = client.get("/items")
    assert res_list.status_code == 200
    assert res_list.json()["count"] >= 1
