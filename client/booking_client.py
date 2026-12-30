"""Small client for the Restful Booker demo API."""

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class BookingClient:
    def __init__(self, base_url: str, timeout: float = 30):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers["Accept"] = "application/json"
        # Retry only gateway errors on reads: the free host sleeps when idle.
        retry = Retry(total=3, backoff_factor=1, status_forcelist=[502, 503, 504], allowed_methods=["GET"])
        self.session.mount("https://", HTTPAdapter(max_retries=retry))

    def _send(self, method: str, path: str, token: str | None = None, **kwargs) -> requests.Response:
        headers = {"Cookie": f"token={token}"} if token else {}
        return self.session.request(method, self.base_url + path, headers=headers, timeout=self.timeout, **kwargs)

    def ping(self):
        return self._send("GET", "/ping")

    def login(self, username: str, password: str):
        return self._send("POST", "/auth", json={"username": username, "password": password})

    def list(self, **filters):
        return self._send("GET", "/booking", params=filters)

    def get(self, booking_id: int):
        return self._send("GET", f"/booking/{booking_id}")

    def create(self, booking: dict):
        return self._send("POST", "/booking", json=booking)

    def replace(self, booking_id: int, booking: dict, token: str | None = None):
        return self._send("PUT", f"/booking/{booking_id}", token, json=booking)

    def update(self, booking_id: int, changes: dict, token: str | None = None):
        return self._send("PATCH", f"/booking/{booking_id}", token, json=changes)

    def delete(self, booking_id: int, token: str | None = None):
        return self._send("DELETE", f"/booking/{booking_id}", token)
