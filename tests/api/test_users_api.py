import json

import pytest

from src.api.users_api import UsersAPI


@pytest.mark.api
@pytest.mark.smoke
def test_get_all_users_returns_success(users_api: UsersAPI):
    response = users_api.get_all_users()
    assert response.ok, f"Expected 200, got {response.status}: {response.text()}"

    body = json.loads(response.text())
    assert isinstance(body.get("users"), list)
    assert len(body["users"]) > 0


@pytest.mark.api
@pytest.mark.regression
def test_get_single_user(users_api: UsersAPI):
    response = users_api.get_user(user_id=1)
    assert response.ok

    body = json.loads(response.text())
    assert body["id"] == 1
    assert "firstName" in body
    assert "email" in body


@pytest.mark.api
@pytest.mark.smoke
def test_login_with_valid_credentials(users_api: UsersAPI):
    # DummyJSON's fixed demo credentials
    response = users_api.login(username="emilys", password="emilyspass")
    assert response.ok

    body = json.loads(response.text())
    assert body["username"] == "emilys"
    assert "accessToken" in body


@pytest.mark.api
@pytest.mark.regression
def test_login_with_invalid_credentials_fails(users_api: UsersAPI):
    response = users_api.login(username="nope", password="wrong")
    assert not response.ok
    assert response.status == 400

    body = json.loads(response.text())
    assert "Invalid credentials" in body.get("message", "")
