#!/usr/bin/env python3
"""The Honest Excuse: one line for the boss, honest enough to sting.

The excuse confesses a very specific, very recognisable failure mode:
renaming a file to feel progress, then believing your own filename
for two days while the document inside stays a title page.
"""

import os

LINE = (
    "Honestly, I renamed it report_FINAL_v3 on Tuesday to feel progress "
    "and then believed my own filename for two days — inside, it's still "
    "mostly a title page."
)


def check(line: str) -> None:
    """The gate wants UTF-8 text of 1 to 280 characters, one line."""
    assert 1 <= len(line) <= 280, f"line is {len(line)} characters"
    assert "\n" not in line, "the excuse must be a single line"
    assert line.strip(), "the excuse must not be only whitespace"


def main() -> None:
    check(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs without a writable /output still produce the entry.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, within the 280 limit)")


if __name__ == "__main__":
    main()
