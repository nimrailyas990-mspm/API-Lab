# Week 02 Final Project — Complete API Client

A small Python application that demonstrates everything from Phases 01–05: API communication, JSON processing, authentication through environment variables, error handling, timeouts and rate limiting.

## Setup and run

```bash
cd final_project
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env            # Linux/macOS: cp .env.example .env
python src/api_client/main.py
```

## API documentation

**Base URL:** `https://jsonplaceholder.typicode.com`
**Authentication:** none required (public API). If `API_KEY` is set in `.env`, it is sent as `Authorization: Bearer <API_KEY>`. The key is never hard-coded or printed.

### GET `/posts/{post_id}` — retrieve one post

| | |
|---|---|
| Method | GET |
| Required parameter | `post_id` — integer ≥ 1 (path) |
| Request body | none |
| Response | `{"userId": int, "id": int, "title": str, "body": str}` |
| Errors | 404 not found, 429 rate limit, 500 server error, timeout, network failure |

### GET `/posts` — retrieve all posts

| | |
|---|---|
| Method | GET |
| Parameters | none |
| Response | JSON array of post objects (100 posts) |
| Errors | 429, 500, timeout, network failure |

### POST `/posts` — create a post

| | |
|---|---|
| Method | POST |
| Request body | `{"title": str, "body": str, "userId": int}` |
| Response | 201 Created — the post with a new `id` |
| Errors | 400 bad request, 401 if a protected API rejects credentials, 429, 500 |

## Error handling

| Situation | Behaviour |
|---|---|
| 2xx | data returned (`ApiResult.ok = True`) |
| 401 / 403 | "Authentication failed" / "Forbidden" message |
| 404 | "Resource not found" |
| 429 | waits (`Retry-After` header or 1 s, 2 s) and retries at most twice |
| 5xx | "Server error" |
| Timeout | requests stop after 10 seconds and an error is returned |
| Network failure | "Network failure — could not connect" |
| Invalid input | `post_id` checked before any request is sent |

The program never crashes on these errors: every call returns an `ApiResult` with `ok`, `status_code`, `data` and `error`.

## From API operation to agent tool

`PostsClient.get_post(post_id)` already has the shape of an agent tool: a clear name, one validated input, a structured output and explicit errors. An agent could be given it as the tool `get_post` (see `../phase06/tool_specification.md`): the LLM chooses the tool and supplies `post_id`, the code calls the API, and the `ApiResult` (data or error) is returned to the agent as its observation. The retry limit prevents an agent from flooding the API with requests.
