import requests
import time
from utils.config import MAX_RESPONSE_TIME

def get_request(url):
    start = time.time()
    response = requests.get(url)
    end = time.time()

    response_time = end - start

    assert response_time < MAX_RESPONSE_TIME, f"Response too slow: {response_time}"

    return response