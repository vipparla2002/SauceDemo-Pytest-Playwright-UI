from pages.base_page import BasePage


class CartPage(BasePage):
    path = "/cart.html"

    def __init__(self, page):
        super().__init__(page)
        self.items = page.get_by_test_id("inventory-item")
        self.checkout_button = page.get_by_test_id("checkout")

    def checkout(self):
        from pages.checkout_page import CheckoutPage

        self.checkout_button.click()
        return CheckoutPage(self.page)
