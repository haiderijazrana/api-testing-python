# API testing with Python

[![tests](https://github.com/haiderijazrana/api-testing-python/actions/workflows/tests.yml/badge.svg)](https://github.com/haiderijazrana/api-testing-python/actions/workflows/tests.yml)

Tests for [Restful Booker](https://restful-booker.herokuapp.com), a public practice API for hotel bookings, written with pytest and requests.

## What is tested

- **Login:** valid and invalid details
- **Bookings:** create, read, filter, replace, update and delete
- **Permissions:** changes without a valid token are refused, and the booking stays the same
- **Contract:** responses are checked against JSON schemas

## Bugs found

These are in `tests/test_known_defects.py`, marked as strict expected failures. If the API fixes one, the run fails and the marker has to go.

| Request | Expected | Actual |
|---|---|---|
| Login with a wrong password | 401 | 200 with an error message |
| Create a booking with missing fields | 400 | 500 server error |
| Checkout date before check-in | 400 | Accepted |
| Negative price | 400 | Accepted |
| Text as the price | 400 | Accepted, saved as `null` |
| Delete a booking that does not exist | 404 | 405 |

## Run it

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                         # everything
pytest -m smoke                # main paths only
```

Set `BASE_URL`, `API_USER` and `API_PASSWORD` to use another environment. The defaults are the API's public demo login.

## How it is built

- `client/` is a small API client, so tests read as actions rather than raw HTTP calls.
- Each test creates its own booking with random data and deletes it afterwards.
