# AgentMesh Platform

A minimal local-first AgentMesh skeleton with a FastAPI backend, LangGraph/Celery engine, and Next.js frontend.

## Components

- `backend/` — REST/Swagger API, Redis execution stream, SQLAlchemy/Alembic PostgreSQL models
- `engine/` — LangGraph workflow, local/free model providers, Qdrant RAG, Celery workers
- `frontend/` — Agent Studio and Execution Center

## Local development

Start supporting services (PostgreSQL, Redis, Qdrant, and optionally Ollama), then:

```bash
cd backend && pip install -e ".[test]" && uvicorn app.main:app --reload
cd engine && pip install -e ".[test]" && celery -A app.workers.celery_app worker --loglevel=INFO
cd frontend && npm install && npm run dev
```

Copy each component's `.env.example` to `.env` (frontend: `.env.local`) and adjust local service URLs.
