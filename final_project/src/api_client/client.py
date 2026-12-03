"""Reusable API client for the JSONPlaceholder posts API.

Covers: API communication, JSON processing, authentication via environment
variables, status-code checks, timeouts, network failures and rate limiting.
"""

import logging
import os
import time
from dataclasses import dataclass
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

STATUS_MESSAGES = {
    400: "Bad request",
    401: "Authentication failed — check API_KEY",
    403: "Forbidden — the credentials are not allowed to do this",
    404: "Resource not found",
    429: "Rate limit reached",
    500: "Server error",
}


@dataclass
class ApiResult:
    """Outcome of an API call. `ok` is True only when data was received."""

    ok: bool
    status_code: int | None = None
    data: Any = None
    error: str | None = None


class PostsClient:
    def __init__(self, base_url=None, api_key=None, timeout=10, max_retries=2):
        self.base_url = (base_url or os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")).rstrip("/")
        self.api_key = api_key if api_key is not None else os.getenv("API_KEY")
        self.timeout = timeout
        self.max_retries = max_retries

    def _headers(self):
        headers = {"Accept": "application/json"}
        if self.api_key:  # only sent when a key is configured
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def _request(self, method, path, json_body=None):
        url = f"{self.base_url}{path}"
        attempt = 0
        while True:
            try:
                response = requests.request(
                    method, url, headers=self._headers(), json=json_body, timeout=self.timeout
                )
            except requests.exceptions.Timeout:
                logger.warning("Timeout calling %s %s", method, url)
                return ApiResult(ok=False, error=f"Timeout after {self.timeout} seconds")
            except requests.exceptions.ConnectionError:
                logger.warning("Network failure calling %s %s", method, url)
                return ApiResult(ok=False, error="Network failure — could not connect")
            except requests.exceptions.RequestException as exc:
                return ApiResult(ok=False, error=f"Request failure: {exc}")

            # Rate limiting: wait and retry a limited number of times, never loop forever.
            if response.status_code == 429 and attempt < self.max_retries:
                wait = _retry_after_seconds(response, default=2 ** attempt)
                logger.warning("429 received, retrying in %s s", wait)
                time.sleep(wait)
                attempt += 1
                continue

            if 200 <= response.status_code < 300:
                try:
                    data = response.json()
                except ValueError:
                    data = response.text
                return ApiResult(ok=True, status_code=response.status_code, data=data)

            message = STATUS_MESSAGES.get(
                response.status_code,
                "Client error" if response.status_code < 500 else "Server error",
            )
            return ApiResult(ok=False, status_code=response.status_code, error=message)

    # --- operations -------------------------------------------------------
    def get_post(self, post_id: int) -> ApiResult:
        if not isinstance(post_id, int) or post_id < 1:
            return ApiResult(ok=False, error="post_id must be a positive integer")
        return self._request("GET", f"/posts/{post_id}")

    def list_posts(self) -> ApiResult:
        return self._request("GET", "/posts")

    def create_post(self, title: str, body: str, user_id: int) -> ApiResult:
        payload = {"title": title, "body": body, "userId": user_id}
        return self._request("POST", "/posts", json_body=payload)


def _retry_after_seconds(response, default):
    value = response.headers.get("Retry-After")
    try:
        return max(0, int(value))
    except (TypeError, ValueError):
        return default
