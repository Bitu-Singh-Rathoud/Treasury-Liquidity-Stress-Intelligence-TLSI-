import pytest
from fastapi.testclient import TestClient

from app.db.base import Base
from app.db.session import engine
from app.main import app

client = TestClient(app)


@pytest.fixture(scope="session", autouse=True)
def create_tables():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_forecast_endpoint():
    response = client.get("/api/v1/forecast", headers={"X-Role": "analyst"})
    assert response.status_code == 200
    body = response.json()
    assert body["horizon_days"] == 7
    assert len(body["points"]) == 7


def test_stress_requires_admin():
    payload = {"scenario_name": "Deposit Run", "severity": "high", "shock_percent": 35}
    denied = client.post("/api/v1/stress/simulate", json=payload, headers={"X-Role": "analyst"})
    assert denied.status_code == 403

    allowed = client.post("/api/v1/stress/simulate", json=payload, headers={"X-Role": "admin"})
    assert allowed.status_code == 200


def test_anomalies_endpoint():
    response = client.get("/api/v1/anomalies?limit=5", headers={"X-Role": "analyst"})
    assert response.status_code == 200
    assert "items" in response.json()
