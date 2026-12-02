#!/usr/bin/env python3
"""Drama Queen Houseplant — one-line entry for make.fun.

Writes a single dramatic, funny line in the voice of a neglected
houseplant to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same line every run.
"""
import os

LINE = (
    "Watered once in March, yet you tell dinner parties you're a "
    "'plant person' \u2014 I'm dying in the corner so your aesthetic can live."
)

# House gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space, on a single line. Fail loudly here
# rather than shipping an entry the sealed scorer would refuse.
assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate allows 1-140"
assert LINE.strip() and "\n" not in LINE, "entry must be one non-blank line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
