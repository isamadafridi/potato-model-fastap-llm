import numpy as np

from app.models.classifier import CLASS_NAMES, get_classifier
from app.utils.image_processor import prepare_image
from fastapi import UploadFile


async def predict_image(file: UploadFile) -> dict:
    image_tensor = await prepare_image(file)
    model = get_classifier()
    scores = model.predict(image_tensor, verbose=0)[0]

    predicted_index = int(np.argmax(scores))
    category = CLASS_NAMES[predicted_index]
    confidence = float(scores[predicted_index]) * 100.0

    return {
        "category": category,
        "confidence": round(confidence, 2),
    }
