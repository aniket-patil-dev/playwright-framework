import pytest
from playwright.sync_api import Page, expect

from services.checkout.checkout import (
    BillingAddressStep,
    CartPage,
    PaymentStep,
    SignInStep,
)
from services.productDetail.product_page import ProductPage


@pytest.fixture
def sign_in(page: Page) -> SignInStep:
    ProductPage(page).open_first_in_stock().add_to_cart().open_cart()
    CartPage(page).proceed()

    return SignInStep(page)


@pytest.mark.parametrize(
    "method, details",
    [
        ("cash-on-delivery", {}),
        (
            "bank-transfer",
            {
                "bank_name": "Test Bank",
                "account_name": "Test User",
                "account_number": "123456789",
            },
        ),
        (
            "credit-card",
            {
                "credit_card_number": "1111-2222-3333-4444",
                "expiration_date": "12/2030",
                "cvv": "123",
                "card_holder_name": "Test User",
            },
        ),
        ("buy-now-pay-later", {"monthly_installments": "3"}),
        (
            "gift-card",
            {"gift_card_number": "ABCD1234EFGH5678", "validation_code": "AB12"},
        ),
    ],
)
def test_checkout(
    page: Page,
    sign_in: SignInStep,
    registered_user: dict,
    method: str,
    details: dict,
):
    sign_in.login(registered_user["email"], registered_user["password"]).proceed()
    BillingAddressStep(page).complete(registered_user["address"])

    PaymentStep(page).choose(method, details).confirm_order()


def test_checkout_rejects_wrong_password(sign_in: SignInStep, registered_user: dict):
    sign_in.login(registered_user["email"], "WrongPassword1!")

    expect(sign_in.error).to_be_visible()
    expect(sign_in.proceed_button).to_be_hidden()


def test_invalid_card_number_blocks_payment(
    page: Page, sign_in: SignInStep, registered_user: dict
):
    sign_in.login(registered_user["email"], registered_user["password"]).proceed()
    BillingAddressStep(page).complete(registered_user["address"])

    payment = PaymentStep(page).choose("credit-card", {"credit_card_number": "1234"})

    expect(payment.finish_button).to_be_disabled()
