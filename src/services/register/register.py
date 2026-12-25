from playwright.sync_api import Page


class Register:
    def __init__(self, page: Page):
        self.page = page

    def f_name(self, name: str):
        self.page.locator("input[id='first_name']").fill(name)
        self.page.wait_for_timeout(1000)

        return self


    def l_name(self, name: str):
        self.page.locator("input[id='last_name']").fill(name)
        self.page.wait_for_timeout(1000)

        return self


    def fill_dob(self, date: str):
        self.page.locator("input[id='dob']").fill(date)
        self.page.wait_for_timeout(1000)

        return self


    def select_country(self, country: str):
        country_dd = self.page.locator("select[id='country']")
        country_dd.click()

        country_dd.select_option(country)

        return self


    def fill_postal_code(self, code: str):
        postal_code = self.page.locator("input[id='postal_code']")
        postal_code.fill(code)

        return self


    def fill_house_number(self, house_number: str):
        house_num = self.page.locator("input[id='house_number']")
        house_num.fill(house_number)

        return self


    def fill_street(self, street: str):
        street_field = self.page.locator("input[id='street']")
        street_field.fill(street)

        return self


    def fill_city(self, city_name: str):
        city_field = self.page.locator("input[id='city']")
        city_field.fill(city_name)

        return self


    def fill_state(self, state: str):
        state_field = self.page.locator("input[id='state']")
        state_field.fill(state)

        return self


    def fill_phone_number(self, phone_number: str):
        phone_number_field = self.page.locator("input[id='phone']")
        phone_number_field.fill(phone_number)

        return self


    def fill_email(self, email: str):
        email_field = self.page.locator("input[id='email']")
        email_field.fill(email)

        return self


    def fill_password(self, password: str):
        password_field = self.page.locator("input[id='password']")
        password_field.fill(password)

        return self


    def submit_form(self, data: dict):
        submit_btn = self.page.locator("button[class='btnSubmit mb-3']")

        f_name = data["first_name"]
        l_name = data["last_name"]
        dob = data["dob"]
        country = data["country"]
        postal_code = data["postal_code"]
        house_number = data["house_number"]
        street = data["street"]
        city = data["city"]
        state = data["state"]
        phone = data["phone"]
        email = data["email"]
        password = data["password"]

        (self.f_name(f_name)
            .l_name(l_name)
            .fill_dob(dob)
            .select_country(country)
            .fill_postal_code(postal_code)
            .fill_house_number(house_number)
            .fill_street(street)
            .fill_city(city)
            .fill_state(state)
            .fill_phone_number(phone)
            .fill_email(email)
            .fill_password(password))

        submit_btn.click()

        return self