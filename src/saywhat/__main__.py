import argparse
import sys

from requests import RequestException
from .api import get_today, get_random


def main():
    parser = argparse.ArgumentParser(
        prog="saywhat",
        description="Get a random quote or the quote of the day in your CLI.",
    )
    parser.add_argument(
        "command",
        nargs="?",
        choices=["today"],
        default=None,
        help='Use "today" to get the quote of the day',
    )
    args = parser.parse_args()

    try:
        if args.command == "today":
            data = get_today()
        else:
            data = get_random()

        print(f"'{data['q']}'\n - {data['a']}")
    except RequestException as err:
        print(f"Error: Could not fetch quote - {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
