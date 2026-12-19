#!/usr/bin/env python3
"""Print a one-line status update and write it to /output/entry.txt."""

from pathlib import Path

ENTRY = "Day 3 status: still 'almost done' — I've retried 4,096 times and the error message now just says 'bestie, please.'"


def validate(entry: str) -> None:
    """Fail loudly if the entry breaks the 1-160 character, one-line gate."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} characters; limit is 1-160")
    if not entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single non-empty line")
    if "Day 3" not in entry:
        raise ValueError("entry must be a day-three status update")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
