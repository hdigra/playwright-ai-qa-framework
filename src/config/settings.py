"""Typed environment configuration backed by property files + secret env vars.

Owner: QA-002 — Maya Patel (Config & Secrets Engineer)
Non-secret settings live in configs/app.properties and configs/locators.properties.
Secrets are read strictly from environment variables or a git-ignored local .env file.
"""

from __future__ import annotations

import configparser
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_PROPERTIES_PATH = PROJECT_ROOT / "configs" / "app.properties"
LOCATORS_PROPERTIES_PATH = PROJECT_ROOT / "configs" / "locators.properties"


def load_properties(path: Path) -> configparser.ConfigParser:
    """Load an INI/.properties configuration file."""
    parser = configparser.ConfigParser()
    if path.exists():
        parser.read(path, encoding="utf-8")
    return parser


_APP_PROPS = load_properties(APP_PROPERTIES_PATH)


def get_locator(section: str, key: str) -> str:
    """Fetch a UI locator from configs/locators.properties."""
    locators = load_properties(LOCATORS_PROPERTIES_PATH)
    return locators.get(section, key)


class Settings(BaseSettings):
    """Centralized, validated runtime settings for local, GitHub Actions, and Jenkins runs."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    test_env: str = Field(default=_APP_PROPS.get("app", "test_env", fallback="staging"))
    base_url: str = Field(
        default=_APP_PROPS.get(
            "app", "base_url", fallback="https://opensource-demo.orangehrmlive.com"
        )
    )
    login_path: str = Field(
        default=_APP_PROPS.get("app", "login_path", fallback="/web/index.php/auth/login")
    )
    dashboard_path: str = Field(
        default=_APP_PROPS.get(
            "app", "dashboard_path", fallback="/web/index.php/dashboard/index"
        )
    )

    browser: Literal["chromium", "firefox", "webkit"] = Field(
        default=_APP_PROPS.get("browser", "name", fallback="chromium")  # type: ignore[arg-type]
    )
    headless: bool = Field(
        default=_APP_PROPS.getboolean("browser", "headless", fallback=True)
    )
    slow_mo_ms: int = Field(
        default=_APP_PROPS.getint("browser", "slow_mo_ms", fallback=0)
    )
    default_timeout_ms: int = Field(
        default=_APP_PROPS.getint("browser", "default_timeout_ms", fallback=15_000)
    )
    capture_trace: str = Field(
        default=_APP_PROPS.get("browser", "capture_trace", fallback="on-first-retry")
    )
    capture_video: str = Field(
        default=_APP_PROPS.get("browser", "capture_video", fallback="retain-on-failure")
    )

    # Credentials stored as SecretStr so they are masked in logs and reprs
    orangehrm_username: str = Field(default="Admin")
    orangehrm_password: SecretStr = Field(default=SecretStr("admin123"))

    # AI Testing configuration (local fallback when no API key is injected)
    ai_provider: Literal["local", "openai", "gemini"] = Field(
        default=_APP_PROPS.get("ai", "provider", fallback="local")  # type: ignore[arg-type]
    )
    ai_model: str = Field(
        default=_APP_PROPS.get("ai", "model", fallback="gpt-4o-mini")
    )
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
