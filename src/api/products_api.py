from playwright.sync_api import APIResponse

from .base_api import BaseAPI


class ProductsAPI(BaseAPI):
    """Wrapper around dummyjson.com product endpoints."""

    def get_all_products(self) -> APIResponse:
        return self.get("/products")

    def get_product(self, product_id: int) -> APIResponse:
        return self.get(f"/products/{product_id}")

    def get_categories(self) -> APIResponse:
        return self.get("/products/categories")

    def search_product(self, search_term: str) -> APIResponse:
        return self.get(f"/products/search?q={search_term}")
