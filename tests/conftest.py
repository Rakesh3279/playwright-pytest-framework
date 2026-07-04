from typing import Generator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright

from config import Config, load_config
from src.api.products_api import ProductsAPI
from src.api.users_api import UsersAPI
from src.pages.cart_page import CartPage
from src.pages.home_page import HomePage
from src.pages.login_page import LoginPage
from src.pages.products_page import ProductsPage


@pytest.fixture(scope="session")
def config() -> Config:
    return load_config()


@pytest.fixture(scope="session")
def base_url(config: Config) -> str:
    return config.base_url


@pytest.fixture(scope="session")
def api_url(config: Config) -> str:
    return config.api_url


@pytest.fixture
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1440, "height": 900},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def api_client(
    playwright: Playwright, api_url: str
) -> Generator[APIRequestContext, None, None]:
    context = playwright.request.new_context(
        base_url=api_url,
        extra_http_headers={
            "Accept": "application/json",
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/126.0.0.0 Safari/537.36"
            ),
        },
    )
    yield context
    context.dispose()


@pytest.fixture
def home_page(page: Page, base_url: str) -> HomePage:
    return HomePage(page, base_url)


@pytest.fixture
def login_page(page: Page, base_url: str) -> LoginPage:
    return LoginPage(page, base_url)


@pytest.fixture
def products_page(page: Page, base_url: str) -> ProductsPage:
    return ProductsPage(page, base_url)


@pytest.fixture
def cart_page(page: Page, base_url: str) -> CartPage:
    return CartPage(page, base_url)


@pytest.fixture
def products_api(api_client: APIRequestContext) -> ProductsAPI:
    return ProductsAPI(api_client)


@pytest.fixture
def users_api(api_client: APIRequestContext) -> UsersAPI:
    return UsersAPI(api_client)


@pytest.fixture
def mock_api_client(
    playwright: Playwright, httpserver
) -> Generator[APIRequestContext, None, None]:
    """API client pointed at a local mock HTTP server (pytest-httpserver).

    Use in tests that need to control exact responses (500s, malformed JSON, etc.)
    without depending on a real remote API.
    """
    context = playwright.request.new_context(
        base_url=httpserver.url_for("/").rstrip("/"),
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture
def mock_products_api(mock_api_client: APIRequestContext) -> ProductsAPI:
    return ProductsAPI(mock_api_client)


@pytest.fixture
def mock_users_api(mock_api_client: APIRequestContext) -> UsersAPI:
    return UsersAPI(mock_api_client)
