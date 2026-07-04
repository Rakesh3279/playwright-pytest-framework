from playwright.sync_api import Page, expect

from .base_page import BasePage


class ProductsPage(BasePage):
    URL_PATH = "/products"

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.all_products_heading = page.get_by_role("heading", name="All Products")
        self.search_input = page.locator("#search_product")
        self.search_button = page.locator("#submit_search")
        self.searched_products_heading = page.get_by_role(
            "heading", name="Searched Products"
        )
        self.product_cards = page.locator(".features_items .product-image-wrapper")

    def expect_loaded(self) -> None:
        expect(self.all_products_heading).to_be_visible()

    def search(self, term: str) -> None:
        self.search_input.fill(term)
        self.search_button.click()

    def expect_search_results_visible(self) -> None:
        expect(self.searched_products_heading).to_be_visible()

    def product_count(self) -> int:
        return self.product_cards.count()

    def add_first_product_to_cart(self) -> None:
        first_card = self.product_cards.first
        first_card.hover()
        first_card.locator("text=Add to cart").first.click()
        self.page.locator("text=Continue Shopping").click()
