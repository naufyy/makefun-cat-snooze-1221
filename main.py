"""The cat has mastered the snooze button and feels no remorse."""

from pathlib import Path

ENTRY = "My cat learned to press snooze at 6:30; she now has a better morning routine than me and absolutely no remorse."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
