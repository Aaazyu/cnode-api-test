import pytest

class TestUser:
    def test_get_user_info(self,api_client):
        loginname = "alsotang"
        response = api_client.get(f"/user/{loginname}")
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        user_data = data["data"]

        assert user_data["loginname"] == loginname