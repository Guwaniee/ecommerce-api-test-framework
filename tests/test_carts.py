import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.config import BASE_URL
from utils.helpers import get_request


def test_get_all_carts():
    response = get_request(f"{BASE_URL}/carts")
    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_single_cart():
    response = get_request(f"{BASE_URL}/carts/1")
    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    data = response.json()
    assert data["id"] == 1
    assert "userId" in data
    assert "products" in data