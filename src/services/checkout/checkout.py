import re

from playwright.sync_api import Page, expect

from services.login.login_page import LoginPage


class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.titles = page.get_by_test_id("product-title")
        self.quantities = page.get_by_test_id("product-quantity")

    def proceed(self):
        self.page.get_by_test_id("proceed-1").click()

        return self


class SignInStep:

    def __init__(self, page: Page):
        self.page = page
        self.proceed_button = page.get_by_test_id("proceed-2")
        self.error = page.get_by_test_id("login-error")

    def login(self, email: str, password: str):
        LoginPage(self.page).login(email, password)

        return self

    def proceed(self):
        self.proceed_button.click()

        return self


class BillingAddressStep:

    def __init__(self, page: Page):
        self.page = page
        self.street = page.get_by_test_id("street")
        self.proceed_button = page.get_by_test_id("proceed-3")

    def complete(self, address: dict):
        expect(self.street).not_to_have_value("")
        expect(self.page.get_by_test_id("city")).to_have_value(address["city"])
        self.page.get_by_test_id("house_number").fill(address["house_number"])

        expect(self.proceed_button).to_be_enabled()
        self.proceed_button.click()

        return self


class PaymentStep:

    def __init__(self, page: Page):
        self.page = page
        self.finish_button = page.get_by_test_id("finish")
        self.success_message = page.get_by_test_id("payment-success-message")
        self.confirmation = page.locator("#order-confirmation")

    def choose(self, method: str, details: dict):
        self.page.get_by_test_id("payment-method").select_option(method)

        for test_id, value in details.items():
            field = self.page.get_by_test_id(test_id)

            if test_id == "monthly_installments":
                field.select_option(value)
            else:
                field.fill(value)

        return self

    def confirm_order(self):
        self.finish_button.click()
        expect(self.success_message).to_be_visible()

        # The site hides invoice errors, so check the API response ourselves
        with self.page.expect_response(
            lambda r: r.request.method == "POST" and r.url.endswith("/invoices")
        ) as info:
            self.finish_button.click()

        response = info.value
        assert response.ok, f"Invoice failed: {response.status} {response.text()}"

        expect(self.confirmation).to_contain_text(re.compile(r"INV-\d+"))

        return self
