from playwright.sync_api import Page


class BasePage:
    """Shared parts of every page. Locators use data-test (see conftest.py) and Playwright auto-waits."""

    path = "/"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_test_id("title")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")

    def goto(self):
        # Relative path: pytest-playwright resolves it against base_url in pytest.ini.
        self.page.goto(self.path)
        return self

    def open_cart(self):
        from pages.cart_page import CartPage

        self.cart_link.click()
        return CartPage(self.page)

    def logout(self):
        from pages.login_page import LoginPage

        self.menu_button.click()
        self.logout_link.click()
        return LoginPage(self.page)
