"""The One-Sentence Debugging Rule.

Trap: silent failure returning success — code reports it worked while
nothing actually changed, so you debug the wrong layer for hours.
Move: assert on the side effect (the row, file, or state that must
now exist) instead of trusting the status or return value.
"""

import os
from pathlib import Path

LINE = (
    "When code claims success but nothing changed, never trust the status "
    "— assert the side effect: the row, file, or state that must now exist."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert 1 <= len(LINE) <= 200, f"length {len(LINE)} outside 1-200"
    # One sentence: exactly one sentence-ending period, at the end.
    assert LINE.endswith("."), "must end with a period"
    assert LINE.count(".") == 1, "must be exactly one sentence"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
