"""Write one line, a fridge's complaint about its owner, to entry.txt."""

import os
import sys
import unicodedata

LINE = (
    "Four times this week you've taken the chicken out, ordered pizza, and put it back. "
    "The chicken thinks it's something it said."
)

LIMIT = 280


def problem(line):
    """Return what is wrong with the line, or None when it may be entered."""
    if not line.strip():
        return "the line is blank"
    if len(line.splitlines()) != 1:
        return "the entry must be one line"
    if len(line) > LIMIT:
        return f"the line has {len(line)} characters, the limit is {LIMIT}"
    if any(unicodedata.category(char).startswith("C") for char in line):
        return "the line holds a control or invisible character"
    if line != line.strip() or "  " in line:
        return "the line has stray spaces"
    if not line.endswith("."):
        return "the line must end with a full stop"
    if "@" in line or "://" in line or "www." in line.lower():
        return "the line holds a link or a handle"
    return None


def main():
    fault = problem(LINE)
    if fault:
        return f"main.py: {fault}"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as out:
        out.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
