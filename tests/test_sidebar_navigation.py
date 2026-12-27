"""Sidebar navigation search E2E tests for OrangeHRM.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.pages.dashboard_page import DashboardPage


@pytest.mark.regression
def test_sidebar_search_filters_and_handles_no_match(
    authenticated_dashboard: DashboardPage,
    page: Page,
) -> None:
    search_input = page.locator("input[placeholder='Search']")
    menu_items = page.locator("ul.oxd-main-menu li a.oxd-main-menu-item")

    search_input.wait_for(state="visible")
    search_input.fill("xyznonexistent123")
    page.wait_for_timeout(300)
    assert menu_items.count() == 0, (
        f"Expected 0 menu items for invalid search, got {menu_items.count()}"
    )

    search_input.fill("PIM")
    page.wait_for_timeout(300)
    assert menu_items.count() >= 1
    assert "PIM" in menu_items.first.inner_text()
