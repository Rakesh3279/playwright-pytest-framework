import pytest

from src.pages.home_page import HomePage
from src.pages.login_page import LoginPage
from src.utils.data_factory import make_user


@pytest.mark.ui
@pytest.mark.smoke
def test_login_page_loads(home_page: HomePage, login_page: LoginPage):
    home_page.open()
    home_page.expect_loaded()
    home_page.go_to_signup_login()
    login_page.expect_loaded()


@pytest.mark.ui
@pytest.mark.regression
def test_login_with_invalid_credentials_shows_error(login_page: LoginPage):
    login_page.open()
    login_page.login(email="does-not-exist@example.com", password="wrong-password")
    login_page.expect_invalid_credentials_error()


@pytest.mark.ui
@pytest.mark.regression
def test_signup_with_random_new_email_proceeds(login_page: LoginPage):
    user = make_user()
    login_page.open()
    login_page.start_signup(name=user.name, email=user.email)
    # Successful start of signup navigates to the account info form.
    login_page.expect_url_contains("/signup")
