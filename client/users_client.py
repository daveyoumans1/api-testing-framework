from requests import Response
from .base_client import BaseClient


class UsersClient(BaseClient):
    _PATH = "/users"

    def list(self, page: int = 1, per_page: int = 6) -> Response:
        return self.get(self._PATH, params={"page": page, "per_page": per_page})

    def get_by_id(self, user_id: int) -> Response:
        return self.get(f"{self._PATH}/{user_id}")

    def create(self, name: str, job: str) -> Response:
        return self.post(self._PATH, json={"name": name, "job": job})

    def update(self, user_id: int, name: str, job: str) -> Response:
        return self.put(f"{self._PATH}/{user_id}", json={"name": name, "job": job})

    def patch(self, user_id: int, **fields) -> Response:
        return super().patch(f"{self._PATH}/{user_id}", json=fields)

    def delete(self, user_id: int) -> Response:
        return super().delete(f"{self._PATH}/{user_id}")
