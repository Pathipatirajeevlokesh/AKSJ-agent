# AKSJ AI Procurement Voice Agent

Production-ready FastAPI backend foundation for an internal enterprise voice procurement system.

## What is included

- FastAPI application factory and versioned API router structure
- Async SQLAlchemy 2.0 database setup with PostgreSQL support and SQLite fallback
- Pydantic v2 settings loaded from environment variables and `.env`
- Structured logging, request IDs, timing headers, and centralized exception handling
- CORS configuration for a Lovable frontend
- Dockerfile, Docker Compose, and environment template for deployment readiness

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health`
- `GET /version`
- `GET /api/v1/health`
- `GET /api/v1/version`

## Notes

- If `DATABASE_URL` is not set, the app uses SQLite with `aiosqlite`.
- Set `DATABASE_URL` to a PostgreSQL async URL such as `postgresql+asyncpg://user:password@host:5432/dbname` for production.