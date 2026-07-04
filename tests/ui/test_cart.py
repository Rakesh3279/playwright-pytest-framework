import pytest

from src.pages.cart_page import CartPage
from src.pages.products_page import ProductsPage


@pytest.mark.ui
@pytest.mark.regression
def test_add_product_to_cart(products_page: ProductsPage, cart_page: CartPage):
    products_page.open()
    products_page.expect_loaded()
    products_page.add_first_product_to_cart()

    cart_page.open()
    cart_page.expect_loaded()
    assert cart_page.item_count() == 1


@pytest.mark.ui
@pytest.mark.smoke
def test_cart_starts_empty(cart_page: CartPage):
    cart_page.open()
    cart_page.expect_loaded()
    assert cart_page.is_empty()
