# Portfolio Backend (FastAPI)

REST API powering Brian Chepyegon's portfolio site. Fully decoupled from the
frontend — communicates only over HTTP/JSON, so it can be deployed and scaled
independently (Railway, Render, Fly.io, ECS, etc).

## Stack
FastAPI · SQLAlchemy 2.0 · Alembic · PostgreSQL (SQLite fallback for local dev) · JWT auth · Pytest

## Quick start
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # edit values, especially SECRET_KEY
python -m app.seed            # creates admin user + 5 dummy projects
uvicorn app.main:app --reload
```
API docs: http://localhost:8000/api/docs

## Database migrations (PostgreSQL in production)
```bash
alembic revision --autogenerate -m "init"
alembic upgrade head
```
SQLite (default DATABASE_URL) auto-creates tables on startup for zero-config local dev.

## Auth
`POST /api/v1/auth/login` with the seeded admin email/password returns a JWT.
Send it as `Authorization: Bearer <token>` on write endpoints (POST/PATCH/DELETE).

## Tests
```bash
pytest -v --tb=short
```

## Project layout
```
app/
  core/       settings, JWT + password hashing
  db/         engine/session, declarative base
  models/     SQLAlchemy ORM models
  schemas/    Pydantic request/response models
  crud/       DB access layer (generic base + per-resource)
  api/v1/     routers/endpoints
  main.py     app factory, middleware, security headers
  seed.py     idempotent seed data (5 dummy projects)
```
