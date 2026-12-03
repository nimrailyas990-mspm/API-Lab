# Phase 04 — Authentication, API Keys & Secure Configuration

## Task 16 — Public vs Protected API

| | Public API | Protected API |
|---|---|---|
| Credentials required? | No — anyone can call it (e.g. JSONPlaceholder) | Yes — an API key, token or login is required |
| Why authentication is used | Not needed; the data is open | To identify the caller, control who can access or change data, protect private data, apply rate limits and billing per user |
| Example mechanism | None | API key in a header, `Authorization: Bearer TOKEN`, OAuth 2.0 |
| Invalid credentials | Not applicable | The server rejects the request, usually with **401 Unauthorized** (missing/invalid credentials) or **403 Forbidden** (valid but not allowed) |

## Task 17 — Authorization header

See `api_client.py`. It builds the header `Authorization: Bearer <token>` and prints a **sanitized** version so the real token is never shown.

## Task 18 — Credentials in `.env`

1. Copy `.env.example` to `.env` and put your value in it: `API_KEY=your_key_here`
2. `api_client.py` reads it with `os.getenv("API_KEY")` (loaded by `python-dotenv`).
3. `.env` is listed in `.gitignore`, so it is never committed.

Verify it is excluded:

```bash
git status          # .env must NOT appear
git check-ignore -v phase04/.env
```
