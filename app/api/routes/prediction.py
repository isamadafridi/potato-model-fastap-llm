from fastapi import APIRouter, File, UploadFile

from app.schemas.prediction import PredictionResponse
from app.services.prediction_service import predict_image

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    """Classify an uploaded potato leaf image."""
    result = await predict_image(file)
    return result
