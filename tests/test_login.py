"""Authentication E2E test suite for OrangeHRM.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest

from src.config.settings import Settings
from src.pages.dashboard_page import DashboardPage
from src.pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.auth
def test_valid_user_can_login(
    login_page: LoginPage,
    dashboard_page: DashboardPage,
    settings: Settings,
) -> None:
    login_page.open()
    login_page.login(
        settings.orangehrm_username,
        settings.orangehrm_password.get_secret_value(),
    )
    assert dashboard_page.is_loaded()
    dashboard_page.expect_url_contains(settings.dashboard_path)


@pytest.mark.regression
@pytest.mark.auth
def test_invalid_credentials_shows_error(
    login_page: LoginPage,
) -> None:
    login_page.open()
    login_page.login("InvalidUser", "wrongpassword")
    assert "invalid credentials" in login_page.get_error_message().lower()


@pytest.mark.regression
@pytest.mark.auth
def test_user_can_logout(
    authenticated_dashboard: DashboardPage,
    settings: Settings,
) -> None:
    authenticated_dashboard.logout()
    authenticated_dashboard.expect_url_contains(settings.login_path)
