# Docker & Containerization Standards
Summary: Best practices for writing secure, lightweight, production-ready Dockerfiles.

## Rules
1. Always use multi-stage builds to keep final image sizes under 200MB.
2. Never run containers as `root`; always create and switch to a non-root `appuser`.
3. Pin base image versions explicitly (e.g., `python:3.11-slim`), never use `:latest`.
4. Always include a `.dockerignore` file excluding `.env`, `.git`, `venv/`, and `__pycache__/`.
5. Define a `HEALTHCHECK` instruction for all web services.
