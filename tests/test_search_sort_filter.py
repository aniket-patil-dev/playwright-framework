import pytest
from playwright.sync_api import Page, expect

from services.productList.product_list import ProductListPage


@pytest.fixture
def listing(page: Page) -> ProductListPage:
    return ProductListPage(page).open()


def test_search_shows_matching_products(listing: ProductListPage):
    products = listing.search("pliers")

    assert products
    assert all("pliers" in p["name"].lower() for p in products)


def test_search_with_no_match(listing: ProductListPage):
    assert listing.search("zzzzzz") == []
    expect(listing.no_results).to_be_visible()


@pytest.mark.parametrize(
    "value, field, reverse",
    [
        ("name,asc", "name", False),
        ("name,desc", "name", True),
        ("price,asc", "price", False),
        ("price,desc", "price", True),
    ],
)
def test_sorting(listing: ProductListPage, value: str, field: str, reverse: bool):
    values = [p[field] for p in listing.sort_by(value)]
    if field == "name":
        values = [v.lower() for v in values]

    assert values
    assert values == sorted(values, reverse=reverse)


def test_filter_by_category(listing: ProductListPage):
    products = listing.filter_by_category("Hammer")

    assert products
    assert all(p["category"]["name"] == "Hammer" for p in products)


def test_filter_by_brand(listing: ProductListPage):
    brand_id, products = listing.filter_by_first_brand()

    assert products
    assert all(str(p["brand"]["id"]) == brand_id for p in products)


def test_filter_by_max_price(listing: ProductListPage):
    products = listing.lower_max_price()

    assert products
    assert all(p["price"] <= 80 for p in products)
