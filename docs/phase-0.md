# Phase 0: how it works

**Request path.** Fly's proxy terminates HTTPS and forwards to uvicorn on port 8000.
uvicorn calls `app.main:create_app` (`--factory`), which builds `Settings` from env vars
before serving anything.

**Fail at boot.** `Settings.build_version` has `min_length=1` and no default. The
Dockerfile's `ARG BUILD_VERSION` also has no default, so an image built without
`--build-arg BUILD_VERSION=...` gets an empty value, `create_app` raises
`ValidationError`, the process exits, and Fly's health check never passes. Tested in
`tests/test_health.py`.

**Deploy path.** Push to `main` → `test` job (ruff, ruff format, pytest) → `deploy` job:
`flyctl deploy --local-only` builds the image on the GitHub runner with
`BUILD_VERSION=<commit sha>`, pushes it to `registry.fly.io`, and replaces the machine.
Pull requests run `test` plus a plain `docker build`, and never deploy.

**How to verify ("Done when").** After a merge to `main`,
`curl https://<app>.fly.dev/health` returns `{"status":"ok","version":"<that commit's sha>"}`.
The version changes with every commit, so a stale deploy is visible.

**Limits.** No database yet (Postgres runs only in local Compose). One machine that
auto-stops when idle, so the first request after idle has a cold start of a few seconds.
