from pydantic import BaseModel, Field


class ExplanationRequest(BaseModel):
    category: str
    confidence: float = Field(..., ge=0, le=100)


class ExplanationResponse(BaseModel):
    category: str
    confidence: float
    explanation: str
