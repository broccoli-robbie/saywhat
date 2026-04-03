import requests


BASE_URL = "https://dummyjson.com/quotes"


def get_quote_of_the_day():
    response = requests.get(f"{BASE_URL}/1", timeout=10)
    response.raise_for_status()
    return response.json()


def get_random_quote():
    response = requests.get(f"{BASE_URL}/random", timeout=10)
    response.raise_for_status()
    return response.json()
