from pages.login_page import LoginPage
from utils.config import INVALID_USERNAME, VALID_PASSWORD


def test_invalid_login(page):

    login = LoginPage(page)

    login.open()
    login.login(INVALID_USERNAME, VALID_PASSWORD)

    assert "Username and password do not match" in login.get_error_message()


def test_empty_login(page):

    login = LoginPage(page)

    login.open()
    login.login("", "")

    assert "Username is required" in login.get_error_message()