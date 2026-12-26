
import pytest

from src.clients.api_client import APIClient


BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def api_client():

    client = APIClient(BASE_URL)

    yield client

    client.close()



@pytest.fixture
def auth_headers(api_client):

    auth_payload = {
        "username": "admin",
        "password": "password123"
    }

    response = api_client.post(
        "/auth",
        json=auth_payload,
        timeout=15
    )

    assert response.status_code == 200

    auth_data = response.json()

    assert "token" in auth_data, (
        f"Authentication failed: {auth_data}"
    )

    token = auth_data["token"]

    return {
        "Cookie": f"token={token}"
    }
