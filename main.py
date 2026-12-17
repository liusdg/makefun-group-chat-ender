#!/usr/bin/env python3
"""Entry: The One Reply That Ends Any Group Chat.

Writes one short message of 25 words or fewer to /output/entry.txt.
"""
import os

LINE = "Whoever is right, we are all out of coffee, the wifi is down, and Mom already read the whole thread. Let us all go outside."

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the group-chat-ending message as one clean string, 25 words max."""
    return LINE.strip()


def char_count():
    """Expose the length so the 280-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
