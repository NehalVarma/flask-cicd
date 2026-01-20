import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestIndexEndpoint:
    def test_returns_200(self, client):
        response = client.get("/")
        assert response.status_code == 200

    def test_returns_service_name(self, client):
        response = client.get("/")
        assert response.json["service"] == "flask-api"

    def test_returns_version(self, client):
        response = client.get("/")
        assert "version" in response.json


class TestHealthEndpoint:
    def test_returns_200(self, client):
        response = client.get("/health")
        assert response.status_code == 200

    def test_returns_healthy_status(self, client):
        response = client.get("/health")
        assert response.json["status"] == "healthy"

    def test_returns_uptime(self, client):
        response = client.get("/health")
        assert "uptime_seconds" in response.json


class TestInfoEndpoint:
    def test_returns_200(self, client):
        response = client.get("/api/v1/info")
        assert response.status_code == 200

    def test_returns_endpoints_list(self, client):
        response = client.get("/api/v1/info")
        assert "endpoints" in response.json
