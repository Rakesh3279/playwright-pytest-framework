import pytest

from src.pages.home_page import HomePage


@pytest.mark.visual
def test_home_page_full_screenshot(home_page: HomePage, assert_snapshot):
    home_page.open()
    home_page.expect_loaded()
    home_page.page.wait_for_load_state("networkidle")

    assert_snapshot(
        home_page.page.screenshot(full_page=True, animations="disabled"),
        name="home-full.png",
    )


@pytest.mark.visual
def test_home_page_header_snapshot(home_page: HomePage, assert_snapshot):
    home_page.open()
    home_page.expect_loaded()

    header = home_page.page.locator("header#header")
    assert_snapshot(
        header.screenshot(animations="disabled"),
        name="home-header.png",
    )
