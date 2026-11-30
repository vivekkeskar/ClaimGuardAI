import pytest

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_swagger():
    response = client.get("/docs")
    assert response.status_code == 200


def test_openapi():
    response = client.get("/openapi.json")
    assert response.status_code == 200


@pytest.mark.parametrize("method,endpoint,body", [
    ("GET", "/auth/me", None),
    ("GET", "/history", None),
    ("DELETE", "/history", None),
    ("POST", "/verify", {"claim": "The Earth is flat."}),
    ("POST", "/evaluate", {"limit": 1})
])
def test_protected_endpoints(method, endpoint, body):

    response = client.request(
        method,
        endpoint,
        json=body
    )

    assert response.status_code == 401


def test_unauthorized_upload():

    response = client.post(
        "/upload",
        files={
            "file": ("test.txt", b"Test document", "text/plain")
        }
    )

    assert response.status_code == 401


def test_invalid_token():

    response = client.get(
        "/auth/me",
        headers={"Authorization": "Bearer invalid_token"}
    )

    assert response.status_code == 401
