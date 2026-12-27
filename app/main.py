from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import explanation, prediction
from app.core.config import settings
from app.models.classifier import get_classifier


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the TensorFlow model once at startup, not for every prediction.
    get_classifier()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Potato leaf classification with optional Groq-powered explanations.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction.router, prefix="/api/v1", tags=["Prediction"])
app.include_router(explanation.router, prefix="/api/v1", tags=["Explanation"])


@app.get("/", tags=["Health"])
def home():
    return {"message": "Potato Disease Detection API is running."}


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
