# AKSJ-agent

Production-ready FastAPI backend foundation for **AKSJ AI Procurement Voice Agent**.

## Features
- FastAPI + async-first architecture
- Pydantic v2 settings and schemas
- SQLAlchemy 2.0 async database setup
- SQLite default with PostgreSQL-ready connection support
- Clean modular project structure
- CORS configuration, structured JSON logging, request context middleware
- Global exception handlers
- Health and version endpoints
- Docker-ready deployment setup

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## Endpoints
- `GET /health`
- `GET /version`
- `GET /docs`

## Environment
Configure values in `.env`.
