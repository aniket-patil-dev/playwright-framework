from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.titles = page.get_by_test_id("product-title")
        self.quantities = page.get_by_test_id("product-quantity")
