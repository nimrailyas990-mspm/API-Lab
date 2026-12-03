"""Phase 05 — Errors, timeouts and network failures (Tasks 19–22)."""

import os

import requests

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
TIMEOUT_SECONDS = 10

# Task 20 — a clear message for each status-code case
STATUS_MESSAGES = {
    400: "Bad request — the request was invalid or malformed.",
    401: "Unauthorized — credentials are missing or invalid.",
    404: "Resource not found.",
    429: "Too many requests — rate limit reached. Wait before retrying.",
    500: "Internal server error — the problem is on the server side.",
}


def describe_status(status_code):
    """Return a message for a status code, using its category when not listed."""
    if 200 <= status_code < 300:
        return "Success."
    if status_code in STATUS_MESSAGES:
        return STATUS_MESSAGES[status_code]
    if 400 <= status_code < 500:
        return "Client error — check the request."
    if 500 <= status_code < 600:
        return "Server error — try again later."
    return "Unexpected response."


def safe_get(url):
    """Task 21/22 — GET with a timeout; distinguishes success, API error, timeout and network failure.

    Returns the parsed JSON on success, otherwise None. Never raises.
    """
    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
    except requests.exceptions.Timeout:
        print(f"Timeout: no response within {TIMEOUT_SECONDS} seconds.")
        return None
    except requests.exceptions.ConnectionError:
        print("Network failure: could not connect to the server.")
        return None
    except requests.exceptions.RequestException as error:
        print(f"Request failure: {error}")
        return None

    if response.status_code == 200:
        print(f"Successful request. Status Code: {response.status_code}")
        return response.json()

    # Task 19 — detect the error and stop gracefully instead of crashing
    print("Request failed.")
    print(f"Status Code: {response.status_code}")
    print(describe_status(response.status_code))
    return None


def main():
    print("=== Successful request ===")
    post = safe_get(f"{BASE_URL}/posts/1")
    if post:
        print(f"Title: {post['title']}")
    print()

    print("=== Task 19: resource that does not exist ===")
    safe_get(f"{BASE_URL}/posts/99999")
    print()

    print("=== Task 20: message for each status code ===")
    for code in (200, 400, 401, 404, 429, 500):
        print(f"{code}: {describe_status(code)}")
    print()

    print("=== Task 22: network failure ===")
    safe_get("https://this-host-does-not-exist.invalid/posts/1")


if __name__ == "__main__":
    main()
