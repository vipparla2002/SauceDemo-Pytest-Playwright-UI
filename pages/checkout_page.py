class CheckoutPage:

    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"
    CONTINUE = "#continue"
    FINISH = "#finish"
    SUCCESS_MSG = ".complete-header"

    def __init__(self, page):
        self.page = page

    def fill_user_info(self, first, last, zip_code):
        self.page.fill(self.FIRST_NAME, first)
        self.page.fill(self.LAST_NAME, last)
        self.page.fill(self.POSTAL_CODE, zip_code)

    def continue_checkout(self):
        self.page.click(self.CONTINUE)

    def finish_order(self):
        self.page.click(self.FINISH)

    def get_success_message(self):
        return self.page.text_content(self.SUCCESS_MSG)