import pytest
from axe_playwright_python.sync_playwright import Axe

from src.pages.home_page import HomePage
from src.pages.login_page import LoginPage


@pytest.mark.a11y
def test_home_page_has_no_serious_a11y_violations(home_page: HomePage):
    home_page.open()
    home_page.expect_loaded()

    results = Axe().run(home_page.page)
    serious = [
        v for v in results.response.get("violations", [])
        if v.get("impact") in ("serious", "critical")
    ]
    assert not serious, (
        f"Found {len(serious)} serious/critical a11y violations:\n"
        + "\n".join(f"- {v['id']}: {v['help']}" for v in serious)
    )


@pytest.mark.a11y
def test_login_page_has_no_serious_a11y_violations(login_page: LoginPage):
    login_page.open()
    login_page.expect_loaded()

    results = Axe().run(login_page.page)
    serious = [
        v for v in results.response.get("violations", [])
        if v.get("impact") in ("serious", "critical")
    ]
    assert not serious, (
        f"Found {len(serious)} serious/critical a11y violations:\n"
        + "\n".join(f"- {v['id']}: {v['help']}" for v in serious)
    )
