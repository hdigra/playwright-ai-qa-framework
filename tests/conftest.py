"""Shared pytest fixtures for OrangeHRM Playwright E2E and AI tests.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.config.settings import Settings, get_settings
from src.pages.dashboard_page import DashboardPage
from src.pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings() -> Settings:
    """Provide validated environment settings loaded from configs/app.properties + .env."""
    return get_settings()


@pytest.fixture
def login_page(page: Page, settings: Settings) -> LoginPage:
    return LoginPage(page, settings)


@pytest.fixture
def dashboard_page(page: Page, settings: Settings) -> DashboardPage:
    return DashboardPage(page, settings)


@pytest.fixture
def authenticated_dashboard(
    login_page: LoginPage,
    dashboard_page: DashboardPage,
    settings: Settings,
) -> DashboardPage:
    """Log in using configured credentials and return the loaded DashboardPage."""
    login_page.open()
    login_page.login(
        settings.orangehrm_username,
        settings.orangehrm_password.get_secret_value(),
    )
    assert dashboard_page.is_loaded(), "Expected OrangeHRM Dashboard to load after login."
    return dashboard_page
