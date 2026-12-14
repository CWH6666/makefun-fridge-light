#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one line, spoken by the fridge light."""

import os
from pathlib import Path

# The fridge light names the specific leftover (Maya's labeled tiramisu),
# quotes the excuse mumbled mid-bite ("just leveling it"), names who gets
# blamed at breakfast (Biscuit), and turns it in the final clause:
# Biscuit was asleep on your pillow.
LINE = (
    "At 3 a.m. I saw you eat Maya's labeled tiramisu, mumble "
    "'just leveling it,' then blame Biscuit at breakfast — "
    "Biscuit was asleep on your pillow."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
