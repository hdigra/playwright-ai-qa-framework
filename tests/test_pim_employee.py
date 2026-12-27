"""PIM Add Employee workflow validation tests for OrangeHRM.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.pages.dashboard_page import DashboardPage

REQUIRED_FIELD_ERROR = ".oxd-input-field-error-message"


@pytest.mark.regression
def test_pim_add_employee_empty_and_mismatched_password_validation(
    authenticated_dashboard: DashboardPage,
    page: Page,
) -> None:
    page.locator("a.oxd-main-menu-item:has-text('PIM')").click()
    page.wait_for_url("**/pim/viewEmployeeList*")

    page.locator("button:has-text('Add')").click()
    page.wait_for_url("**/pim/addEmployee*")

    # Empty form -> First Name & Last Name required
    page.locator("button[type='submit']:has-text('Save')").click()
    errors = page.locator(REQUIRED_FIELD_ERROR)
    errors.first.wait_for(state="visible")
    assert errors.count() >= 2, f"Expected >=2 required errors, got {errors.count()}"

    # Create Login Details with mismatched passwords
    page.locator("input[name='firstName']").fill("Noah")
    page.locator("input[name='lastName']").fill("Kim")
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
