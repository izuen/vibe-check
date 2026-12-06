#!/usr/bin/env python3
"""Vibe Check: one funny, specific line naming the vibe my codebase gives off.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, one line.
"""
import os

# The gate counts characters, not bytes, so len() on the str is the check.

LINE = (
    "My codebase gives off the vibe of a house where every drawer is labelled "
    "misc: five frameworks, one function called do_stuff_final_FINAL, and "
    "comments apologizing to a future me who never arrives."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} chars, cap is 199"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
