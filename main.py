"""The Houseplant's Long Memory — make.fun entry.

Writes one single-line note from a neglected houseplant to the person
who forgot to water it, to /output/entry.txt.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 200 characters,
not only whitespace; the entry itself must be one single line, with no
setup and no explanation of the joke. The program validates the line
against the gate before writing and verifies the written file byte for
byte afterwards, so a bad edit fails loudly here instead of silently
producing an invalid entry.
"""

import os
import sys

LINE = "Please don't feel guilty — the brown edges on my leaves are purely decorative, I'm sure."

MAX_CHARS = 200
MIN_CHARS = 1


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate(text):
    """Check the entry against the competition gate. Returns a list of problems."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, outside the {MIN_CHARS}-{MAX_CHARS} range")
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        sys.exit(1)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("gate check failed: written file differs from the entry", file=sys.stderr)
        sys.exit(1)
    print(f"wrote {len(LINE)} chars / {len(LINE.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
