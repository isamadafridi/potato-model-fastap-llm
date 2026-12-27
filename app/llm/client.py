from langchain_groq import ChatGroq

from app.core.config import settings


def groq(model: str | None = None) -> ChatGroq:
    if not settings.GROQ_API_KEY:
        raise RuntimeError(
            "GROQ_API_KEY is not configured. Add it to the project .env file."
        )

    return ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model=model or settings.GROQ_MODEL,
        temperature=0,
    )
