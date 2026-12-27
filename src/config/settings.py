"""Typed environment configuration using Pydantic Settings.

Owner: QA-002 — Maya Patel (Config & Secrets Engineer)
Secrets are read strictly from environment variables or a git-ignored local .env file.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Centralized, validated runtime settings for local, GitHub Actions, and Jenkins runs."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    test_env: Literal["dev", "staging", "prod"] = "staging"
    base_url: str = "https://www.saucedemo.com"
    browser: Literal["chromium", "firefox", "webkit"] = "chromium"
    headless: bool = True
    slow_mo_ms: int = 0
    default_timeout_ms: int = 10_000
    capture_trace: Literal["off", "on", "on-first-retry", "retain-on-failure"] = "on-first-retry"
    capture_video: Literal["off", "on", "retain-on-failure"] = "retain-on-failure"

    # Credentials stored as SecretStr so they are masked in logs and reprs
    sauce_username: str = Field(default="standard_user")
    sauce_password: SecretStr = Field(default=SecretStr("secret_sauce"))
    locked_out_username: str = Field(default="locked_out_user")

    # AI Testing configuration (local fallback when no API key is injected)
    ai_provider: Literal["local", "openai", "gemini"] = "local"
    ai_model: str = "gpt-4o-mini"
    ai_api_key: SecretStr | None = None

    @property
    def is_ai_live_enabled(self) -> bool:
        """Return True only when an external AI provider and API key are configured."""
        return (
            self.ai_provider != "local"
            and self.ai_api_key is not None
            and bool(self.ai_api_key.get_secret_value().strip())
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached Settings instance for the current test session."""
    return Settings()
