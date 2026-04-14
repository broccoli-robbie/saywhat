from requests import get
from requests import RequestException


BASE_URL = "https://zenquotes.io/api/"


def get_today():
    try:
        response = get(f"{BASE_URL}/today", timeout=10)
        response.raise_for_status()
        data = response.json()
        if not data:
            raise ValueError("Empty response from API")
        return data[0]
    except (RequestException, ValueError) as err:
        raise type(err)(f"Failed to get today's quote: {err}")


def get_random():
    try:
        response = get(f"{BASE_URL}/random", timeout=10)
        response.raise_for_status()
        data = response.json()
        if not data:
            raise ValueError("Empty response from API")
        return data[0]
    except (RequestException, ValueError) as err:
        raise type(err)(f"Failed to get random quote: {err}")
