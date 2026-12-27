from pydantic import BaseModel, Field


class PredictionResponse(BaseModel):
    category: str = Field(..., description="Predicted potato leaf category")
    confidence: float = Field(..., ge=0, le=100, description="Model score as percentage")
