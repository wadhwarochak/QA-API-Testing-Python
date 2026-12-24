
from src.clients.api_client import APIClient


BASE_URL = "https://restful-booker.herokuapp.com"

client = APIClient(BASE_URL)

try:

    # 1. GET - Retrieve booking list
    response = client.get("/booking", timeout=15)

    print("Status Code:", response.status_code)
    print("Response Type:", type(response.json()).__name__)
    print("Total Bookings:", len(response.json()))

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


    # 2. POST - Create booking
    booking_payload = {
        "firstname": "John",
        "lastname": "Smith",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-25",
            "checkout": "2026-12-28"
        },
        "additionalneeds": "Breakfast"
    }

    post_response = client.post(
        "/booking",
        json=booking_payload,
        timeout=15
    )

    print("\nPOST Status Code:", post_response.status_code)

    assert post_response.status_code == 200

    post_data = post_response.json()
    booking_id = post_data["bookingid"]

    print("Created Booking ID:", booking_id)


    # 3. AUTH - Generate authentication token
    auth_payload = {
        "username": "admin",
        "password": "password123"
    }

    auth_response = client.post(
        "/auth",
        json=auth_payload,
        timeout=15
    )

    print("\nAUTH Status Code:", auth_response.status_code)

    assert auth_response.status_code == 200

    auth_data = auth_response.json()

    assert "token" in auth_data, (
        f"Authentication failed: {auth_data}"
    )

    token = auth_data["token"]

    print("Authentication Token Received:", bool(token))

    headers = {
        "Cookie": f"token={token}"
    }


    # 4. PUT - Fully update booking
    updated_payload = {
        "firstname": "John",
        "lastname": "Smith Updated",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-25",
            "checkout": "2026-12-29"
        },
        "additionalneeds": "Breakfast and Dinner"
    }

    put_response = client.put(
        f"/booking/{booking_id}",
        json=updated_payload,
        headers=headers,
        timeout=15
    )

    print("\nPUT Status Code:", put_response.status_code)

    assert put_response.status_code == 200

    updated_booking = put_response.json()

    assert updated_booking["lastname"] == "Smith Updated"


    # 5. PATCH - Partially update booking
    patch_payload = {
        "totalprice": 300
    }

    patch_response = client.patch(
        f"/booking/{booking_id}",
        json=patch_payload,
        headers=headers,
        timeout=15
    )

    print("\nPATCH Status Code:", patch_response.status_code)

    assert patch_response.status_code == 200

    patched_booking = patch_response.json()

    assert patched_booking["totalprice"] == 300
    assert patched_booking["lastname"] == "Smith Updated"


    # 6. DELETE - Delete booking
    delete_response = client.delete(
        f"/booking/{booking_id}",
        headers=headers,
        timeout=15
    )

    print("\nDELETE Status Code:", delete_response.status_code)

    assert delete_response.status_code in (200, 201, 204)


    # 7. GET - Verify booking deletion
    verify_response = client.get(
        f"/booking/{booking_id}",
        timeout=15
    )

    print("GET After DELETE Status Code:", verify_response.status_code)

    assert verify_response.status_code == 404

    print("\nAll API operations completed successfully.")

finally:

    # Close API session even if a test fails
    client.close()

    print("API Client session closed.")
