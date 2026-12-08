#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt.

The line is the CAPTCHA turning its own test around: the grid it shows
the human is suddenly a grid the human is inside. One concrete detail
(the square), one twist (you are the thing to find), punch word last.

Stdlib only. Deterministic: the same line on every run.
"""

import os

LINE = "Select every square with a human. Start with this one."


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
