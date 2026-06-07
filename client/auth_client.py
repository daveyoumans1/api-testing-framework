from requests import Response
from .base_client import BaseClient


class AuthClient(BaseClient):
    def register(self, email: str, password: str) -> Response:
        return self.post("/register", json={"email": email, "password": password})

    def login(self, email: str, password: str) -> Response:
        return self.post("/login", json={"email": email, "password": password})
