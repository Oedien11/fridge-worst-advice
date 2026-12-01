#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one line of terrible advice from a smart
doorbell to its owner. Stdlib only, deterministic, no network.
One sentence, lean: the laugh comes from the line itself."""

import os

LINE = (
    "The man at the door is selling knives. I let him in \u2014 "
    "he looked lonely, and your knives are blunt anyway."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
