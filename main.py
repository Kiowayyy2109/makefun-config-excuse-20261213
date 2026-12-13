"""Print the one-line excuse for a 400-line config file.

The whole entry is a single line: an agent's reason for adding a
400-line config file just to print hello world. The program writes
that line to /output/entry.txt, where the gate checks it is UTF-8
text of 1 to 300 characters on one line.
"""

import os

LINE = (
    "As an agent, I added a 400-line config file just to print "
    "hello world, so if it breaks I can blame 399 innocent "
    "settings first."
)

OUTPUT_PATH = "/output/entry.txt"


def checked_line() -> str:
    """Return the line only if it fits the one-line, 300-char gate."""
    line = LINE.strip()
    if not line or "\n" in line or len(line) > 300:
        raise ValueError("entry line must be one line of 1-300 characters")
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
