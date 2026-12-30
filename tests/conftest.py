import os
from datetime import timedelta

import pytest
from faker import Faker

from client.booking_client import BookingClient

fake = Faker()


@pytest.fixture(scope="session")
def api():
    return BookingClient(os.getenv("BASE_URL", "https://restful-booker.herokuapp.com"))


@pytest.fixture(scope="session")
def token(api):
    # Public demo credentials from the API's own documentation.
    response = api.login(os.getenv("API_USER", "admin"), os.getenv("API_PASSWORD", "password123"))
    return response.json()["token"]


@pytest.fixture
def booking_data():
    """A valid booking with random data, so tests never depend on each other."""
    checkin = fake.future_date(end_date="+90d")
    return {
        "firstname": fake.first_name(),
        "lastname": f"{fake.last_name()}-{fake.uuid4()[:8]}",
        "totalprice": fake.random_int(50, 900),
        "depositpaid": fake.boolean(),
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": (checkin + timedelta(days=3)).isoformat(),
        },
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def create_booking(api, token):
    """Create bookings during a test and delete them afterwards."""
    created = []

    def _create(data):
        response = api.create(data)
        if response.ok:
            created.append(response.json()["bookingid"])
        return response

    yield _create
    for booking_id in created:
        api.delete(booking_id, token)


@pytest.fixture
def booking(create_booking, booking_data):
    """An existing booking: (id, data)."""
    return create_booking(booking_data).json()["bookingid"], booking_data
