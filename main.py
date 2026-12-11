#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — one-liner entry for make.fun.

The entry program writes the commit message to the grader's output file.
Gate: 1 to 160 characters of UTF-8 text, single line, written 2026-12-11.
"""

import os

MAX_CHARS = 160

PARTS = (
    "refactor: renamed every variable for clarity at 3am — all tests pass except "
    "three that were obviously wrong anyway, please don't ask what the old names meant"
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    if "\n" in text:
        raise ValueError("entry text must stay on one line")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
