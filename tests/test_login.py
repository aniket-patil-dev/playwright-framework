import re

import pytest
from playwright.sync_api import Page, expect

from services.login.login_page import LoginPage

ADMIN = ("John Doe", "admin@practicesoftwaretesting.com", "welcome01")
CUSTOMERS = [
    ("Jane Doe", "customer@practicesoftwaretesting.com", "welcome01"),
    ("Jack Howe", "customer2@practicesoftwaretesting.com", "welcome01"),
    ("Bob Smith", "customer3@practicesoftwaretesting.com", "pass123"),
]


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).open()


def login_to_shared_account(page: Page, login_page: LoginPage, email: str, password: str):
    """Log in to a public demo account, skipping if someone else has locked it."""
    login_page.login(email, password)

    error = page.get_by_test_id("login-error")
    expect(error.or_(page.get_by_test_id("nav-menu"))).to_be_visible()

    if error.is_visible() and "Account locked" in error.inner_text():
        pytest.skip(f"Shared demo account is locked: {email}")


@pytest.mark.parametrize("name, email, password", CUSTOMERS)
def test_customer_login(
    page: Page, login_page: LoginPage, name: str, email: str, password: str
):
    login_to_shared_account(page, login_page, email, password)



    expect(page).to_have_url(re.compile(r"/account$"))
    logged_in_user = page.locator("button[id='menu']")
    expect(logged_in_user).to_contain_text(name)
    expect(page.get_by_test_id("nav-menu")).to_contain_text(name)


def test_admin_login(page: Page, login_page: LoginPage):
    name, email, password = ADMIN
    login_to_shared_account(page, login_page, email, password)

    expect(page).to_have_url(re.compile(r"/admin/dashboard$"))
    expect(page.get_by_test_id("nav-menu")).to_contain_text(name)


def test_logout(page: Page, login_page: LoginPage, registered_user: dict):
    login_page.login(registered_user["email"], registered_user["password"])

    page.get_by_test_id("nav-menu").click()
    page.get_by_test_id("nav-sign-out").click()

    expect(page.get_by_test_id("nav-sign-in")).to_be_visible()


def test_wrong_password(page: Page, login_page: LoginPage, registered_user: dict):
    login_page.login(registered_user["email"], "WrongPassword1!")

    expect(page.get_by_test_id("login-error")).to_be_visible()


def test_unknown_email(page: Page, login_page: LoginPage):
    login_page.login("nobody@example.com", "welcome01")

    expect(page.get_by_test_id("login-error")).to_be_visible()


@pytest.mark.parametrize(
    "email, password, error_id",
    [
        ("", "welcome01", "email-error"),
        ("not-an-email", "welcome01", "email-error"),
        ("customer@practicesoftwaretesting.com", "", "password-error"),
    ],
)
def test_field_validation(
    page: Page, login_page: LoginPage, email: str, password: str, error_id: str
):
    login_page.login(email, password)

    expect(page.get_by_test_id(error_id)).to_be_visible()
