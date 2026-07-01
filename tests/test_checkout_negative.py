from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config import VALID_USERNAME, VALID_PASSWORD


def test_checkout_missing_first_name(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    login.open()
    login.login(VALID_USERNAME, VALID_PASSWORD)

    inventory.add_backpack_to_cart()
    inventory.open_cart()

    cart.proceed_to_checkout()

    checkout.fill_user_info("", "Doe", "500001")
    checkout.continue_checkout()

    error = page.locator("[data-test='error']").text_content()

    assert "First Name is required" in error