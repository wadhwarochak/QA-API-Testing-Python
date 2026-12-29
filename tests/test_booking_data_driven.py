import pytest

from src.utilities.json_reader import read_json
from src.validators.booking_validator import validate_booking_details

booking_data = read_json("test_data/booking_data.json")


@pytest.mark.parametrize("booking_payload", booking_data)
def test_create_booking_from_json(api_client, auth_headers, booking_payload):

    response = api_client.post(
        "/booking",
        json=booking_payload,
        timeout=15
    )

    assert response.status_code == 200

    booking_data = response.json()
    booking_id = booking_data["bookingid"]

    try:
        created_booking = booking_data["booking"]
        validate_booking_details(created_booking)
        assert created_booking["firstname"] == booking_payload["firstname"]
        assert created_booking["lastname"] == booking_payload["lastname"]
        assert created_booking["totalprice"] == booking_payload["totalprice"]

    finally:
        delete_response = api_client.delete(
            f"/booking/{booking_id}",
            headers=auth_headers,
            timeout=15
        )

        assert delete_response.status_code in (200, 201, 204)