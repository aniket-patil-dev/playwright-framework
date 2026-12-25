from urllib.parse import urlparse

from playwright.sync_api import Page, expect


class ProductListPage:
    def __init__(self, page: Page):
        self.page = page
        self.cards = page.locator("a.card")
        self.names = self.cards.get_by_test_id("product-name")
        self.no_results = page.get_by_test_id("no-results")

    def open(self):
        self.page.goto("/")
        expect(self.cards.first).to_be_visible()

        return self

    def _products_from(self, action) -> list:
        """Run an action, wait for the product API, and return the products it sent."""

        def is_listing(response):
            path = urlparse(response.url).path
            return (
                response.request.method != "OPTIONS"
                and path in ("/products", "/products/search")
            )

        with self.page.expect_response(is_listing) as info:
            action()

        products = info.value.json()["data"]

        expect(self.names).to_have_text([product["name"] for product in products])

        return products

    def search(self, query: str) -> list:
        self.page.get_by_test_id("search-query").fill(query)

        return self._products_from(self.page.get_by_test_id("search-submit").click)

    def sort_by(self, value: str) -> list:
        dropdown = self.page.get_by_test_id("sort")

        return self._products_from(lambda: dropdown.select_option(value))

    def filter_by_category(self, name: str) -> list:
        checkbox = self.page.get_by_role("checkbox", name=name, exact=True)

        return self._products_from(checkbox.check)

    def filter_by_first_brand(self) -> tuple:
        checkbox = self.page.locator("input[name='brand_id']").first
        brand_id = checkbox.get_attribute("value")

        return brand_id, self._products_from(checkbox.check)

    def lower_max_price(self) -> list:
        max_handle = self.page.get_by_role("slider").nth(1)

        return self._products_from(lambda: max_handle.press("PageDown"))
