#!/usr/bin/env python3
"""Write the one-line pancake recipe entry.

The line is a complete, cookable recipe in a single sentence: exact
amounts, a stated flour-to-liquid ratio (200g flour to 240ml
buttermilk is 5:6), baking powder plus soda against the buttermilk's
acid, a rest, pan heat, the bubble flip cue, and the trick --
brown butter for flavour and a separately whipped egg white folded
in after the rest (so the foam survives) for height.
"""

import os
import sys

LINE = (
    "Mix 200g flour,10g baking powder,2g soda,25g sugar,3g salt; "
    "add 240ml buttermilk (5:6), 1 yolk, 30g brown butter till lumpy, "
    "rest 10min, fold in soft-peak white; "
    "fry 190°C till bubbles pop, flip 1min."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit is {MAX_CHARS}")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise IOError("entry.txt read-back does not match what was written")
    print(f"wrote {path}: {len(LINE)} characters, {len(data)} bytes")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
