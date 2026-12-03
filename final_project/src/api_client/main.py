"""Command-line demo of the final project.

Run from the final_project folder:
    python src/api_client/main.py
"""

import logging

from client import PostsClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def show(result, label):
    if not result.ok:
        print(f"{label}: failed — {result.error}" + (f" (status {result.status_code})" if result.status_code else ""))
        return False
    return True


def main():
    client = PostsClient()
    print(f"API: {client.base_url}")
    print(f"Authentication header: {'configured' if client.api_key else 'not configured (public API)'}")
    print()

    # 1. One resource
    result = client.get_post(1)
    if show(result, "GET /posts/1"):
        post = result.data
        print(f"GET /posts/1 -> {result.status_code}")
        print(f"  ID: {post['id']}  User: {post['userId']}")
        print(f"  Title: {post['title']}")
    print()

    # 2. A collection
    result = client.list_posts()
    if show(result, "GET /posts"):
        posts = result.data
        print(f"GET /posts -> {result.status_code}, {len(posts)} posts")
        for post in posts[:5]:
            print(f"  {post['id']}. {post['title']}")
    print()

    # 3. Create a resource
    result = client.create_post("My API Lab", "Testing POST request", 1)
    if show(result, "POST /posts"):
        print(f"POST /posts -> {result.status_code}, new id: {result.data.get('id')}")
    print()

    # 4. A resource that does not exist
    show(client.get_post(99999), "GET /posts/99999")

    # 5. Invalid input caught before any request is sent
    show(client.get_post(0), "GET /posts/0")


if __name__ == "__main__":
    main()
