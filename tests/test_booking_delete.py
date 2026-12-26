
def test_delete_booking(api_client, auth_headers):

    # 1. Create a booking
    booking_payload = {
        "firstname": "John",
        "lastname": "DeleteTest",
        "totalprice": 200,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-27",
            "checkout": "2026-12-29"
        },
        "additionalneeds": "Breakfast"
    }

    create_response = api_client.post(
        "/booking",
        json=booking_payload,
        timeout=15
    )

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    # 2. Delete the booking
    delete_response = api_client.delete(
        f"/booking/{booking_id}",
        headers=auth_headers,
        timeout=15
    )

    assert delete_response.status_code in (200, 201, 204)

    # 3. Verify deletion
    verify_response = api_client.get(
        f"/booking/{booking_id}",
        timeout=15
    )

    assert verify_response.status_code == 404
