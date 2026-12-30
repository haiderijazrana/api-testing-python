import pytest
from jsonschema import validate

from client import schemas


@pytest.mark.smoke
def test_create_booking(create_booking, booking_data):
    response = create_booking(booking_data)
    assert response.status_code == 200
    validate(response.json(), schemas.CREATED_BOOKING)
    assert response.json()["booking"] == booking_data


@pytest.mark.smoke
def test_get_booking(api, booking):
    booking_id, data = booking
    response = api.get(booking_id)
    assert response.status_code == 200
    validate(response.json(), schemas.BOOKING)
    assert response.json() == data


def test_list_bookings_matches_contract(api, booking):
    response = api.list()
    assert response.status_code == 200
    validate(response.json(), schemas.BOOKING_LIST)
    assert response.json()


def test_filter_by_name_finds_only_that_booking(api, booking):
    booking_id, data = booking
    response = api.list(firstname=data["firstname"], lastname=data["lastname"])
    assert response.json() == [{"bookingid": booking_id}]


def test_replace_booking(api, token, booking, booking_data):
    booking_id, _ = booking
    new_data = booking_data | {"firstname": "Replaced", "totalprice": 1}
    response = api.replace(booking_id, new_data, token)
    assert response.status_code == 200
    assert api.get(booking_id).json() == new_data


def test_partial_update_changes_only_the_given_field(api, token, booking):
    booking_id, data = booking
    response = api.update(booking_id, {"firstname": "Patched"}, token)
    assert response.status_code == 200
    assert api.get(booking_id).json() == data | {"firstname": "Patched"}


def test_deleted_booking_is_gone(api, token, booking):
    booking_id, _ = booking
    assert api.delete(booking_id, token).ok
    assert api.get(booking_id).status_code == 404


def test_unknown_booking_returns_404(api):
    assert api.get(999_999_999).status_code == 404
