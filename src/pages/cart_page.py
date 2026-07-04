from playwright.sync_api import Page

from .base_page import BasePage


class CartPage(BasePage):
    URL_PATH = "/view_cart"

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.cart_rows = page.locator("#cart_info_table tbody tr")
        self.empty_cart_message = page.locator("#empty_cart")

    def expect_loaded(self) -> None:
        self.expect_url_contains("/view_cart")

    def item_count(self) -> int:
        return self.cart_rows.count()

    def is_empty(self) -> bool:
        return self.empty_cart_message.is_visible()

    def remove_item_at(self, index: int) -> None:
        self.cart_rows.nth(index).locator(".cart_quantity_delete").click()
