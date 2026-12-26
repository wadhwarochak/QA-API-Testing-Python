
import pytest


def test_get_booking_list(api_client):

    response = api_client.get("/booking", timeout=15)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]


def test_booking_response_validations(api_client):

    response = api_client.get("/booking", timeout=15)

    booking_data = response.json()

    assert isinstance(booking_data, list)
    assert len(booking_data) > 0
    assert "bookingid" in booking_data[0]
    assert isinstance(booking_data[0]["bookingid"], int)


@pytest.mark.parametrize("booking_id", [1, 2, 3])
def test_get_booking_by_id(api_client, booking_id):

    response = api_client.get(
        f"/booking/{booking_id}",
        timeout=15
    )

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    booking_data = response.json()

    assert isinstance(booking_data, dict)
    assert "firstname" in booking_data
    assert "lastname" in booking_data
    assert "totalprice" in booking_data


def test_get_booking_invalid_id(api_client):

    response = api_client.get(
        "/booking/999999999",
        timeout=15
    )

    assert response.status_code == 404
