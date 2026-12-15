#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line from the fridge to its owner.

Angle: custody-handover / expiry witness. The fridge texts like a
co-parent at handover time, reporting an expiring leftover as the party
waiting to be picked up and have a promise kept. Dry, a bit needy, and
observant about the midnight kitchen: one specific 3 a.m. detail, one
deadline at dawn, one small betrayal pending.
"""

import os
from pathlib import Path

# Built from clause-sized parts so each beat of the handover is visible:
# the timestamped report, the soup's misplaced trust, then the fridge's
# own stake in the promise it relayed. Joined, this is the locked line.
_LINE_PARTS = (
    "3:04 a.m. The soup expires at dawn, shoes on, ",
    "still believing your 'tomorrow, I promise' — ",
    "I told it you'd come, so please don't make me the liar.",
)
LINE = "".join(_LINE_PARTS)


def validate_line(line: str) -> None:
    """Enforce the kit gate: one line, 1-160 characters."""
    # "shoes on" is the load-bearing detail: the soup is not merely
    # expiring, it is dressed and waiting by the door like a child at a
    # custody handover — which is why the fridge, not the soup, ends up
    # pleading. Keep the validation strict so that beat can never be
    # silently truncated or split across lines.
    assert 1 <= len(line) <= 160, f"line length {len(line)} outside 1-160"
    assert "\n" not in line and "\r" not in line, "line must be single-line"


def main() -> None:
    validate_line(LINE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
