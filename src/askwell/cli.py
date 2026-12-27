"""Command line entry point."""

from askwell.agent import ask


def main() -> None:
    print(ask(input("You: ")))


if __name__ == "__main__":
    main()
