class CartPage:

    CHECKOUT_BTN = "#checkout"

    def __init__(self, page):
        self.page = page

    def proceed_to_checkout(self):
        self.page.click(self.CHECKOUT_BTN)