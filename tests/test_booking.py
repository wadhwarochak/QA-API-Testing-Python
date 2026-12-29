
import pytest

from src.validators.booking_validator import (
    validate_booking_list,
    validate_booking_details
)


def test_get_booking_list(api_client):

    response = api_client.get("/booking", timeout=15)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    booking_data = response.json()

    validate_booking_list(booking_data)


def test_booking_response_validations(api_client):

    response = api_client.get("/booking", timeout=15)

    assert response.status_code == 200

    booking_data = response.json()

    validate_booking_list(booking_data)


@pytest.mark.parametrize("booking_id", [1, 2, 3])
def test_get_booking_by_id(api_client, booking_id):

    response = api_client.get(
        f"/booking/{booking_id}",
        timeout=15
    )

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    booking_data = response.json()

    validate_booking_details(booking_data)


def test_get_booking_invalid_id(api_client):

    response = api_client.get(
        "/booking/999999999",
        timeout=15
    )

    assert response.status_code == 404
