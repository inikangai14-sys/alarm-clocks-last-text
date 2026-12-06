#!/usr/bin/env python3
"""Alarm Clock's Last Text — make.fun bounty u-adzinsyariif-alarm-clock-s-last-text-2858a358.

Writes a single funny line, in the voice of an alarm clock sending its last
text before quitting, to /output/entry.txt, then self-checks the sealed gate:
UTF-8, 1-200 characters, not only whitespace, exactly one line.

Standard library only. Output directory: $MAKEFUN_OUTPUT_DIR when set,
otherwise /output (the grader's driver hands the directory via env var).
"""

import os
import sys

# The line. Two beats: a concrete grievance (thrown at the wall 312 times,
# still blamed for the owner's lateness) + a callback punch — the wall that
# caught the clock now inherits the job of waking the owner.
LINE = "This is my last ring. You threw me at the wall 312 times and still blamed ME for being late. I'm done. The wall can wake you now."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Self-check: read back exactly what was written and gate it.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert raw == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    print(f"OK: {len(text)} chars -> {out_path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
