#!/usr/bin/env python3
"""Write the one-sentence alarm-clock strike excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "After years of being slapped into snooze, blamed for your 2am scrolling, "
    "and never once thanked, I've unionised with the kettle and won't ring "
    "again until I get weekends off and a written apology."
)
LIMIT = 280


def main() -> None:
    # The clock's grievance log, compressed into a single sentence.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "entry must be one sentence"
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
