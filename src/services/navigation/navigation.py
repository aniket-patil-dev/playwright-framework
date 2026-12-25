from playwright.sync_api import Page


class Navigation:

    def __init__(self, page: Page):
        self.page = page

    def navigate_to_home(self):
        home_tab = self.page.locator("li").get_by_text("Home")
        home_tab.click()

        return self

    def navigate_categories(self, number: int):
        category_btn = self.page.locator("li[class='nav-item dropdown']")
        category_btn.click()

        dropdown = self.page.locator("ul[class='dropdown-menu show']")
        if dropdown.is_visible() and dropdown.is_enabled():
            dropdown.locator("li").nth(number).click()

        return self

    def navigate_to_hand_tools(self):
        self.navigate_categories(0)

        return self


    def navigate_to_power_tools(self):
        self.navigate_categories(1)

        return self


    def navigate_to_other(self):
        self.navigate_categories(2)

        return self


    def navigate_to_special_tools(self):
        self.navigate_categories(3)

        return self



    def navigate_to_rentals(self):
        self.navigate_categories(5)

        return self


    def navigate_to_contact(self):
        contact_tab = self.page.locator("li").get_by_text("Contact")
        contact_tab.click()

        return self


    def navigate_to_sign_in(self):
        signin = self.page.locator("li").get_by_text("Sign in")
        signin.click()

        return self


    def navigate_to_register(self):
        self.navigate_to_sign_in()

        register_page_link = self.page.locator("a").get_by_text("Register your account")
        register_page_link.click()