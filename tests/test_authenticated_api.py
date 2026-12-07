import pytest

from unittest.mock import patch
from fastapi.testclient import TestClient

from backend.main import app
from backend.auth.dependencies import get_current_user
from backend.services.rate_limiter import requests_log


@pytest.fixture
def client():

    app.dependency_overrides[get_current_user] = lambda: {
        "id": 900001,
        "full_name": "Test User",
        "email": "test@example.com"
    }

    requests_log.clear()

    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.pop(get_current_user, None)
        requests_log.clear()


def test_authenticated_profile(client):

    response = client.get("/auth/me")

    assert response.status_code == 200
    assert response.json()["id"] == 900001


def test_verification_and_history(client):

    claim = "The Earth is flat."

    mock_result = {
        "extracted_claims": {"sub_claims": [claim]},
        "final_verdicts": {
            "verdicts": [{
                "claim": claim,
                "verdict": "FALSE"
            }]
        },
        "research_attempts": 1
    }

    with patch(
        "backend.workflow.graph.verify_claim",
        return_value=mock_result
    ) as verify, patch(
        "backend.api.routes.save_history"
    ) as save:

        response = client.post(
            "/verify",
            json={"claim": claim}
        )

        assert response.status_code == 200

        verify.assert_called_once_with(
            claim,
            user_id=900001
        )

        save.assert_called_once_with(
            900001,
            claim,
            response.json()
        )


def test_history_api(client):

    with patch(
        "backend.api.history_routes.get_history",
        return_value=[]
    ) as history:

        response = client.get("/history")

        assert response.status_code == 200
        assert response.json()["total"] == 0

        history.assert_called_once_with(900001)


def test_delete_history_api(client):

    with patch(
        "backend.api.history_routes.delete_history",
        return_value=2
    ) as delete:

        response = client.delete("/history")

        assert response.status_code == 200
        assert response.json()["deleted_records"] == 2

        delete.assert_called_once_with(900001)


def test_verification_rate_limit(client):

    with patch(
        "backend.workflow.graph.verify_claim",
        return_value={}
    ), patch("backend.api.routes.save_history"):

        for _ in range(3):

            response = client.post(
                "/verify",
                json={"claim": "The Earth is flat."}
            )

            assert response.status_code == 200

        response = client.post(
            "/verify",
            json={"claim": "The Earth is flat."}
        )

        assert response.status_code == 429
        assert "Retry-After" in response.headers
