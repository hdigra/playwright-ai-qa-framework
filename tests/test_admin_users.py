"""Admin System Users E2E search tests for OrangeHRM.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from src.pages.dashboard_page import DashboardPage


@pytest.mark.regression
def test_admin_user_search_nonexistent_shows_no_records(
    authenticated_dashboard: DashboardPage,
    page: Page,
) -> None:
    page.locator("a.oxd-main-menu-item:has-text('Admin')").click()
    page.wait_for_url("**/admin/viewSystemUsers*")

    username_filter = page.locator(".oxd-table-filter input.oxd-input").first
    username_filter.wait_for(state="visible")
    username_filter.fill("nonexistent_qa_user_99999")
    page.locator("button[type='submit']:has-text('Search')").click()

    records_text = page.locator(".orangehrm-horizontal-padding span.oxd-text")
    expect(records_text).to_contain_text("No Records Found", timeout=10_000)
