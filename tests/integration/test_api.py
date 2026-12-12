from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["campus_id"] == "local"
    assert response.json()["run_id"] == "local"


def test_short_user_id_is_rejected() -> None:
    assert client.get("/recommendation", params={"user_id": "ab"}).status_code == 422


def test_existing_route_defaults_to_baseline(monkeypatch) -> None:
    monkeypatch.delenv("FEATURE_NEXT_RECOMMENDER", raising=False)
    response = client.get("/recommendation", params={"user_id": "demo-user"})
    assert response.status_code == 200
    assert response.json()["model"] == "baseline-v1"
