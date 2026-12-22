
import requests


def test_get_booking_list():

    url = "https://restful-booker.herokuapp.com/booking"

    response = requests.get(url)

    # Validate HTTP status code
    assert response.status_code == 200

    # Validate response content type
    assert "application/json" in response.headers["Content-Type"]

    # Parse response
    booking_data = response.json()

    # Validate response structure
    assert isinstance(booking_data, list)

    # Validate booking records
    assert len(booking_data) > 0

    # Validate first booking structure
    assert "bookingid" in booking_data[0]
