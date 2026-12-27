from fastapi import APIRouter, HTTPException

from app.models.classifier import CLASS_NAMES
from app.schemas.explanation import ExplanationRequest, ExplanationResponse
from app.services.llm_service import generate_explanation

router = APIRouter()


@router.post("/explain", response_model=ExplanationResponse)
def explain(data: ExplanationRequest):
    """Generate a farmer-friendly explanation for an ML prediction."""
    if data.category not in CLASS_NAMES:
        raise HTTPException(status_code=400, detail="Invalid disease category.")

    try:
        explanation = generate_explanation(data.category, data.confidence)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        # Avoid exposing provider credentials or internal exception details.
        raise HTTPException(
            status_code=502,
            detail="The explanation service could not generate a response.",
        )

    return {
        "category": data.category,
        "confidence": data.confidence,
        "explanation": explanation,
    }
