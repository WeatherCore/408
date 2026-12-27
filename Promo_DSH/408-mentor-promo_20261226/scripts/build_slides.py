"""Build selected pages of the 408-mentor promo deck.

Usage:
    python scripts/build_slides.py
    python scripts/build_slides.py 1 2 3
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

from deck_common import PROJECT


PAGES = {
    1: "slide_01",
    2: "slide_02",
    3: "slide_03",
    4: "slide_04",
    5: "slide_05",
    6: "slide_06",
    7: "slide_07",
    8: "slide_08",
    9: "slide_09",
    10: "slide_10",
    11: "slide_11",
    12: "slide_12",
    13: "slide_13",
}


def main() -> int:
    selected = [int(a) for a in sys.argv[1:]] or sorted(PAGES)
    for page in selected:
        module = importlib.import_module(PAGES[page])
        module.build(PROJECT)
        print(f"[built] page {page:02d}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
