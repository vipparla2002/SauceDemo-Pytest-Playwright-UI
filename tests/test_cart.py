from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import VALID_USERNAME, VALID_PASSWORD


def test_add_to_cart(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    login.login(VALID_USERNAME, VALID_PASSWORD)

    inventory.add_backpack_to_cart()

    assert "1" in page.locator(".shopping_cart_badge").text_content()