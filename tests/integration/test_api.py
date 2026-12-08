import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_short_user_id_is_rejected() -> None:
    assert client.get("/recommendation", params={"user_id": "ab"}).status_code == 422


def test_existing_route_defaults_to_baseline(monkeypatch) -> None:
    monkeypatch.delenv("FEATURE_NEXT_RECOMMENDER", raising=False)
    response = client.get("/recommendation", params={"user_id": "demo-user"})
    assert response.status_code == 200
    assert response.json()["model"] == "baseline-v1"


def test_recommendation_model_switch(monkeypatch) -> None:
    pytest.skip("TODO WEEK12: assert HTTP 200 and model selection for OFF and ON")
