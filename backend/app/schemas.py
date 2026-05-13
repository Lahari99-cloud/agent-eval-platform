from pydantic import BaseModel
from typing import List

class TraceRequest(BaseModel):
    run_id: str
    prompt: str
    response: str
    tools_used: List[str]