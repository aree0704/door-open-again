"""Write one line, a fridge's complaint about its owner, to entry.txt."""

import os
import sys

LINE = "You smelled the milk, made a face, and put it back. What do you think I do in here?"


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as out:
        out.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
