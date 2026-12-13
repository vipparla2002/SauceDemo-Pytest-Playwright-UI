from pages.base_page import BasePage


class InventoryPage(BasePage):
    path = "/inventory.html"

    def __init__(self, page):
        super().__init__(page)
        self.items = page.get_by_test_id("inventory-item")

    def item(self, name: str):
        return self.items.filter(has_text=name)

    def add_to_cart(self, name: str):
        self.item(name).get_by_role("button", name="Add to cart").click()
        return self

    def remove_from_cart(self, name: str):
        self.item(name).get_by_role("button", name="Remove").click()
        return self
