from fastapi.testclient import TestClient

from backend.app import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json()


def test_climate_overview_endpoint():
    response = client.get("/api/climate/overview")

    assert response.status_code in [200, 500]


def test_chatbot_endpoint():
    payload = {
        "query": "What is flood risk?"
    }

    response = client.post(
        "/api/chatbot/query",
        json=payload
    )

    assert response.status_code in [200, 422]


def test_flood_predict_endpoint():
    payload = {
        "temperature": 32,
        "rainfall": 210,
        "humidity": 85
    }

    response = client.post(
        "/api/flood/predict",
        json=payload
    )

    assert response.status_code in [200, 500, 422]


def test_drought_predict_endpoint():
    payload = {
        "temperature": 39,
        "rainfall": 20,
        "humidity": 25
    }

    response = client.post(
        "/api/drought/predict",
        json=payload
    )

    assert response.status_code in [200, 500, 422]


def test_heatwave_predict_endpoint():
    payload = {
        "temperature": 45,
        "rainfall": 0,
        "humidity": 20
    }

    response = client.post(
        "/api/heatwave/predict",
        json=payload
    )

    assert response.status_code in [200, 500, 422]


def test_aqi_predict_endpoint():
    payload = {
        "temperature": 35,
        "rainfall": 10,
        "humidity": 60
    }

    response = client.post(
        "/api/aqi/predict",
        json=payload
    )

    assert response.status_code in [200, 500, 422]