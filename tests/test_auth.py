import pytest


@pytest.mark.smoke
def test_service_is_up(api):
    assert api.ping().status_code == 201


@pytest.mark.smoke
def test_valid_login_returns_token(api):
    response = api.login("admin", "password123")
    assert response.status_code == 200
    assert response.json()["token"]


@pytest.mark.parametrize(
    ("username", "password"),
    [("admin", "wrong"), ("nobody", "password123"), ("", "")],
    ids=["wrong password", "unknown user", "empty"],
)
def test_invalid_login_gives_no_token(api, username, password):
    assert "token" not in api.login(username, password).json()


@pytest.mark.parametrize("bad_token", [None, "not-a-real-token"], ids=["no token", "invalid token"])
def test_changes_need_a_valid_token(api, booking, booking_data, bad_token):
    booking_id, original = booking
    assert api.update(booking_id, {"firstname": "Changed"}, bad_token).status_code == 403
    assert api.replace(booking_id, booking_data | {"firstname": "Changed"}, bad_token).status_code == 403
    assert api.delete(booking_id, bad_token).status_code == 403
    assert api.get(booking_id).json() == original
