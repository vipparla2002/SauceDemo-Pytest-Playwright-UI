class InventoryPage:

    ADD_BACKPACK = "#add-to-cart-sauce-labs-backpack"
    CART_ICON = ".shopping_cart_link"
    TITLE = ".title"

    def __init__(self, page):
        self.page = page

    def add_backpack_to_cart(self):
        self.page.click(self.ADD_BACKPACK)

    def open_cart(self):
        self.page.click(self.CART_ICON)

    def get_title(self):
        return self.page.text_content(self.TITLE)