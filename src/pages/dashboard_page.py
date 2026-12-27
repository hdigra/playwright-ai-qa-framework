"""OrangeHRM Dashboard Page Object backed by configs/locators.properties.

Owner: QA-004 — Priya Nair (Page Object Model Engineer)
"""

from __future__ import annotations

from src.config.settings import get_locator
from src.core.base_page import BasePage


class DashboardPage(BasePage):
    """Encapsulates post-login dashboard verification and logout actions."""

    @property
    def header_title(self) -> str:
        return get_locator("dashboard", "header_title")

    @property
    def user_dropdown(self) -> str:
        return get_locator("dashboard", "user_dropdown")

    @property
    def logout_link(self) -> str:
        return get_locator("dashboard", "logout_link")

    def is_loaded(self) -> bool:
        """Return True when the Dashboard header is visible."""
        return self.get_text(self.header_title) == "Dashboard"

    def logout(self) -> None:
        """Open user menu and sign out of OrangeHRM."""
        self.click(self.user_dropdown, "user profile dropdown")
        self.click(self.logout_link, "logout link")
