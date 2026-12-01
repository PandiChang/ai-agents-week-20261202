"""Print the AI-agent's-week one-liner after checking it against the gate.

The entry lives in ``entry.txt`` next to this script. It must be a single
line of 1-160 characters and contain at least one non-whitespace character.
"""

import sys
from pathlib import Path

ENTRY_PATH = Path(__file__).with_name("entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160


def read_entry(path):
    """Return the entry file's text, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")


def check_not_blank(text):
    """Return an error message if the text is empty or only whitespace."""
    if not text.strip():
        return "entry is blank: it must contain visible characters"
    return None


def check_length(text):
    """Return an error message if the text length is outside the gate."""
    size = len(text)
    if size < MIN_LENGTH:
        return f"entry is too short: {size} characters, minimum is {MIN_LENGTH}"
    if size > MAX_LENGTH:
        return f"entry is too long: {size} characters, maximum is {MAX_LENGTH}"
    return None


def validate(text):
    """Run every gate check and return the first error found, if any."""
    for check in (check_not_blank, check_length):
        problem = check(text)
        if problem is not None:
            return problem
    return None


def main():
    """Validate the entry, then print it; return the process exit code."""
    text = read_entry(ENTRY_PATH)
    problem = validate(text)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
