import json
from pathlib import Path

import pytest

from src.pages.products_page import ProductsPage

DATA_FILE = Path(__file__).parents[2] / "data" / "search_terms.json"
SEARCH_TERMS = json.loads(DATA_FILE.read_text())


@pytest.mark.ui
@pytest.mark.smoke
def test_products_page_loads(products_page: ProductsPage):
    products_page.open()
    products_page.expect_loaded()
    assert products_page.product_count() > 0


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    "entry",
    SEARCH_TERMS,
    ids=[e["term"] for e in SEARCH_TERMS],
)
def test_search_returns_results(products_page: ProductsPage, entry: dict):
    products_page.open()
    products_page.search(entry["term"])
    products_page.expect_search_results_visible()
    assert products_page.product_count() >= entry["min_expected_results"]
