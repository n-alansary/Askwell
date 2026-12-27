"""Command line entry point."""

import sys

from askwell.agent import ask


def main() -> None:
    try:
        print(ask(input("You: ")))
    except ConnectionError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
