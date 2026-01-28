from utils.api_client import APIClient


def test_get_posts_returns_200():
    client = APIClient()
    response = client.post("/test",data={})

    assert response.status_code == 200


def test_get_posts_returns_data():
    client = APIClient()
    response = client.post("/test",data={})
    body = response.json()

    
    assert body["status"] == "ok"
    assert body["method"] == "POST"
  

