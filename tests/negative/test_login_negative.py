"""Negative, boundary, security-input, and auth-bypass tests for OrangeHRM.

Owner: QA-008 — Elena Vance (Negative & Edge-Case Testing Engineer)
Validates that the application rejects malformed/unauthorized input safely
and never leaks stack traces, bypasses auth, or executes injected scripts.
"""

from __future__ import annotations

import pytest
from playwright.sync_api import Page

from src.config.settings import Settings
from src.pages.login_page import LoginPage

REQUIRED_FIELD_ERROR = ".oxd-input-field-error-message"


@pytest.mark.negative
@pytest.mark.auth
def test_empty_credentials_show_two_required_errors(
    login_page: LoginPage,
    page: Page,
    settings: Settings,
) -> None:
    login_page.open()
    login_page.click(login_page.submit_button, "login submit button (empty form)")

    errors = page.locator(REQUIRED_FIELD_ERROR)
    errors.first.wait_for(state="visible")
    assert errors.count() == 2, f"Expected 2 'Required' errors, got {errors.count()}"
    assert all(text.strip() == "Required" for text in errors.all_inner_texts())
    assert settings.login_path in page.url


@pytest.mark.negative
@pytest.mark.auth
def test_empty_password_shows_required_error(
    login_page: LoginPage,
    page: Page,
    settings: Settings,
) -> None:
    login_page.open()
    login_page.fill(login_page.username_input, settings.orangehrm_username)
    login_page.click(login_page.submit_button, "login submit button (no password)")

    errors = page.locator(REQUIRED_FIELD_ERROR)
    errors.first.wait_for(state="visible")
    assert errors.count() == 1
    assert errors.first.inner_text().strip() == "Required"
    assert settings.login_path in page.url


@pytest.mark.negative
@pytest.mark.auth
def test_empty_username_shows_required_error(
    login_page: LoginPage,
    page: Page,
    settings: Settings,
) -> None:
    login_page.open()
    login_page.fill(
        login_page.password_input,
        settings.orangehrm_password.get_secret_value(),
        secret=True,
    )
    login_page.click(login_page.submit_button, "login submit button (no username)")

    errors = page.locator(REQUIRED_FIELD_ERROR)
    errors.first.wait_for(state="visible")
    assert errors.count() == 1
    assert errors.first.inner_text().strip() == "Required"
    assert settings.login_path in page.url


@pytest.mark.negative
@pytest.mark.auth
@pytest.mark.parametrize(
    ("label", "username", "password"),
    [
        ("whitespace_only", "   ", "   "),
        ("sql_injection_payload", "' OR '1'='1", "' OR '1'='1"),
        ("xss_payload", "<script>alert(1)</script>", "invalid123"),
        ("wrong_case_password", "Admin", "ADMIN123"),
    ],
)
def test_malicious_or_malformed_login_is_rejected(
    login_page: LoginPage,
    page: Page,
    settings: Settings,
    label: str,
    username: str,
    password: str,
) -> None:
    dialogs_triggered: list[str] = []
    page.on("dialog", lambda d: (dialogs_triggered.append(d.message), d.dismiss()))

    login_page.open()
    login_page.login(username, password)

    assert not dialogs_triggered, f"XSS/dialog executed for {label}: {dialogs_triggered}"

    # Either inline Required validation (for whitespace-only) or Invalid credentials banner
    if label == "whitespace_only":
        errors = page.locator(REQUIRED_FIELD_ERROR)
        errors.first.wait_for(state="visible")
        assert errors.count() >= 1
    else:
        err = login_page.get_error_message().lower()
        assert "invalid credentials" in err, f"Unexpected error for {label}: {err}"

    assert settings.dashboard_path not in page.url
    assert settings.login_path in page.url


@pytest.mark.negative
@pytest.mark.auth
def test_unauthenticated_dashboard_access_redirects_to_login(
    page: Page,
    settings: Settings,
) -> None:
    target_url = f"{settings.base_url.rstrip('/')}{settings.dashboard_path}"
    page.goto(target_url, wait_until="domcontentloaded")
    page.wait_for_url(f"**{settings.login_path}*")
    assert settings.login_path in page.url
