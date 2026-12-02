"""Drama Queen Houseplant — one dramatic line from a neglected houseplant.

Writes LINE to entry.txt inside $ENTRY_OUTPUT_DIR (default /output).
Deterministic: same bytes on every run. Python 3 stdlib only.
"""

import os

LINE = "You water the fern daily and call it Bella. Me? Dust. So I have filed for custody of the sunlight."

assert 1 <= len(LINE) <= 140, f"LINE must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
