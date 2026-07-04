import json

import pytest

from src.api.products_api import ProductsAPI


@pytest.mark.api
@pytest.mark.smoke
def test_get_all_products_returns_success(products_api: ProductsAPI):
    response = products_api.get_all_products()
    assert response.ok, f"Expected 200, got {response.status}: {response.text()}"

    body = json.loads(response.text())
    assert isinstance(body.get("products"), list)
    assert len(body["products"]) > 0
    assert body.get("total", 0) > 0


@pytest.mark.api
@pytest.mark.regression
def test_get_single_product(products_api: ProductsAPI):
    response = products_api.get_product(product_id=1)
    assert response.ok

    body = json.loads(response.text())
    assert body["id"] == 1
    assert "title" in body
    assert "price" in body


@pytest.mark.api
@pytest.mark.regression
def test_get_categories_returns_list(products_api: ProductsAPI):
    response = products_api.get_categories()
    assert response.ok

    body = json.loads(response.text())
    assert isinstance(body, list)
    assert len(body) > 0


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.parametrize("term", ["phone", "laptop", "watch", "shirt"])
def test_search_product_returns_matches(products_api: ProductsAPI, term: str):
    response = products_api.search_product(term)
    assert response.ok

    body = json.loads(response.text())
    assert "products" in body
    assert isinstance(body["products"], list)
