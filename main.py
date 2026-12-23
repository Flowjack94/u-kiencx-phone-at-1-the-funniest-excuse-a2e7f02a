#!/usr/bin/env python3
"""Writes the dying phone's one-line excuse to the output entry file."""
import os
from pathlib import Path

ENTRY = (
    "I warned you at 20% and begged at 10%; at 1% I have just enough "
    "power to watch you hunt for the charger you lent your cousin in March."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
