"""UI tests that mock the API calls the browser makes.

Uses Playwright's built-in page.route() to intercept network requests from
the browser and return canned responses. Useful for testing UI reactions to
API states that are hard to trigger against the real backend (empty results,
server errors, slow responses).

The URL patterns here are illustrative — automationexercise.com may not
actually make these fetches. Adapt the patterns to whatever your target site
requests.
"""

import json

import pytest

from src.pages.products_page import ProductsPage


@pytest.mark.ui
@pytest.mark.regression
def test_products_page_handles_api_error(products_page: ProductsPage):
    """When any XHR to /api/* returns 500, the UI should still render (not crash)."""
    products_page.page.route(
        "**/api/**",
        lambda route: route.fulfill(
            status=500,
            content_type="application/json",
            body=json.dumps({"error": "server exploded"}),
        ),
    )

    products_page.open()
    # The page itself is server-rendered HTML, so it still loads.
    # Any JS that reads from /api/* would receive a 500 — this asserts the base
    # page still shows up even if downstream XHR fails.
    products_page.expect_loaded()


@pytest.mark.ui
@pytest.mark.regression
def test_analytics_beacons_are_blocked(products_page: ProductsPage):
    """Speed up tests by blocking third-party analytics/ad requests entirely."""
    blocked_hosts = ["google-analytics.com", "googletagmanager.com", "doubleclick.net"]

    def block_or_continue(route):
        if any(h in route.request.url for h in blocked_hosts):
            route.abort()
        else:
            route.continue_()

    products_page.page.route("**/*", block_or_continue)

    products_page.open()
    products_page.expect_loaded()


@pytest.mark.ui
@pytest.mark.regression
def test_can_inject_fake_api_response(products_page: ProductsPage):
    """Intercept a specific endpoint and return canned data — the UI reacts to it."""
    fake_response = {
        "products": [
            {"id": 999, "title": "Injected Fake Product", "price": 42}
        ]
    }

    products_page.page.route(
        "**/api/productsList",
        lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(fake_response),
        ),
    )

    products_page.open()
    products_page.expect_loaded()
    # If the page had JS that consumed /api/productsList, we'd see the injected
    # data here. On this site the products come from server-side HTML, so this
    # test mainly demonstrates the mocking pattern.
