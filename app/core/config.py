from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# Project root: potato_model/
PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    APP_NAME: str = "Potato Disease Detection API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Keep the key optional so ML prediction still works without Groq configured.
    GROQ_API_KEY: str | None = None
    GROQ_MODEL: str = "openai/gpt-oss-20b"

    MODEL_PATH: Path = PROJECT_ROOT / "potato_model_mobileNetV2_v1.keras"
    ALLOWED_ORIGINS: list[str] = ["*"]

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
