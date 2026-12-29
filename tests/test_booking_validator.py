import pytest

from src.validators.booking_validator import (
    validate_booking_list,
    validate_booking_details
)


def test_booking_list_rejects_invalid_data():

    with pytest.raises(AssertionError):
        validate_booking_list({"bookingid": 1})


def test_booking_details_rejects_missing_field():

    invalid_booking = {
        "firstname": "John",
        "lastname": "Smith",
        "totalprice": 200,
        "depositpaid": True
    }

    with pytest.raises(AssertionError):
        validate_booking_details(invalid_booking)


def test_booking_details_rejects_invalid_data_type():

    invalid_booking = {
        "firstname": "John",
        "lastname": "Smith",
        "totalprice": "200",
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-12"
        }
    }

    with pytest.raises(AssertionError):
        validate_booking_details(invalid_booking)