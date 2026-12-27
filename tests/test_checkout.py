"""End-to-end cart and checkout workflow tests.

Owner: QA-005 — Noah Kim (Test Automation Engineer)
"""

from __future__ import annotations

import pytest

from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.inventory_page import InventoryPage


@pytest.mark.regression
@pytest.mark.checkout
def test_end_to_end_checkout_flow(
    authenticated_inventory: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    authenticated_inventory.add_item_to_cart("sauce-labs-backpack")
    assert authenticated_inventory.get_cart_count() == 1

    authenticated_inventory.open_cart()
    assert "Sauce Labs Backpack" in cart_page.get_item_names()

    cart_page.proceed_to_checkout()
    checkout_page.fill_customer_info("Noah", "Kim", "94107")
    checkout_page.finish_order()

    assert "Thank you for your order!" in checkout_page.get_confirmation_header()
