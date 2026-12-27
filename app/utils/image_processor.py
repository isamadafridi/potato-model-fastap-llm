import io

import numpy as np
import tensorflow as tf
from PIL import Image, UnidentifiedImageError
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from fastapi import HTTPException, UploadFile


async def prepare_image(file: UploadFile) -> tf.Tensor:
    """Read an uploaded image and apply the same preprocessing as training."""
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=415, detail="Please upload an image file.")

    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Uploaded image is empty.")

    try:
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        image = image.resize((256, 256))
    except (UnidentifiedImageError, OSError):
        raise HTTPException(status_code=400, detail="Invalid or unsupported image.")

    image_array = np.asarray(image, dtype=np.float32)
    image_array = preprocess_input(image_array)
    return tf.expand_dims(image_array, axis=0)
