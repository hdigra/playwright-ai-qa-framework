"""SauceDemo Shopping Cart Page Object.

Owner: QA-004 — Priya Nair (Page Object Model Engineer)
"""

from __future__ import annotations

from src.core.base_page import BasePage


class CartPage(BasePage):
    """Encapsulates cart line items and checkout trigger."""

    CART_ITEM_NAME = "[data-test='inventory-item-name']"
    CHECKOUT_BUTTON = "[data-test='checkout']"

    def get_item_names(self) -> list[str]:
        """Return names of all items currently in the cart."""
        return [
            el.strip()
            for el in self.page.locator(self.CART_ITEM_NAME).all_inner_texts()
        ]

    def proceed_to_checkout(self) -> None:
        """Click the Checkout button."""
        self.click(self.CHECKOUT_BUTTON, "checkout button")
