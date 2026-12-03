# Phase 02 — HTTP Requests, Responses & REST

## Task 04 — Analyze a URL

URL: `https://api.example.com/students/101`

| Part | Value |
|---|---|
| Protocol | `https` |
| Host | `api.example.com` |
| Path | `/students/101` |
| Resource | `students` |
| Resource identifier | `101` |

## Task 05 — REST API Operation Table

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Retrieve all students | GET | `/students` |
| Create a student | POST | `/students` |
| Retrieve student 101 | GET | `/students/101` |
| Update student 101 | PUT | `/students/101` |
| Delete student 101 | DELETE | `/students/101` |

**Why are different HTTP methods used?**
In REST the **endpoint names the resource** and the **method states the action**. The same URL `/students/101` can be read (GET), replaced/updated (PUT) or removed (DELETE). GET only reads data and does not change anything, POST creates a new resource inside a collection, PUT updates an existing one and DELETE removes it. Using the correct method makes the API predictable, lets clients and servers treat safe operations (GET) differently from operations that change data, and keeps the URLs clean.

## Tasks 06–10 — Testing requests

Run the script to perform every request and print the recorded values:

```bash
pip install requests
python phase02/http_requests.py
```

Copy the printed values into the tables below (and keep screenshots in `evidence/`).

### Task 06 — GET requests

| Endpoint | Method | Status code | Response body (title) |
|---|---|---|---|
| /posts/1 | GET | 200 | sunt aut facere repellat provident occaecati excepturi optio reprehenderit |
| /posts/2 | GET | 200 | qui est esse |
| /posts/3 | GET | 200 | ea molestias quasi exercitationem repellat qui ipsa sit aut |

### Task 07 — POST

| Item | Value |
|---|---|
| Method | POST |
| Endpoint | /posts |
| Request body | `{"title": "My API Lab", "body": "Testing POST request", "userId": 1}` |
| Status code | 201 |
| Response body | the same data plus a new `"id": 101` |

### Task 08 — PUT

| Item | Value |
|---|---|
| Method | PUT |
| Endpoint | /posts/1 |
| Request body | `{"id": 1, "title": "Updated API Lab", "body": "Testing PUT request", "userId": 1}` |
| Status code | 200 |
| Response | the updated post returned by the server |

### Task 09 — DELETE

| Item | Value |
|---|---|
| Method | DELETE |
| Endpoint | /posts/1 |
| Status code | 200 |
| Response | `{}` (empty object) |

**What is DELETE intended to do?** DELETE asks the server to remove the resource identified by the URL — here, post 1. (JSONPlaceholder is a practice API, so it *simulates* the deletion and the data is not really removed.)

### Task 10 — HTTP status codes

| Status Code | Meaning | Your Test |
|---|---|---|
| 200 | OK — the request succeeded | GET /posts/1 |
| 201 | Created — a new resource was created | POST /posts |
| 404 | Not Found — the resource does not exist | GET /posts/99999 |

**Success vs not found:** a **2xx** code means the server understood the request and completed it. **404** means the server worked correctly and replied, but the specific resource requested does not exist. Receiving a response is therefore not the same as success — the program must check the status code.
