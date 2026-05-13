from fastapi import APIRouter
from app.schemas import TraceRequest, EvaluationResponse

router = APIRouter()


def _calculate_signals(trace: TraceRequest):
    response_len = len(trace.response.split())
    prompt_len = len(trace.prompt.split())
    tools_count = len(trace.tools_used)
    refs_count = len(trace.references or [])

    # Deterministic lightweight heuristics for demo/prototyping
    hallucination_score = max(0.01, round(0.22 - (0.03 * refs_count) - (0.01 * tools_count), 3))
    groundedness = min(0.99, round(0.70 + (0.05 * refs_count) + (0.02 * tools_count), 3))
    confidence = min(0.99, round(0.65 + (0.02 * min(response_len, 20) / 20) + (0.02 * refs_count), 3))

    if hallucination_score <= 0.08 and groundedness >= 0.9:
        risk_level = "low"
        status = "pass"
    elif hallucination_score <= 0.14:
        risk_level = "medium"
        status = "review"
    else:
        risk_level = "high"
        status = "fail"

    policy_tags = []
    if refs_count == 0:
        policy_tags.append("no-citations")
    if tools_count == 0:
        policy_tags.append("no-tool-verification")
    if prompt_len > 120:
        policy_tags.append("long-context")

    recommendations = []
    if "no-citations" in policy_tags:
        recommendations.append("Attach source references to reduce hallucination risk")
    if "no-tool-verification" in policy_tags:
        recommendations.append("Use retrieval/tool calls for factual checks")
    if not recommendations:
        recommendations.append("Quality is stable; continue monitoring drift")

    reasoning = (
        f"Derived from refs={refs_count}, tools={tools_count}, "
        f"hallucination_score={hallucination_score}, groundedness={groundedness}."
    )

    return {
        "hallucination_score": hallucination_score,
        "groundedness": groundedness,
        "status": status,
        "confidence": confidence,
        "risk_level": risk_level,
        "policy_tags": policy_tags,
        "reasoning": reasoning,
        "recommendations": recommendations,
    }


@router.post("/evaluate", response_model=EvaluationResponse)
def evaluate(trace: TraceRequest):
    signals = _calculate_signals(trace)
    return {
        "run_id": trace.run_id,
        **signals,
    }


@router.get("/metrics")
def metrics():
    return {
        "total_runs": 24,
        "avg_latency_ms": 441,
        "hallucination_rate": 0.07,
        "pass_rate": 0.79,
        "review_rate": 0.17,
        "fail_rate": 0.04,
    }
