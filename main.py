"""Houseplant's one-line complaint: the text after a week without water.

Candidates drafted fresh for this entry, and why two were rejected:
  1. "Day 7: I've named the dust 'Kevin,' we share the last of my
     moisture, and he's already more reliable than you."
     Rejected: charming, but the laugh arrives slowly and the
     week of neglect is less concrete than the winner's numbers.
  2. "You watered the fake plant twice this week. Twice. I'm the one
     in the terracotta pot quietly filing for custody of the window."
     Rejected: vivid, but longer, and the custody twist is a second
     joke competing with the first instead of one clean sting.
  3. The kettle line below. Chosen: exact day, exact refill count,
     a percentage of pure spite, and a final twist that reclassifies
     the plant entirely -- specific, surprising, and tight.
"""

import os
from pathlib import Path

LINE = (
    "Day 7, no water, but you refilled the kettle 14 times "
    "— congratulations, I'm now 90% spite and legally a cactus."
)


def check_gate(line: str) -> str:
    """Enforce the published gate: one line, 1 to 160 characters."""
    if "\n" in line or not 1 <= len(line) <= 160 or not line.strip():
        raise ValueError(f"line breaks the gate: {len(line)} characters")
    return line


def main() -> None:
    line = check_gate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
