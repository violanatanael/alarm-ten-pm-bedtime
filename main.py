#!/usr/bin/env python3
"""Ten P.M. Is a Real Bedtime — one-line entry for make.fun.

Writes a single original line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output). Fully offline.
"""

import os
import stat
from pathlib import Path

LINE = (
    "You ring, I negotiate: five minutes now, and tonight "
    "we pretend 10 p.m. is a real bedtime."
)


def check_gate(line: str) -> None:
    """Gate: one UTF-8 line, 1-160 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, cap is 160"
    line.encode("utf-8")


def main() -> None:
    check_gate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {entry_path}: {LINE}")


if __name__ == "__main__":
    main()
