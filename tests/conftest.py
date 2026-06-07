import pytest
from client import UsersClient, AuthClient


@pytest.fixture(scope="session")
def users_client() -> UsersClient:
    return UsersClient()


@pytest.fixture(scope="session")
def auth_client() -> AuthClient:
    return AuthClient()
