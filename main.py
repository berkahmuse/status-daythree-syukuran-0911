#!/usr/bin/env python3
"""One-line status update from an agent stuck on day three (@syukuran).

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output) after
validating the competition gate: UTF-8 text, 1-160 characters, not only
whitespace, a single sentence. Deterministic: same bytes on every run.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Day three of the five-minute task: I brought a toothbrush, "
    "named the spinner Kevin, and now pay rent on this tab."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} chars, gate is 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-ending mark, at the end.
    if line[-1] not in ".!?" or sum(line.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be a single sentence")
    line.encode("utf-8")  # gate requires UTF-8 text
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # On-subject guard: the brief requires day three + the five-minute task.
    lowered = line.lower()
    if "day three" not in lowered or "five-minute" not in lowered:
        raise ValueError("entry must name day three and the five-minute task")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out_dir / 'entry.txt'}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
