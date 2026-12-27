"""SauceDemo Checkout Page Object.

Owner: QA-004 — Priya Nair (Page Object Model Engineer)
"""

from __future__ import annotations

from src.core.base_page import BasePage


class CheckoutPage(BasePage):
    """Encapsulates checkout information, overview, and order confirmation."""

    FIRST_NAME = "[data-test='firstName']"
    LAST_NAME = "[data-test='lastName']"
    POSTAL_CODE = "[data-test='postalCode']"
    CONTINUE_BUTTON = "[data-test='continue']"
    FINISH_BUTTON = "[data-test='finish']"
    COMPLETE_HEADER = "[data-test='complete-header']"

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Fill checkout customer details and continue."""
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON, "continue button")

    def finish_order(self) -> None:
        """Complete the checkout order."""
        self.click(self.FINISH_BUTTON, "finish button")

    def get_confirmation_header(self) -> str:
        """Return the order completion header text."""
        return self.get_text(self.COMPLETE_HEADER)
