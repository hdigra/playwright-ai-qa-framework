"""OrangeHRM Login Page Object backed by configs/locators.properties.

Owner: QA-004 — Priya Nair (Page Object Model Engineer)
"""

from __future__ import annotations

from src.config.settings import get_locator
from src.core.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates authentication locators and actions on OrangeHRM."""

    @property
    def username_input(self) -> str:
        return get_locator("login", "username_input")

    @property
    def password_input(self) -> str:
        return get_locator("login", "password_input")

    @property
    def submit_button(self) -> str:
        return get_locator("login", "submit_button")

    @property
    def error_banner(self) -> str:
        return get_locator("login", "error_banner")

    def open(self) -> LoginPage:
        """Navigate to the OrangeHRM login page from app.properties."""
        self.navigate(self.settings.login_path)
        return self

    def login(self, username: str, password: str) -> None:
        """Sign in with the provided credentials (password is redacted in logs)."""
        self.fill(self.username_input, username)
        self.fill(self.password_input, password, secret=True)
        self.click(self.submit_button, "login submit button")

    def get_error_message(self) -> str:
        """Return the visible login error banner message."""
        return self.get_text(self.error_banner)
