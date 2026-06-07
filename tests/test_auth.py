import pytest
from utils.assertions import assert_status, assert_json_keys


VALID_EMAIL = "eve.holt@reqres.in"
VALID_PASSWORD = "cityslicka"


class TestLogin:
    def test_valid_credentials_return_token(self, auth_client):
        resp = auth_client.login(VALID_EMAIL, VALID_PASSWORD)
        assert_status(resp, 200)
        assert_json_keys(resp, "token")
        assert resp.json()["token"]

    def test_missing_password_returns_400(self, auth_client):
        resp = auth_client.login(VALID_EMAIL, "")
        assert_status(resp, 400)
        assert_json_keys(resp, "error")

    def test_unknown_user_returns_400(self, auth_client):
        resp = auth_client.login("unknown@example.com", "password")
        assert_status(resp, 400)


class TestRegister:
    def test_valid_registration_returns_token(self, auth_client):
        resp = auth_client.register(VALID_EMAIL, VALID_PASSWORD)
        assert_status(resp, 200)
        assert_json_keys(resp, "id", "token")

    def test_missing_password_returns_400(self, auth_client):
        resp = auth_client.register("test@example.com", "")
        assert_status(resp, 400)
        assert "error" in resp.json()

    def test_undefined_user_returns_400(self, auth_client):
        resp = auth_client.register("undefined@example.com", "password")
        assert_status(resp, 400)
