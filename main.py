#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line from the fridge to its owner."""

import os
from pathlib import Path

LINE = "3:04 a.m. The soup expires at dawn, shoes on, still believing your 'tomorrow, I promise' — I told it you'd come, so please don't make me the liar."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
