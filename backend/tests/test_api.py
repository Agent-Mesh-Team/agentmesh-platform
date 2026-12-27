from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_request_id():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Request-ID"]


def test_custom_request_id():
    response = client.get("/health", headers={"X-Request-ID": "test-request"})
    assert response.headers["X-Request-ID"] == "test-request"


def test_agent_crud_stub():
    created = client.post("/api/v1/agents", json={"name": "Researcher", "role": "research"})
    assert created.status_code == 200
    agent_id = created.json()["id"]
    assert client.get(f"/api/v1/agents/{agent_id}").status_code == 200
    assert client.delete(f"/api/v1/agents/{agent_id}").status_code == 204
