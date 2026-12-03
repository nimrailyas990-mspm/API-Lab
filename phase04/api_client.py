"""Phase 04 — Authorization header and credentials loaded from .env (Tasks 17–18)."""

import os

import requests
from dotenv import load_dotenv

load_dotenv()  # reads phase04/.env (or a parent folder's .env) into environment variables

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
API_KEY = os.getenv("API_KEY")  # never written directly in the source code


def build_headers(token):
    """Task 17 — build request headers using the Bearer pattern."""
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }


def sanitize(headers):
    """Return a copy of the headers that is safe to print (token hidden)."""
    safe = dict(headers)
    if "Authorization" in safe:
        safe["Authorization"] = "Bearer ****"
    return safe


def main():
    if not API_KEY:
        print("API_KEY is not set. Copy .env.example to .env and add a value.")
        return

    headers = build_headers(API_KEY)
    print("Request configuration (sanitized):")
    print(f"  URL: {BASE_URL}/posts/1")
    print("  Method: GET")
    print(f"  Headers: {sanitize(headers)}")

    # JSONPlaceholder is public and ignores the header, but this shows how a
    # protected API would be called.
    response = requests.get(f"{BASE_URL}/posts/1", headers=headers, timeout=10)
    print(f"Status: {response.status_code}")
    if response.ok:
        print(f"Title: {response.json()['title']}")


if __name__ == "__main__":
    main()
