from uuid import uuid4

import pytest
from playwright.sync_api import Playwright, expect
expect.set_options(timeout=15_000)


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def registered_user(playwright: Playwright) -> dict:
    unique = uuid4().hex[:12]
    user = {
        "first_name": "Test",
        "last_name": "User",
        "email": f"pw_{unique}@example.com",
        "password": f"Pw!9a{unique}",
        "phone": "1234567890",
        "dob": "1990-01-01",
        "address": {
            "street": "Test Street",
            "house_number": "1",
            "city": "New York",
            "state": "New York",
            "country": "US",
            "postal_code": "10001",
        },
    }

    api = playwright.request.new_context(
        base_url="https://api.practicesoftwaretesting.com"
    )
    response = api.post("/users/register", data=user)
    assert response.status == 201, response.text()
    api.dispose()

    return user
