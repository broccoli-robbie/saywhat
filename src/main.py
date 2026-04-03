import argparse
import sys

from api import get_quote_of_the_day, get_random_quote


def main():
    parser = argparse.ArgumentParser(
        prog="saywhat",
        description="Get a random quote or the quote of the day in your CLI.",
    )
    parser.add_argument(
        "command",
        nargs="?",
        choices=["qotd"],
        default=None,
        help='Use "qotd" to get the quote of the day',
    )
    args = parser.parse_args()

    try:
        if args.command == "qotd":
            data = get_quote_of_the_day()
        else:
            data = get_random_quote()

        print(f"'{data['quote']}'\n - {data['author']}")
    except Exception as err:
        print(f"Error: Could not fetch quote - {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
