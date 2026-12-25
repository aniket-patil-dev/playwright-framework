from playwright.sync_api import Page, expect
from collections import defaultdict


def get_all_products(page: Page):
    all_products = defaultdict(list)

    page.goto("/")

    nav_next = page.locator("ul.pagination li:last-child button")
    nav_next_parent = page.locator("ul.pagination li:last-child")

    products = page.locator("div.col-md-9 .container a.card")

    while True:
        # count() does not wait, so wait for the cards to render first
        expect(products.first).to_be_visible()

        for i in range(products.count()):
            product = products.nth(i)

            product_name = product.locator(".card-title").inner_text()

            if product.locator("[data-test='out-of-stock']").count() > 0:
                all_products["out_of_stock"].append(product_name)
            else:
                all_products["in_stock"].append(product_name)

        if "disabled" in (nav_next_parent.get_attribute("class") or ""):
            break

        first_href = products.first.get_attribute("href")

        nav_next.click()

        expect(products.first).not_to_have_attribute("href", first_href)

    return all_products