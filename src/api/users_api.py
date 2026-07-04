from playwright.sync_api import APIResponse

from .base_api import BaseAPI


class UsersAPI(BaseAPI):
    """Wrapper around dummyjson.com user + auth endpoints."""

    def get_all_users(self) -> APIResponse:
        return self.get("/users")

    def get_user(self, user_id: int) -> APIResponse:
        return self.get(f"/users/{user_id}")

    def login(self, username: str, password: str) -> APIResponse:
        return self.client.post(
            "/auth/login",
            data={"username": username, "password": password},
            headers={"Content-Type": "application/json"},
        )
