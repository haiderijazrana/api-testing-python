"""Defects found in the demo API.

Each test describes the correct behaviour. strict=True makes the run fail if a
defect gets fixed, so the marker cannot go stale.
"""

import pytest


def defect(reason):
    return pytest.mark.xfail(reason=reason, strict=True, raises=AssertionError)


@defect("Returns 200 with an error message in the body")
def test_failed_login_returns_401(api):
    assert api.login("admin", "wrong").status_code == 401


@defect("Returns 500 Internal Server Error")
def test_missing_fields_return_400(api):
    assert api.create({"firstname": "Only"}).status_code == 400


@defect("Checkout before check-in is accepted")
def test_checkout_before_checkin_is_rejected(create_booking, booking_data):
    booking_data["bookingdates"] = {"checkin": "2030-02-01", "checkout": "2030-01-01"}
    assert create_booking(booking_data).status_code == 400


@defect("Negative prices are accepted")
def test_negative_price_is_rejected(create_booking, booking_data):
    assert create_booking(booking_data | {"totalprice": -5}).status_code == 400


@defect("Text is accepted as a price and saved as null")
def test_text_price_is_rejected(create_booking, booking_data):
    assert create_booking(booking_data | {"totalprice": "abc"}).status_code == 400


@defect("Returns 405 Method Not Allowed instead of 404")
def test_deleting_unknown_booking_returns_404(api, token):
    assert api.delete(999_999_999, token).status_code == 404
