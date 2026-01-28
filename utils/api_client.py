import requests
from utils.config import BASE_URL


class APIClient:
    def get(self, endpoint):
        response = requests.get(f"{BASE_URL}{endpoint}")
        return response
    def post(self, endpoint, data):
        response = requests.post(f"{BASE_URL}{endpoint}", json=data)
        return response