from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import VALID_USERNAME, VALID_PASSWORD


def test_valid_login(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    login.login(VALID_USERNAME, VALID_PASSWORD)

    assert "Products" in inventory.get_title()