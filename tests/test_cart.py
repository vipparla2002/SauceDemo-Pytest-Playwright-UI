import pytest
from playwright.sync_api import expect

from utils.config import BACKPACK


@pytest.mark.smoke
def test_add_product_to_cart(inventory_page):
    """POS-002."""
    inventory_page.add_to_cart(BACKPACK)

    expect(inventory_page.item(BACKPACK).get_by_role("button", name="Remove")).to_be_visible()
    expect(inventory_page.cart_badge).to_have_text("1")

    cart = inventory_page.open_cart()
    expect(cart.items).to_have_count(1)
    expect(cart.items.first).to_contain_text(BACKPACK)


def test_remove_product_from_cart(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.remove_from_cart(BACKPACK)

    expect(inventory_page.cart_badge).to_be_hidden()
    expect(inventory_page.open_cart().items).to_have_count(0)


def test_cart_keeps_several_products(inventory_page):
    names = [BACKPACK, "Sauce Labs Bike Light", "Sauce Labs Onesie"]
    for name in names:
        inventory_page.add_to_cart(name)

    expect(inventory_page.cart_badge).to_have_text(str(len(names)))
    expect(inventory_page.open_cart().items).to_have_count(len(names))
