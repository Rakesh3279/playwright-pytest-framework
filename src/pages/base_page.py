import re

from playwright.sync_api import Page, expect


class BasePage:
    URL_PATH: str = ""

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")

    @property
    def url(self) -> str:
        return f"{self.base_url}{self.URL_PATH}"

    def open(self) -> "BasePage":
        self.page.goto(self.url)
        return self

    def wait_for_loaded(self) -> None:
        self.page.wait_for_load_state("domcontentloaded")

    def expect_url_contains(self, fragment: str) -> None:
        expect(self.page).to_have_url(re.compile(re.escape(fragment)))

    def screenshot(self, path: str) -> None:
        self.page.screenshot(path=path, full_page=True)
