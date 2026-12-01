"""Standup Alibi Sprint entry program.

Writes one funny excuse for missing the morning standup to
MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministic.
The line is a single sentence of 1-180 characters.
"""

import os
import sys

LINE = "I made the 9 a.m. standup \u2014 my laptop did, anyway, taking the lift up beside Maya while my phone died at 1% in the lobby."
# Bold claim ("I made standup") undercut at once: only the laptop showed up,
# taking the lift beside Maya while the phone died at 1% downstairs.


def main():
    if not (1 <= len(LINE) <= 180):
        print(f"entry must be 1-180 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
