from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Covers the three checkout steps: your information, overview and complete."""

    path = "/checkout-step-one.html"

    def __init__(self, page):
        super().__init__(page)
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.finish_button = page.get_by_test_id("finish")
        self.error = page.get_by_test_id("error")
        self.items = page.get_by_test_id("inventory-item")
        self.total = page.get_by_test_id("total-label")
        self.complete_header = page.get_by_test_id("complete-header")

    def fill_information(self, first_name: str = "", last_name: str = "", postal_code: str = ""):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.continue_button.click()
        return self

    def finish(self):
        self.finish_button.click()
        return self
