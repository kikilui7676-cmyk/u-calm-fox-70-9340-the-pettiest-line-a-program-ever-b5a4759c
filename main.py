#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to entry.txt."""

import os
import sys


PETTY_LINE = (
    "The app crashed, then asked me to rate it 5 stars "
    "so it could 'keep improving your experience'."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as f:
        f.write(PETTY_LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
