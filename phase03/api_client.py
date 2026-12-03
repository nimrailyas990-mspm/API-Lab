"""Phase 03 — JSON & Python API Integration (Tasks 11–15)."""

import json
import os

import requests

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


def task11_student_record():
    """Task 11 — JSON object and the equivalent Python dictionary."""
    student_json = '{"name": "Ali", "marks": 85, "program": "BSCS"}'
    student = json.loads(student_json)  # JSON text -> Python dictionary

    print("Task 11 — Student record")
    print(f"Name: {student['name']}")
    print(f"Marks: {student['marks']}")
    print(f"Program: {student['program']}")
    print()


def task12_student_array():
    """Task 12 — JSON array stored as a list of dictionaries."""
    students_json = """
    [
        {"id": 1, "name": "Ali"},
        {"id": 2, "name": "Sara"},
        {"id": 3, "name": "Ahmed"}
    ]
    """
    students = json.loads(students_json)

    print("Task 12 — Students")
    for student in students:
        print(f"ID: {student['id']}  Name: {student['name']}")
    print()


def get_post(post_id):
    """Send a GET request for one post and return the response."""
    return requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)


def task13_first_api_client():
    """Task 13 — first Python API client."""
    print("Task 13 — First API client")
    response = get_post(1)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        post = response.json()
        print(f"Post ID: {post['id']}")
        print(f"Title: {post['title']}")
        print(f"Body: {post['body']}")
    print()


def task14_multiple_records():
    """Task 14 — retrieve /posts/1, /posts/2 and /posts/3 with a loop."""
    print("Task 14 — Multiple records")
    for post_id in range(1, 4):
        response = get_post(post_id)
        if response.status_code == 200:
            print(f"Post {post_id}: {response.json()['title']}")
        else:
            print(f"Post {post_id}: request failed with status {response.status_code}")
    print()


def task15_collection():
    """Task 15 — retrieve and process the whole /posts collection."""
    print("Task 15 — Collection")
    response = requests.get(f"{BASE_URL}/posts", timeout=10)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        posts = response.json()
        print(f"Number of posts returned: {len(posts)}")
        print("First five titles:")
        for post in posts[:5]:
            print(f"  {post['id']}. {post['title']}")
    print()


def main():
    task11_student_record()
    task12_student_array()
    task13_first_api_client()
    task14_multiple_records()
    task15_collection()


if __name__ == "__main__":
    main()
