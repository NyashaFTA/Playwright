from playwright.sync_api import Page
from pages.base_page import BasePage
from config.settings import BASE_URL


class LandingMainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.url = BASE_URL

        self.auth_icon_button = page.locator("div.auth-button")
        self.login_via_email_button = page.get_by_text("Войти через почту")
        self.email_input = page.locator("input[inputmode='email']")
        self.auth_code_input = page.locator("input[name='single-factor-code-text-field']")
        self.submit_button = page.get_by_role("button", name="Отправить")

    def navigate(self):
        self.open(self.url)

    def open_auth_modal(self):
        self.auth_icon_button.wait_for(state="visible")
        self.page.wait_for_timeout(500)
        self.auth_icon_button.click()

    def enter_email(self, email: str):
        self.email_input.wait_for(state="visible")
        self.email_input.click()
        self.email_input.fill(email)

    def enter_verification_code(self, code: str):
        self.auth_code_input.click()
        self.auth_code_input.press_sequentially(code, delay=100)

    def login_with_email_code(self, email: str, code: str):
        self.login_via_email_button.click()
        self.enter_email(email)
        self.submit_button.click()
        self.enter_verification_code(code)
