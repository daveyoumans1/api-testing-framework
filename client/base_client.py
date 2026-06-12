import os
import logging
from typing import Any
import requests
from requests import Response, Session

logger = logging.getLogger(__name__)


class BaseClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = (base_url or os.getenv("API_BASE_URL", "https://reqres.in/api")).rstrip("/")
        self.session = Session()
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        api_key = os.getenv("REQRES_API_KEY")
        if api_key:
            headers["x-api-key"] = api_key
        self.session.headers.update(headers)

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs) -> Response:
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> Response:
        return self._request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> Response:
        return self._request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs) -> Response:
        return self._request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> Response:
        return self._request("DELETE", path, **kwargs)

    def _request(self, method: str, path: str, **kwargs) -> Response:
        url = self._url(path)
        logger.debug("%s %s | body=%s", method, url, kwargs.get("json"))
        resp = self.session.request(method, url, **kwargs)
        logger.debug("→ %s %s", resp.status_code, resp.text[:500])
        return resp

    def set_auth_token(self, token: str) -> None:
        self.session.headers["Authorization"] = f"Bearer {token}"

    def clear_auth(self) -> None:
        self.session.headers.pop("Authorization", None)
