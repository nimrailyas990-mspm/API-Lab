"""Phase 02 — Tasks 06–10: perform GET, POST, PUT and DELETE requests and record the results."""

import json
import os

import requests

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


def record(method, endpoint, response, request_body=None):
    print(f"Method:      {method}")
    print(f"Endpoint:    {endpoint}")
    if request_body is not None:
        print(f"Request body: {json.dumps(request_body)}")
    print(f"Status code: {response.status_code}")
    try:
        body = response.json()
    except ValueError:
        body = response.text
    print(f"Response:    {json.dumps(body, indent=2) if not isinstance(body, str) else body}")
    print("-" * 60)


def main():
    # Task 06 — GET requests
    print("=== Task 06: GET ===")
    for post_id in (1, 2, 3):
        endpoint = f"/posts/{post_id}"
        record("GET", endpoint, requests.get(BASE_URL + endpoint, timeout=10))

    # Task 07 — POST
    print("=== Task 07: POST ===")
    new_post = {"title": "My API Lab", "body": "Testing POST request", "userId": 1}
    record("POST", "/posts", requests.post(BASE_URL + "/posts", json=new_post, timeout=10), new_post)

    # Task 08 — PUT
    print("=== Task 08: PUT ===")
    updated_post = {"id": 1, "title": "Updated API Lab", "body": "Testing PUT request", "userId": 1}
    record("PUT", "/posts/1", requests.put(BASE_URL + "/posts/1", json=updated_post, timeout=10), updated_post)

    # Task 09 — DELETE
    print("=== Task 09: DELETE ===")
    record("DELETE", "/posts/1", requests.delete(BASE_URL + "/posts/1", timeout=10))

    # Task 10 — status codes 200, 201, 404
    print("=== Task 10: status codes ===")
    print("200 ->", requests.get(BASE_URL + "/posts/1", timeout=10).status_code)
    print("201 ->", requests.post(BASE_URL + "/posts", json=new_post, timeout=10).status_code)
    print("404 ->", requests.get(BASE_URL + "/posts/99999", timeout=10).status_code)


if __name__ == "__main__":
    main()
