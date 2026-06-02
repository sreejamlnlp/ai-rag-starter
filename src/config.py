"""Central configuration loaded from environment / .env.

Uses pydantic-settings so values are validated and typed. Nothing here
reads secrets at import time beyond what the environment already provides.
"""

from __future__ import annotations

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_env: str = Field(default="development")
    log_level: str = Field(default="INFO")

    # Directories (resolved relative to project root)
    data_dir: Path = Field(default=Path("data"))
    vector_db_dir: Path = Field(default=Path("vector_db"))
    models_dir: Path = Field(default=Path("models"))
    log_dir: Path = Field(default=Path("logs"))

    # Provider / model
    openai_api_key: str = Field(default="")
    embedding_model: str = Field(default="text-embedding-3-small")

    # Vector store
    vector_db_collection: str = Field(default="documents")

    # Ingestion
    chunk_size: int = Field(default=800)
    chunk_overlap: int = Field(default=120)

    def resolve(self, p: Path) -> Path:
        """Return an absolute path anchored at the project root."""
        return p if p.is_absolute() else PROJECT_ROOT / p


settings = Settings()
