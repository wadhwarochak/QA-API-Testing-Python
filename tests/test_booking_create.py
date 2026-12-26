def test_create_booking(api_client, auth_headers):

    booking_payload = {
        "firstname": "John",
        "lastname": "Pytest",
        "totalprice": 200,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-27",
            "checkout": "2026-12-29"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post(
        "/booking",
        json=booking_payload,
        timeout=15
    )

    assert response.status_code == 200

    booking_data = response.json()
    booking_id = booking_data["bookingid"]

    try:
        assert "bookingid" in booking_data
        assert booking_data["booking"]["firstname"] == "John"
        assert booking_data["booking"]["lastname"] == "Pytest"
        assert booking_data["booking"]["totalprice"] == 200

    finally:
        delete_response = api_client.delete(
            f"/booking/{booking_id}",
            headers=auth_headers,
            timeout=15
        )

        assert delete_response.status_code in (200, 201, 204)