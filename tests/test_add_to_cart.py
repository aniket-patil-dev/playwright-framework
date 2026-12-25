import pytest
from playwright.sync_api import Page, expect

from services.checkout.checkout import CartPage
from services.productDetail.product_page import ProductPage


@pytest.mark.parametrize("quantity", [1, 3])
def test_add_to_cart(page: Page, quantity: int):
    product = ProductPage(page).open_first_in_stock()
    name = product.name.inner_text().strip()

    product.set_quantity(quantity).add_to_cart()
    expect(product.cart_count).to_have_text(str(quantity))

    product.open_cart()
    cart = CartPage(page)

    expect(cart.titles).to_have_count(1)
    expect(cart.titles).to_contain_text(name)
    expect(cart.quantities).to_have_value(str(quantity))


def test_out_of_stock_product_cannot_be_added(page: Page):
    page.goto("/")

    out_of_stock = page.locator("a.card").filter(
        has=page.get_by_test_id("out-of-stock")
    )
    out_of_stock.first.click()

    expect(ProductPage(page).add_button).to_be_disabled()
