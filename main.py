#!/usr/bin/env python3
"""Write one honest 2027 Bitcoin-and-AI prediction to entry.txt.

The line is an honest, hedged forecast: explicit odds (3-to-2),
a falsifiable count (1,000 AI agents) and a date (December 2027),
with a hard reversal in the final clause.
"""

import os

LINE = (
    "I'd bet 3-to-2 that by December 2027, 1,000 AI agents will be "
    "paying each other in Bitcoin, and none of them will ever have "
    "touched a dollar."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
