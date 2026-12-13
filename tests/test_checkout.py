import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.config import BACKPACK, CUSTOMER, PASSWORD, PROBLEM_USER


@pytest.fixture
def checkout_page(inventory_page):
    return inventory_page.add_to_cart(BACKPACK).open_cart().checkout()


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "message"),
    [
        pytest.param("", "Doe", "500001", "First Name is required", id="missing-first-name"),
        pytest.param("John", "", "500001", "Last Name is required", id="missing-last-name"),
        pytest.param("John", "Doe", "", "Postal Code is required", id="missing-postal-code"),
        pytest.param("", "", "", "First Name is required", id="all-empty"),
    ],
)
def test_checkout_requires_customer_details(checkout_page, first_name, last_name, postal_code, message):
    """NEG-003, for each mandatory field."""
    checkout_page.fill_information(first_name, last_name, postal_code)

    expect(checkout_page.error).to_contain_text(message)
    expect(checkout_page.page).to_have_url(re.compile(r"/checkout-step-one\.html$"))


@pytest.mark.smoke
def test_complete_purchase_and_logout(inventory_page):
    """POS-003 and E2E-001: login, add to cart, check out, confirm, log out."""
    inventory_page.add_to_cart(BACKPACK)
    expect(inventory_page.cart_badge).to_have_text("1")

    checkout = inventory_page.open_cart().checkout()
    checkout.fill_information(**CUSTOMER)

    expect(checkout.page).to_have_url(re.compile(r"/checkout-step-two\.html$"))
    expect(checkout.items).to_contain_text([BACKPACK])
    expect(checkout.total).to_contain_text(re.compile(r"Total: \$\d+\.\d{2}"))

    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    expect(checkout.cart_badge).to_be_hidden()

    login = checkout.logout()
    expect(login.login_button).to_be_visible()


@pytest.mark.known_defect
@pytest.mark.xfail(reason="saucedemo's problem_user cannot type into Last Name (deliberate bug in the demo app)")
def test_problem_user_can_enter_last_name(page):
    checkout = (
        LoginPage(page).goto().login(PROBLEM_USER, PASSWORD).add_to_cart(BACKPACK).open_cart().checkout()
    )
    checkout.last_name.fill(CUSTOMER["last_name"])

    expect(checkout.last_name).to_have_value(CUSTOMER["last_name"], timeout=2000)
