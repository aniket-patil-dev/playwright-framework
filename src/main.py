from playwright.sync_api import Playwright

from services.config.config import config
from services.navigation.navigation import Navigation


def test_main(playwright: Playwright):
    TEST_URL= "https://practicesoftwaretesting.com/"

    page = config(playwright)
    page.goto(TEST_URL)


    nav = Navigation(page)
    # nav.navigate_to_home()
    # nav.navigate_to_contact()
    # nav.navigate_to_hand_tools()
    # nav.navigate_to_power_tools()
    # nav.navigate_to_other()
    # nav.navigate_to_special_tools()
    # nav.navigate_to_rentals()
    # nav.navigate_to_sign_in()
    nav.navigate_to_register()
    page.wait_for_timeout(5000)