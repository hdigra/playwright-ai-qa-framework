"""SauceDemo Login Page Object.

Owner: QA-004 — Priya Nair (Page Object Model Engineer)
"""

from __future__ import annotations

from src.core.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates authentication locators and actions on SauceDemo."""

    USERNAME_INPUT = "[data-test='username']"
    PASSWORD_INPUT = "[data-test='password']"
    LOGIN_BUTTON = "[data-test='login-button']"
    ERROR_BANNER = "[data-test='error']"

    def open(self) -> LoginPage:
        """Navigate to the login page."""
        self.navigate("/")
        return self

    def login(self, username: str, password: str) -> None:
        """Sign in with the provided credentials (password is redacted in logs)."""
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password, secret=True)
        self.click(self.LOGIN_BUTTON, "login button")

    def get_error_message(self) -> str:
        """Return the visible login error banner message."""
        return self.get_text(self.ERROR_BANNER)
