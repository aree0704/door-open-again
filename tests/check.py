"""Run main.py twice into fresh folders and check what it wrote."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT))
from main import LINE, problem  # noqa: E402

# Lines that main.py must refuse to write.
BAD_LINES = {
    "blank": "   ",
    "two lines": "One.\nTwo.",
    "too long": "a" * 280 + ".",
    "control character": "The chicken\x07 knows.",
    "stray space": "The chicken knows. ",
    "no full stop": "The chicken knows",
    "link": "See https://example.com.",
    "handle": "Ask @chicken.",
}


def run(name):
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env=env, check=True, timeout=10,
    )
    return (folder / "entry.txt").read_bytes()


def main():
    first, second = run("first"), run("second")
    text = first.decode("utf-8")
    checks = {
        "both runs wrote the same bytes": first == second,
        "1 to 280 characters": 1 <= len(text) <= 280,
        "not blank": bool(text.strip()),
        "one line": len(text.splitlines()) == 1,
        "no line break at the end": text == text.rstrip(),
        "the file holds the line in main.py": text == LINE,
        "main.py accepts its own line": problem(LINE) is None,
    }
    for name, line in BAD_LINES.items():
        checks[f"main.py refuses: {name}"] = problem(line) is not None
    for name, passed in checks.items():
        print("ok  " if passed else "FAIL", name)
    print(f"{len(text)} characters: {text}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
