from pathlib import Path
from uuid import uuid4

import allure
import pytest
from playwright.sync_api import Playwright, expect
expect.set_options(timeout=15_000)

ATTACHMENT_TYPES = {
    ".png": allure.attachment_type.PNG,
    ".webm": allure.attachment_type.WEBM,
}


@pytest.fixture(autouse=True)
def attach_failure_artifacts(output_path: str):
    """Embed the screenshot and video of a failed test in the Allure report."""
    yield
    # Runs after the browser context closes, so the files are complete.
    # Passing tests leave no files here.
    for file in sorted(Path(output_path).glob("*")):
        if file.suffix in ATTACHMENT_TYPES:
            allure.attach.file(
                str(file), name=file.name, attachment_type=ATTACHMENT_TYPES[file.suffix]
            )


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

    # Invoices are rejected unless city and state match the site's own postcode
    # lookup, so take them from it instead of hardcoding them
    lookup = api.get(
        "/postcode-lookup",
        params={
            "country": user["address"]["country"],
            "postcode": user["address"]["postal_code"],
        },
    )
    assert lookup.ok, lookup.text()
    found = lookup.json()
    user["address"].update(city=found["city"], state=found["state"])

    response = api.post("/users/register", data=user)
    assert response.status == 201, response.text()  
    api.dispose()

    return user
