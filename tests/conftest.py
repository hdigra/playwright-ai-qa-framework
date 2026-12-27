"""Shared pytest fixtures for Playwright E2E and AI tests.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.config.settings import Settings, get_settings
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage


@pytest.fixture(scope="session")
def settings() -> Settings:
    """Provide validated environment settings for the session."""
    return get_settings()


@pytest.fixture
def login_page(page: Page, settings: Settings) -> LoginPage:
    return LoginPage(page, settings)


@pytest.fixture
def inventory_page(page: Page, settings: Settings) -> InventoryPage:
    return InventoryPage(page, settings)


@pytest.fixture
def cart_page(page: Page, settings: Settings) -> CartPage:
    return CartPage(page, settings)


@pytest.fixture
def checkout_page(page: Page, settings: Settings) -> CheckoutPage:
    return CheckoutPage(page, settings)


@pytest.fixture
def authenticated_inventory(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    settings: Settings,
) -> InventoryPage:
    """Log in using configured credentials and return the loaded InventoryPage."""
    login_page.open()
    login_page.login(
        settings.sauce_username,
        settings.sauce_password.get_secret_value(),
    )
    assert inventory_page.is_loaded(), "Expected Inventory page to load after login."
    return inventory_page
