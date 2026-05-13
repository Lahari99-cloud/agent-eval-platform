# Agent Eval Platform

Production-style AI agent evaluation platform with:
- FastAPI backend
- Trace ingestion
- Hallucination scoring
- Evaluation APIs
- Docker support
- GitHub Actions CI
- Langfuse/OpenTelemetry-ready architecture

## Run

```bash
docker compose up --build
```

Backend:
http://localhost:8000/docs

## Architecture

- FastAPI
- PostgreSQL-ready schema
- SQLModel
- Evaluation engine
- Trace storage
- CI regression gates