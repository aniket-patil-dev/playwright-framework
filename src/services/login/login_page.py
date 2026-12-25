from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto("/auth/login")

        return self

    def fill_email(self, email: str):
        email_field = self.page.locator("input[id='email']")
        email_field.fill(email)

        return self


    def fill_password(self, password:str):
        password_field = self.page.locator("input[id='password']")
        password_field.fill(password)

        return self


    def submit(self):
        submit_btn = self.page.get_by_test_id("login-submit")
        submit_btn.click()

        return self


    def login(self, email: str, password: str):
        return self.fill_email(email).fill_password(password).submit()