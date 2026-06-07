import pytest
from models.user_model import User, UserList
from utils.assertions import assert_status, assert_json_keys, assert_response_time


class TestListUsers:
    def test_returns_200(self, users_client):
        resp = users_client.list(page=1)
        assert_status(resp, 200)

    def test_response_schema(self, users_client):
        resp = users_client.list(page=1)
        assert_json_keys(resp, "page", "per_page", "total", "total_pages", "data")

    def test_page_parameter_respected(self, users_client):
        resp = users_client.list(page=2)
        body = resp.json()
        assert body["page"] == 2

    def test_data_contains_user_fields(self, users_client):
        resp = users_client.list(page=1)
        users = resp.json()["data"]
        assert len(users) > 0
        for user in users:
            assert all(k in user for k in ("id", "email", "first_name", "last_name", "avatar"))

    def test_response_time_under_2s(self, users_client):
        resp = users_client.list(page=1)
        assert_response_time(resp, max_ms=2000)

    def test_model_deserialization(self, users_client):
        resp = users_client.list(page=1)
        user_list = UserList.from_dict(resp.json())
        assert user_list.page == 1
        assert all(isinstance(u, User) for u in user_list.users)


class TestGetUser:
    def test_existing_user_returns_200(self, users_client):
        resp = users_client.get_by_id(2)
        assert_status(resp, 200)
        assert_json_keys(resp, "data")

    def test_nonexistent_user_returns_404(self, users_client):
        resp = users_client.get_by_id(9999)
        assert_status(resp, 404)

    def test_correct_user_returned(self, users_client):
        resp = users_client.get_by_id(2)
        assert resp.json()["data"]["id"] == 2


class TestCreateUser:
    def test_create_returns_201(self, users_client):
        resp = users_client.create(name="Jane Doe", job="QA Lead")
        assert_status(resp, 201)

    def test_create_response_includes_id_and_timestamp(self, users_client):
        resp = users_client.create(name="Jane Doe", job="QA Lead")
        assert_json_keys(resp, "id", "createdAt", "name", "job")

    def test_create_echoes_name_and_job(self, users_client):
        resp = users_client.create(name="Test Name", job="Test Job")
        body = resp.json()
        assert body["name"] == "Test Name"
        assert body["job"] == "Test Job"


class TestUpdateUser:
    def test_put_returns_200(self, users_client):
        resp = users_client.update(2, name="Updated Name", job="Updated Job")
        assert_status(resp, 200)

    def test_put_echoes_fields(self, users_client):
        resp = users_client.update(2, name="New Name", job="New Job")
        body = resp.json()
        assert body["name"] == "New Name"
        assert body["job"] == "New Job"
        assert "updatedAt" in body

    def test_patch_returns_200(self, users_client):
        resp = users_client.patch(2, job="Patched Job")
        assert_status(resp, 200)


class TestDeleteUser:
    def test_delete_returns_204(self, users_client):
        resp = users_client.delete(2)
        assert_status(resp, 204)
        assert resp.text == ""
