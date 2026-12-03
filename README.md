# API-Lab — Week 02

**Agentic AI Systems Engineering (FA26) — APIs, REST and External Services**

| Folder | Contents |
|---|---|
| `phase01/` | Tasks 01–03 — API and client-server fundamentals (`answers.md`) |
| `phase02/` | Tasks 04–10 — HTTP, REST, status codes (`answers.md`, `http_requests.py`) |
| `phase03/` | Tasks 11–15 — JSON and the first Python API client (`api_client.py`) |
| `phase04/` | Tasks 16–18 — authentication header and `.env` credentials |
| `phase05/` | Tasks 19–23 — errors, timeouts, network failures, rate limits |
| `phase06/` | Tasks 24–25 — API tool specification (`tool_specification.md`) |
| `final_project/` | Task 26 — complete API client with documentation |
| `evidence/` | Screenshots (see `evidence/README.md`) |

## Setup

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install requests python-dotenv
```

## Run

```bash
python phase02/http_requests.py
python phase03/api_client.py
copy phase04\.env.example phase04\.env     # then edit the value
python phase04/api_client.py
python phase05/api_client.py
cd final_project && python src/api_client/main.py
```

`.env` files are ignored by Git — never commit a real API key.
