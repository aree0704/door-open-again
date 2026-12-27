"""Write one line, a fridge's complaint about its owner, to entry.txt."""

import os
import sys

LINE = (
    "You put a DO NOT EAT note on the cheesecake. "
    "You live alone, so I took it personally. "
    'Then at midnight you got a fork and told the note, "Nobody tells me what to do."'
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
