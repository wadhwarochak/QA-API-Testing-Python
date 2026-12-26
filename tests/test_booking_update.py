
def test_update_booking(api_client, auth_headers):

    # Create a booking first
    booking_payload = {
        "firstname": "John",
        "lastname": "Original",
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

    try:
        # Fully update the booking
        updated_payload = {
            "firstname": "John",
            "lastname": "Updated",
            "totalprice": 300,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-27",
                "checkout": "2026-12-30"
            },
            "additionalneeds": "Breakfast and Dinner"
        }

        update_response = api_client.put(
            f"/booking/{booking_id}",
            json=updated_payload,
            headers=auth_headers,
            timeout=15
        )

        assert update_response.status_code == 200

        updated_data = update_response.json()

        assert updated_data["lastname"] == "Updated"
        assert updated_data["totalprice"] == 300

    finally:
        # Clean up the created booking
        delete_response = api_client.delete(
            f"/booking/{booking_id}",
            headers=auth_headers,
            timeout=15
        )

        assert delete_response.status_code in (200, 201, 204)





def test_patch_booking(api_client, auth_headers):

    # Create a booking
    booking_payload = {
        "firstname": "John",
        "lastname": "Original",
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

    try:
        # Partially update the booking
        patch_payload = {
            "totalprice": 350
        }

        patch_response = api_client.patch(
            f"/booking/{booking_id}",
            json=patch_payload,
            headers=auth_headers,
            timeout=15
        )

        assert patch_response.status_code == 200

        patched_data = patch_response.json()

        assert patched_data["totalprice"] == 350
        assert patched_data["lastname"] == "Original"

    finally:
        # Delete the test booking
        delete_response = api_client.delete(
            f"/booking/{booking_id}",
            headers=auth_headers,
            timeout=15
        )

        assert delete_response.status_code in (200, 201, 204)
