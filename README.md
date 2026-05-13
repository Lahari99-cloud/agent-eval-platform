# Agent Eval Platform

Production-style AI agent evaluation platform with deterministic scoring, governance signals, and CI-friendly APIs.

## Why this is unique for 2026

- **Deterministic eval signals** for reproducible benchmarking
- **Governance-ready output**: risk levels, policy tags, confidence, recommendations
- **Trace-centric architecture** for agent reliability workflows
- **FastAPI + Docker** for easy deployment and integration
- **Extensible schema** for future RAG/tool-augmented audits

## Features

- FastAPI backend
- Trace ingestion endpoint
- Hallucination + groundedness scoring
- Confidence and risk classification
- Policy tag generation (e.g., no-citations, no-tool-verification)
- Metrics endpoint for dashboarding

## API Endpoints

- `GET /` → Health
- `POST /evaluate` → Evaluate a trace
- `GET /metrics` → Aggregate eval metrics

## Example Evaluate Request

```json
{
  "run_id": "run_001",
  "prompt": "Summarize customer complaints and cite sources",
  "response": "Top complaints include network outages and billing delays...",
  "tools_used": ["retriever", "sql_tool"],
  "references": ["ticket_db:2026-11", "kb:billing-policy-v3"]
}
```

## Demo Video

> Add your recording link here after upload.

- **YouTube:** `https://youtu.be/REPLACE_WITH_AGENT_EVAL_DEMO`
- **Loom:** `https://www.loom.com/share/REPLACE_WITH_AGENT_EVAL_DEMO`
- **Narration script (female voice):** `docs/demo_video_script.md`

Suggested demo flow (2–4 min):
1. Show API docs at `/docs`
2. Send one low-quality and one high-quality trace
3. Compare risk levels/policy tags/recommendations
4. Show `/metrics` output

## Run

```bash
docker compose up --build
```

Backend docs:

```text
http://localhost:8000/docs
```
