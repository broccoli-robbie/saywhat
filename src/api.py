from requests import get
from requests import RequestException


BASE_URL = "https://zenquotes.io/api/"


def get_today():
    try:
        response = get(f"{BASE_URL}/today", timeout=10)
        response.raise_for_status()
        return response.json()[0]
    except (RequestException, ValueError) as err:
        raise type(err)(f"Failed to get today's quote: {err}") from err


def get_random_quote():
    response = get(f"{BASE_URL}/random", timeout=10)
    response.raise_for_status()
    return response.json()[0]
