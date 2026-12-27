from functools import lru_cache
from pathlib import Path

import tensorflow as tf

from app.core.config import settings

CLASS_NAMES = ["Early Blight", "Late Blight", "Healthy"]


@lru_cache(maxsize=1)
def get_classifier() -> tf.keras.Model:
    """Load the trained Keras model once per application process."""
    model_path = Path(settings.MODEL_PATH)
    if not model_path.is_file():
        raise FileNotFoundError(f"Trained model not found: {model_path}")
    return tf.keras.models.load_model(model_path)
