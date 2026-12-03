# Phase 05 — Errors, Timeouts & Rate Limits

## Task 21 — Why a timeout is necessary

Without a timeout, `requests.get()` can wait **forever** if the server is slow, overloaded or the network drops the connection. The program would hang and never continue or report an error. `timeout=10` sets an upper limit: if no response arrives within 10 seconds, `requests` raises `Timeout`, which the program catches and reports. See `safe_get()` in `api_client.py`.

## Task 22 — Types of outcome

`api_client.py` distinguishes:

| Outcome | How it is detected |
|---|---|
| Successful request | status code 200 |
| API error | response received with a 4xx/5xx status code |
| Timeout | `requests.exceptions.Timeout` |
| Network / request failure | `requests.exceptions.ConnectionError` / `RequestException` |

## Task 23 — Rate limiting

1. **What is a rate limit?** A rule set by the API provider that limits how many requests a client can make in a period of time (for example, 60 requests per minute).
2. **Why do APIs impose rate limits?** To protect the server from overload, share capacity fairly between users, prevent abuse and control cost.
3. **What does HTTP 429 mean?** *Too Many Requests* — the client has exceeded the allowed number of requests and should wait (often a `Retry-After` header says how long) before trying again.
4. **Why can an automated program generate too many requests?** Loops, retries without delay, many parallel requests or bugs can send hundreds of requests in seconds, much faster than a human ever would.
5. **Why is this especially important for agentic systems?** An agent decides on its own to call tools repeatedly. A loop that keeps retrying a failed tool, or a plan with many steps, can quickly exceed rate limits, cause 429 errors, increase cost and make the agent fail. Agents therefore need limits on steps/retries, back-off delays and proper handling of 429 responses.
