"""Session security and auth-bypass negative tests for OrangeHRM.

Owner: QA-008 — Elena Vance (Negative & Edge-Case Testing Engineer)
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.config.settings import Settings
from src.pages.dashboard_page import DashboardPage


@pytest.mark.negative
@pytest.mark.auth
def test_browser_back_after_logout_does_not_restore_session(
    authenticated_dashboard: DashboardPage,
    page: Page,
    settings: Settings,
) -> None:
    authenticated_dashboard.logout()
    page.wait_for_url(f"**{settings.login_path}*")

    page.go_back(wait_until="domcontentloaded")
    page.wait_for_load_state("networkidle")
    assert settings.login_path in page.url, (
        f"Expected redirect to login after browser Back, but landed on {page.url}"
    )
