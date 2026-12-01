"""Placard from 3026: one deadpan museum wall card, one sentence."""

import os

LINE = "This 2026 USB-C cable, one metre of braided wire that fed a phone its owner checked 96 times a day, failed without exception at the exact moment the battery reached 1 percent."


def main():
    # Gate self-check: the sealed scorer requires 1 to 280 characters.
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line is %d characters, outside the 1-280 gate" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
