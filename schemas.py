
from pydantic import BaseModel

class TranscriptionResponse(BaseModel):
    text: str
    language: str | None = None
    model: str
    asr_latency_ms: float
    total_latency_ms: float
