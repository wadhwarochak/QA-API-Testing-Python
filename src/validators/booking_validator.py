def validate_booking_list(booking_data):

    assert isinstance(booking_data, list), (
        "Booking response must be a list"
    )

    assert len(booking_data) > 0, (
        "Booking list must not be empty"
    )

    for booking in booking_data:

        assert isinstance(booking, dict)

        assert "bookingid" in booking

        assert isinstance(booking["bookingid"], int)


def validate_booking_details(booking_data):

    assert isinstance(booking_data, dict), (
        "Booking response must be a dictionary"
    )

    required_fields = [
        "firstname",
        "lastname",
        "totalprice",
        "depositpaid",
        "bookingdates"
    ]

    for field in required_fields:
        assert field in booking_data, (
            f"Missing required field: {field}"
        )

    assert isinstance(booking_data["firstname"], str)
    assert isinstance(booking_data["lastname"], str)
    assert isinstance(booking_data["totalprice"], int)
    assert isinstance(booking_data["depositpaid"], bool)
    assert isinstance(booking_data["bookingdates"], dict)