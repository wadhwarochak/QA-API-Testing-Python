
import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def booking_response():
    url = f"{BASE_URL}/booking"
    response = requests.get(url, timeout=15)
    return response


def test_get_booking_list(booking_response):
    assert booking_response.status_code == 200
    assert "application/json" in booking_response.headers["Content-Type"]


def test_booking_response_validations(booking_response):
    booking_data = booking_response.json()

    assert isinstance(booking_data, list)
    assert len(booking_data) > 0
    assert "bookingid" in booking_data[0]
    assert isinstance(booking_data[0]["bookingid"], int)


@pytest.mark.parametrize("booking_id", [1, 2, 3])
def test_get_booking_by_id(booking_id):
    url = f"{BASE_URL}/booking/{booking_id}"

    response = requests.get(url, timeout=15)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

    booking_data = response.json()

    assert isinstance(booking_data, dict)
    assert "firstname" in booking_data
    assert "lastname" in booking_data
    assert "totalprice" in booking_data
    assert booking_data.get("bookingid", booking_id) == booking_id
