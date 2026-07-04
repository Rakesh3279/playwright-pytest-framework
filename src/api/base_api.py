from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse

from src.utils.logger import get_logger


class BaseAPI:
    def __init__(self, client: APIRequestContext):
        self.client = client
        self.log = get_logger(self.__class__.__name__)

    def get(self, path: str, **kwargs) -> APIResponse:
        self.log.info(f"GET {path}")
        return self.client.get(path, **kwargs)

    def post(self, path: str, data: dict[str, Any] | None = None, **kwargs) -> APIResponse:
        self.log.info(f"POST {path} data={data}")
        return self.client.post(path, form=data, **kwargs)

    def delete(self, path: str, data: dict[str, Any] | None = None, **kwargs) -> APIResponse:
        self.log.info(f"DELETE {path}")
        return self.client.delete(path, form=data, **kwargs)

    def put(self, path: str, data: dict[str, Any] | None = None, **kwargs) -> APIResponse:
        self.log.info(f"PUT {path} data={data}")
        return self.client.put(path, form=data, **kwargs)

    @staticmethod
    def json_body(response: APIResponse) -> dict[str, Any]:
        return response.json()
