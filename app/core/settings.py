from functools import lru_cache
from typing import Literal

from pydantic import AnyHttpUrl, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "AKSJ AI Procurement Voice Agent"
    app_env: Literal["development", "testing", "staging", "production"] = "development"
    app_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    log_level: str = "INFO"
    log_format: Literal["json", "plain"] = "json"
    database_url: str | None = None
    database_echo: bool = False
    lovable_frontend_url: AnyHttpUrl | None = None
    cors_allowed_origins: list[str] = Field(default_factory=list)
    cors_allow_credentials: bool = True
    cors_allow_methods: list[str] = Field(default_factory=lambda: ["*"])
    cors_allow_headers: list[str] = Field(default_factory=lambda: ["*"])
    title: str = "AKSJ AI Procurement Voice Agent API"
    description: str = "Backend foundation for an enterprise AI procurement voice agent."
    docs_url: str = "/docs"
    redoc_url: str = "/redoc"
    openapi_url: str = "/openapi.json"

    @field_validator("cors_allowed_origins", mode="before")
    @classmethod
    def parse_cors_allowed_origins(cls, value: object) -> list[str]:
        if value in (None, "", []):
            return []
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        if isinstance(value, list):
            return [str(item).strip() for item in value if str(item).strip()]
        raise TypeError("cors_allowed_origins must be a comma-separated string or list")

    @field_validator("database_url", mode="before")
    @classmethod
    def default_database_url(cls, value: object) -> str:
        if isinstance(value, str) and value.strip():
            return value.strip()
        return "sqlite+aiosqlite:///./aksj.db"

    @property
    def effective_cors_allowed_origins(self) -> list[str]:
        origins = list(self.cors_allowed_origins)
        if self.lovable_frontend_url:
            origins.append(str(self.lovable_frontend_url))
        return sorted({origin for origin in origins if origin})

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
