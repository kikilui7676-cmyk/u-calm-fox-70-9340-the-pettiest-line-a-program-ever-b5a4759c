#!/usr/bin/env python3
"""Emit the pettiest line a program ever delivered.

The entry is a single line: a crashed app begging for a five-star
rating so it can keep improving the very experience it just ruined.
"""

import os

LINE = (
    "The app crashed, then asked me to rate it 5 stars "
    "so it could 'keep improving your experience'."
)


def _checked(line):
    if not line or len(line) > 140:
        raise SystemExit("entry line must be 1-140 characters")
    if line != line.strip():
        raise SystemExit("entry line must not have leading/trailing space")
    return line + "\n"


def _emit_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = _checked(LINE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


if __name__ == "__main__":
    _emit_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
