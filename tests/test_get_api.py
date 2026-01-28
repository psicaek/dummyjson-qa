from utils.api_client import APIClient


def test_get_users_returns_200():
    client = APIClient()
    response = client.get("/test")

    assert response.status_code == 200


def test_get_users_response_structure():
    client = APIClient()
    response = client.get("/test")
    json = response.json()

    assert isinstance(json,dict)
    assert "status" ,"ok" in json
    assert "method" , "GET" in json

