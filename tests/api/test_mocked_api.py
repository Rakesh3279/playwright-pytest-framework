"""Pure API tests using a mock HTTP server (pytest-httpserver).

These tests never touch a real remote API. They spin up a tiny local server,
tell it exactly what to return, and verify our client (ProductsAPI/UsersAPI)
handles each case correctly.

When to reach for these:
  - Simulating errors (500, 429, timeout) that are hard to trigger for real
  - Verifying request payloads without depending on a remote server
  - Fast, deterministic CI runs that never flake on network issues
"""

import json

import pytest

from src.api.products_api import ProductsAPI
from src.api.users_api import UsersAPI


@pytest.mark.api
@pytest.mark.regression
def test_products_api_handles_success_response(
    mock_products_api: ProductsAPI, httpserver
):
    # Arrange: tell the mock server what to return for GET /products
    httpserver.expect_request("/products").respond_with_json(
        {
            "products": [
                {"id": 1, "title": "Fake Phone", "price": 100},
                {"id": 2, "title": "Fake Laptop", "price": 200},
            ],
            "total": 2,
        }
    )

    # Act
    response = mock_products_api.get_all_products()

    # Assert
    assert response.ok
    body = json.loads(response.text())
    assert body["total"] == 2
    assert body["products"][0]["title"] == "Fake Phone"


@pytest.mark.api
@pytest.mark.regression
def test_products_api_handles_500_error(
    mock_products_api: ProductsAPI, httpserver
):
    httpserver.expect_request("/products").respond_with_data(
        "Internal Server Error", status=500
    )

    response = mock_products_api.get_all_products()

    assert not response.ok
    assert response.status == 500


@pytest.mark.api
@pytest.mark.regression
def test_products_api_handles_malformed_json(
    mock_products_api: ProductsAPI, httpserver
):
    """Server returns 200 but body is not valid JSON — client should not crash silently."""
    httpserver.expect_request("/products").respond_with_data(
        "not-a-json-response", status=200, content_type="application/json"
    )

    response = mock_products_api.get_all_products()

    assert response.ok  # HTTP is fine
    with pytest.raises(json.JSONDecodeError):
        json.loads(response.text())  # but parsing must fail loudly


@pytest.mark.api
@pytest.mark.regression
def test_search_sends_correct_query_param(
    mock_products_api: ProductsAPI, httpserver
):
    """Verify our client actually sends the search term as ?q= in the URL."""
    httpserver.expect_request(
        "/products/search", query_string="q=phone"
    ).respond_with_json({"products": [{"id": 1, "title": "iPhone"}]})

    response = mock_products_api.search_product("phone")

    assert response.ok
    body = json.loads(response.text())
    assert body["products"][0]["title"] == "iPhone"


@pytest.mark.api
@pytest.mark.regression
def test_login_returns_401_for_invalid_credentials(
    mock_users_api: UsersAPI, httpserver
):
    httpserver.expect_request(
        "/auth/login", method="POST"
    ).respond_with_json({"message": "Invalid credentials"}, status=401)

    response = mock_users_api.login(username="anyone", password="wrong")

    assert not response.ok
    assert response.status == 401
    assert "Invalid credentials" in response.text()


@pytest.mark.api
@pytest.mark.regression
def test_users_api_handles_empty_list(
    mock_users_api: UsersAPI, httpserver
):
    """Edge case: server returns valid JSON with zero users."""
    httpserver.expect_request("/users").respond_with_json(
        {"users": [], "total": 0}
    )

    response = mock_users_api.get_all_users()

    assert response.ok
    body = json.loads(response.text())
    assert body["users"] == []
    assert body["total"] == 0
