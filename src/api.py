import requests


BASE_URL = "https://zenquotes.io/api/"


def get_quote_of_the_day():
    response = requests.get(f"{BASE_URL}/today", timeout=10)
    response.raise_for_status()
    return response.json()[0]


def get_random_quote():
    response = requests.get(f"{BASE_URL}/random", timeout=10)
    response.raise_for_status()
    return response.json()[0]
