import re

import pytest
from playwright.sync_api import expect

from utils.config import (
    LOCKED_OUT_USER,
    PASSWORD,
    PERFORMANCE_GLITCH_USER,
    STANDARD_USER,
    USERS_WHO_CAN_LOG_IN,
)

# performance_glitch_user is slow to log in on purpose, so it gets a longer wait instead of a fixed sleep.
LOGIN_TIMEOUT_MS = {PERFORMANCE_GLITCH_USER: 15_000}


@pytest.mark.smoke
def test_login_page_loads(login_page):
    expect(login_page.page).to_have_title("Swag Labs")
    expect(login_page.login_button).to_be_visible()


@pytest.mark.smoke
@pytest.mark.parametrize("username", USERS_WHO_CAN_LOG_IN)
def test_valid_user_reaches_inventory(login_page, username):
    """POS-001, run for every account that may log in."""
    inventory = login_page.login(username, PASSWORD)

    expect(inventory.title).to_have_text("Products", timeout=LOGIN_TIMEOUT_MS.get(username, 5_000))
    expect(inventory.page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(inventory.items).to_have_count(6)


@pytest.mark.parametrize(
    ("username", "password", "message"),
    [
        pytest.param("invalid_user", PASSWORD, "Username and password do not match", id="unknown-user"),
        pytest.param(STANDARD_USER, "wrong_password", "Username and password do not match", id="wrong-password"),
        pytest.param("", "", "Username is required", id="empty-credentials"),
        pytest.param(STANDARD_USER, "", "Password is required", id="empty-password"),
        pytest.param("", PASSWORD, "Username is required", id="empty-username"),
        pytest.param(LOCKED_OUT_USER, PASSWORD, "Sorry, this user has been locked out", id="locked-out-user"),
    ],
)
def test_login_is_rejected(login_page, username, password, message):
    """NEG-001 and NEG-002, plus the other ways a login can fail."""
    login_page.login(username, password)

    expect(login_page.error).to_contain_text(message)
    expect(login_page.page).not_to_have_url(re.compile(r"/inventory\.html"))


def test_inventory_requires_login(page):
    page.goto("/inventory.html")

    expect(page.get_by_test_id("error")).to_contain_text(
        "You can only access '/inventory.html' when you are logged in"
    )
