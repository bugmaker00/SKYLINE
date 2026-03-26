import time
import requests

def fetch_data(url):
    # TODO: add retries
    response = requests.get(url)
    return response.json()
