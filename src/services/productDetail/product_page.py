from playwright.sync_api import Page, expect


class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.name = page.get_by_test_id("product-name")
        self.quantity = page.get_by_test_id("quantity")
        self.add_button = page.get_by_test_id("add-to-cart")
        self.cart_count = page.get_by_test_id("cart-quantity")
        self.added_message = page.get_by_role("alert").filter(has_text="added to shopping cart")

    def open_first_in_stock(self):
        self.page.goto("/")

        in_stock = self.page.locator("a.card").filter(
            has_not=self.page.get_by_test_id("out-of-stock")
        )
        in_stock.first.click()

        # The home page cards also use product-name, so wait for the detail page
        expect(self.add_button).to_be_visible()

        return self

    def set_quantity(self, quantity: int):
        self.quantity.fill(str(quantity))

        return self

    def add_to_cart(self):
        self.add_button.click()

        # Wait for the site to confirm before moving on
        expect(self.added_message).to_be_visible()

        return self

    def open_cart(self):
        self.page.get_by_test_id("nav-cart").click()

        return self
