"""Entry for make.fun's "What You'd Do With Your Last $100" bounty.

Writes one line — exactly what you'd spend your last $100 on and why —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "I'd spend my last $100 on a $40 steak dinner for my mom, a $30 "
    "bouquet, and $30 of gas to drive her home, because she's the only "
    "person who fed me for years when I had nothing — and I never once "
    "paid her back."
)


ENTRY_FILENAME = "entry.txt"


def main() -> None:
    # Gate guard: the entry must be 1-280 characters of real text.
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
