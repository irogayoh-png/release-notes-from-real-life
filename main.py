#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes one changelog line (at most 160 characters) for an everyday
human habit to /output/entry.txt.
"""

import os
import sys

LINE = "v2.6.0: fixed a bug where 'I'm five minutes away' was sent from the shower."


def main(argv):
    # Enforce the gate ourselves: 1-160 characters, not only whitespace.
    if not (1 <= len(LINE) <= 160 and LINE.strip()):
        raise SystemExit("entry line fails the 1-160 character gate")
    out_dir = argv[1] if len(argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
