from fastapi import APIRouter
from app.schemas import TraceRequest

router = APIRouter()

@router.post("/evaluate")
def evaluate(trace: TraceRequest):
    hallucination_score = 0.08
    groundedness = 0.91

    return {
        "run_id": trace.run_id,
        "hallucination_score": hallucination_score,
        "groundedness": groundedness,
        "status": "pass"
    }

@router.get("/metrics")
def metrics():
    return {
        "total_runs": 24,
        "avg_latency_ms": 441,
        "hallucination_rate": 0.07
    }