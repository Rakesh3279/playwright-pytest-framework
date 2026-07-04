from playwright.sync_api import Page, expect

from .base_page import BasePage


class LoginPage(BasePage):
    URL_PATH = "/login"

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

        # Login side
        self.login_heading = page.get_by_role("heading", name="Login to your account")
        self.login_email = page.get_by_placeholder("Email Address").nth(0)
        self.login_password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.login_error = page.locator("text=Your email or password is incorrect!")

        # Signup side
        self.signup_heading = page.get_by_role("heading", name="New User Signup!")
        self.signup_name = page.get_by_placeholder("Name")
        self.signup_email = page.get_by_placeholder("Email Address").nth(1)
        self.signup_button = page.get_by_role("button", name="Signup")
        self.signup_email_exists_error = page.locator(
            "text=Email Address already exist!"
        )

    def expect_loaded(self) -> None:
        expect(self.login_heading).to_be_visible()
        expect(self.signup_heading).to_be_visible()

    def login(self, email: str, password: str) -> None:
        self.login_email.fill(email)
        self.login_password.fill(password)
        self.login_button.click()

    def start_signup(self, name: str, email: str) -> None:
        self.signup_name.fill(name)
        self.signup_email.fill(email)
        self.signup_button.click()

    def expect_invalid_credentials_error(self) -> None:
        expect(self.login_error).to_be_visible()

    def expect_email_exists_error(self) -> None:
        expect(self.signup_email_exists_error).to_be_visible()
