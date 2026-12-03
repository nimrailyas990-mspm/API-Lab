# Phase 06 — From API Integration to Agent Tools

## Task 24 — API tool specification

| Field | Value |
|---|---|
| **Tool Name** | `get_post` |
| **Description** | Retrieves a single post from the JSONPlaceholder API using its ID. |
| **HTTP Method** | GET |
| **Endpoint** | `https://jsonplaceholder.typicode.com/posts/{post_id}` |
| **Required Inputs** | `post_id` (integer, 1 or higher) |
| **Optional Inputs** | `timeout` (seconds, default 10) |
| **Expected Output** | JSON object with `id`, `userId`, `title`, `body` |
| **Possible Errors** | 404 Not Found, 429 Too Many Requests, 500 Server Error, Timeout, Network failure |
| **Authentication Required** | No (public API) |

## Task 25 — Agent tool interface

```
Tool: get_post

Purpose:
  Retrieve a post using its ID.

Input:
  post_id: integer (required) — the ID of the post to retrieve

Output:
  id: integer
  title: string
  body: string
  userId: integer

Possible Errors:
  404      — the post does not exist; tell the user the ID was not found
  429      — rate limit reached; wait and retry later, do not loop
  500      — server error; report the failure
  Timeout  — no response in time; report and optionally retry once
```

The same interface written as a machine-readable tool definition (the format an LLM uses for tool calling):

```json
{
  "name": "get_post",
  "description": "Retrieve a post using its ID.",
  "parameters": {
    "type": "object",
    "properties": {
      "post_id": {"type": "integer", "description": "ID of the post", "minimum": 1}
    },
    "required": ["post_id"]
  }
}
```

**API vs tool:** the API is the interface exposed by the service; the tool is the capability made available to an agent. The tool `get_post` internally calls the API endpoint, validates the input, handles errors and returns only the fields the agent needs. No AI agent is built here — this is only the tool design.
