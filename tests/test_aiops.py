
from fastapi.testclient import TestClient
from aiops.prediction_api import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_prediction_endpoint():
    response = client.get("/predict")

    assert response.status_code == 200

    data = response.json()

    assert "total_observations" in data
    assert "normal_observations" in data
    assert "anomalies_detected" in data
    assert "predictions" in data

    assert data["total_observations"] > 0
    assert data["normal_observations"] + data["anomalies_detected"] == data["total_observations"]
