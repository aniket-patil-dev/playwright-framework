from playwright.sync_api import Page

from utils.utils import get_all_products


def test_get_all_products(page: Page):
    products = get_all_products(page)

    print("\nIn Stock:", products["in_stock"])
    print("\nOut of Stock:", products["out_of_stock"])

    assert len(products["in_stock"]) + len(products["out_of_stock"]) > 0
