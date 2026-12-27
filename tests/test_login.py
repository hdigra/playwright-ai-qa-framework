"""Authentication E2E test suite for SauceDemo.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest

from src.config.settings import Settings
from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.auth
def test_valid_user_can_login(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    settings: Settings,
) -> None:
    login_page.open()
    login_page.login(
        settings.sauce_username,
        settings.sauce_password.get_secret_value(),
    )
    assert inventory_page.is_loaded()
    assert inventory_page.get_item_count() == 6


@pytest.mark.regression
@pytest.mark.auth
def test_locked_out_user_sees_error(
    login_page: LoginPage,
    settings: Settings,
) -> None:
    login_page.open()
    login_page.login(
        settings.locked_out_username,
        settings.sauce_password.get_secret_value(),
    )
    assert "locked out" in login_page.get_error_message().lower()
