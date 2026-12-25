#!/usr/bin/env python3
"""Write one first-person toaster excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "I blackened your toast because you stabbed a fork in me in 2022, "
    "never emptied my crumb tray since, and today my grudge and heating "
    "coil snapped together."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
