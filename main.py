#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes a single line — the one line this older self would send back —
to /output/entry.txt, exactly as the competition's gate requires:
UTF-8 text, one line, 1 to 200 characters.
"""

import os

LINE = (
    "Kid, don't let Dad cut your hair the night before picture day "
    "\u2014 I'm still explaining that photo twenty years later."
)


def main() -> None:
    # Guard the gate ourselves: one line, 1 to 200 characters, not blank.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
