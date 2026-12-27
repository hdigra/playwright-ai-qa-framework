"""Complex multi-step workflow, boundary, and session-security tests for OrangeHRM.

Owner: QA-008 — Elena Vance (Negative & Edge-Case Testing Engineer)
Covers real post-login OrangeHRM modules beyond basic login:
  - Sidebar dynamic search filtering (valid vs non-existent query)
  - Admin -> System Users search for non-existent user ("No Records Found")
  - PIM -> Add Employee required field & mismatched login-password validation
  - Post-logout browser Back navigation session security check
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.config.settings import Settings
from src.pages.dashboard_page import DashboardPage

REQUIRED_FIELD_ERROR = ".oxd-input-field-error-message"


@pytest.mark.negative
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


@pytest.mark.negative
def test_admin_user_search_nonexistent_shows_no_records(
    authenticated_dashboard: DashboardPage,
    page: Page,
) -> None:
    page.locator("a.oxd-main-menu-item:has-text('Admin')").click()
    page.wait_for_url("**/admin/viewSystemUsers*")

    # First text input in the filter card is Username
    username_filter = page.locator(".oxd-table-filter input.oxd-input").first
    username_filter.wait_for(state="visible")
    username_filter.fill("nonexistent_qa_user_99999")
    page.locator("button[type='submit']:has-text('Search')").click()

    records_text = page.locator(".orangehrm-horizontal-padding span.oxd-text")
    from playwright.sync_api import expect

    expect(records_text).to_contain_text("No Records Found", timeout=10_000)


@pytest.mark.negative
def test_pim_add_employee_empty_and_mismatched_password_validation(
    authenticated_dashboard: DashboardPage,
    page: Page,
) -> None:
    page.locator("a.oxd-main-menu-item:has-text('PIM')").click()
    page.wait_for_url("**/pim/viewEmployeeList*")

    page.locator("button:has-text('Add')").click()
    page.wait_for_url("**/pim/addEmployee*")

    # Case 1: Submit completely empty form -> First Name & Last Name required
    page.locator("button[type='submit']:has-text('Save')").click()
    errors = page.locator(REQUIRED_FIELD_ERROR)
    errors.first.wait_for(state="visible")
    assert errors.count() >= 2, f"Expected >=2 required errors, got {errors.count()}"

    # Case 2: Fill names, enable Create Login Details, enter mismatched passwords
    page.locator("input[name='firstName']").fill("Elena")
    page.locator("input[name='lastName']").fill("Vance")
    page.locator(".oxd-switch-input").click()

    password_inputs = page.locator("input[type='password']")
    password_inputs.nth(0).wait_for(state="visible")
    password_inputs.nth(0).fill("StrongPass!1")
    password_inputs.nth(1).fill("DifferentPass!2")

    page.locator("button[type='submit']:has-text('Save')").click()
    mismatch_error = page.locator(
        f"{REQUIRED_FIELD_ERROR}:has-text('Passwords do not match')"
    )
    mismatch_error.wait_for(state="visible")
    assert mismatch_error.is_visible()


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
