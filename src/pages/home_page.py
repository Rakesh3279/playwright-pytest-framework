from playwright.sync_api import Page, expect

from .base_page import BasePage


class HomePage(BasePage):
    URL_PATH = "/"

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.logo = page.locator("img[alt='Website for automation practice']")
        self.signup_login_link = page.get_by_role("link", name=" Signup / Login")
        self.products_link = page.get_by_role("link", name=" Products")
        self.cart_link = page.get_by_role("link", name=" Cart")
        self.logout_link = page.get_by_role("link", name=" Logout")
        self.logged_in_as = page.locator("a:has-text('Logged in as')")

    def expect_loaded(self) -> None:
        expect(self.logo).to_be_visible()

    def go_to_signup_login(self) -> None:
        self.signup_login_link.click()

    def go_to_products(self) -> None:
        self.products_link.click()

    def go_to_cart(self) -> None:
        self.cart_link.click()

    def logout(self) -> None:
        self.logout_link.click()

    def is_user_logged_in(self, username: str) -> bool:
        return self.logged_in_as.filter(has_text=username).is_visible()
