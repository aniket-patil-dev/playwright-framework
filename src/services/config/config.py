from playwright.sync_api import Playwright


def config(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    ctx = browser.new_context()

    page = ctx.new_page()

    return page