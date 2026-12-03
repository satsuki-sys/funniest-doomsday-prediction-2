#!/usr/bin/env python3
"""Funniest Doomsday Prediction — make.fun entry.

Composes one line naming the day the world ends plus a short funny
reason, and writes it to /output/entry.txt.
"""

import os
import sys

# Final pick: Halloween fits the ghosts, and the union gag (dental!)
# is the surprise — the day and the reason read as one idea.
PREDICTED_DAY = "October 31, 2027"
REASON = "the ghosts finally unionize, demand dental, and haunt the Earth into early retirement"


def compose(day: str, reason: str) -> str:
    """Join the predicted day and the funny reason into a single line."""
    return f"{day}: {reason}"


def main() -> int:
    line = compose(PREDICTED_DAY, REASON)

    # Gate self-check: UTF-8, 1-200 characters, one line, not only whitespace.
    encoded = line.encode("utf-8")
    if not (1 <= len(line) <= 200):
        print(f"gate fail: {len(line)} characters", file=sys.stderr)
        return 1
    if "\n" in line or not line.strip():
        print("gate fail: not a single non-blank line", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(f"wrote {len(line)} chars to {out_path} ({len(encoded)} bytes)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
