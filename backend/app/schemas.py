from pydantic import BaseModel, Field
from typing import List, Optional


class TraceRequest(BaseModel):
    run_id: str = Field(..., description="Unique run identifier")
    prompt: str
    response: str
    tools_used: List[str] = Field(default_factory=list)
    references: Optional[List[str]] = Field(default_factory=list)


class EvaluationResponse(BaseModel):
    run_id: str
    hallucination_score: float
    groundedness: float
    status: str
    confidence: float
    risk_level: str
    policy_tags: List[str]
    reasoning: str
    recommendations: List[str]
