"""SauceDemo Inventory Page Object.

Owner: QA-004 — Priya Nair (Page Object Model Engineer)
"""

from __future__ import annotations

from src.core.base_page import BasePage


class InventoryPage(BasePage):
    """Encapsulates product catalog and cart badge interactions."""

    PAGE_TITLE = "[data-test='title']"
    INVENTORY_ITEM = "[data-test='inventory-item']"
    CART_LINK = "[data-test='shopping-cart-link']"
    CART_BADGE = "[data-test='shopping-cart-badge']"
    SORT_DROPDOWN = "[data-test='product-sort-container']"

    def is_loaded(self) -> bool:
        """Return True when the Products header is visible."""
        return self.get_text(self.PAGE_TITLE) == "Products"

    def get_item_count(self) -> int:
        """Return total number of displayed catalog items."""
        return self.page.locator(self.INVENTORY_ITEM).count()

    def add_item_to_cart(self, item_slug: str) -> None:
        """Add an item by SauceDemo data-test slug, e.g. 'sauce-labs-backpack'."""
        self.click(f"[data-test='add-to-cart-{item_slug}']", f"add {item_slug}")

    def get_cart_count(self) -> int:
        """Return the numeric cart badge count, or 0 if badge is hidden."""
        badge = self.page.locator(self.CART_BADGE)
        return int(badge.inner_text().strip()) if badge.is_visible() else 0

    def open_cart(self) -> None:
        """Navigate to the shopping cart page."""
        self.click(self.CART_LINK, "shopping cart link")

    def sort_by(self, value: str) -> None:
        """Sort products using option value (e.g. 'lohi', 'hilo', 'az', 'za')."""
        self.page.locator(self.SORT_DROPDOWN).select_option(value)
