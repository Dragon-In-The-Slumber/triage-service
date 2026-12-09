# triage-service

An alert arrives over HTTP; an agent investigates it with tools served over MCP and
returns a structured summary. Work in progress: only the skeleton and deploy pipeline exist.

## Run locally

```sh
uv sync
uv run pytest
docker compose up --build   # API on http://localhost:8000/health
```

## Author

Abhinav Sahu. MIT licensed.
