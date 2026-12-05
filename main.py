"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in
2027 to entry.txt. Standard library only, fully deterministic.
"""

import os

LINE = (
    "In 2027 Bitcoin closes above $250,000 after an AI agent executes "
    "the year's largest single BTC trade on a major exchange, "
    "out-trading every human desk."
)


def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
