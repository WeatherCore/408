"""CLI entry: build selected slides (or all) into svg_output/."""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

SLIDES = [
    "slide_01", "slide_02", "slide_03", "slide_04", "slide_05",
    "slide_06", "slide_07", "slide_08", "slide_09", "slide_10",
    "slide_11", "slide_12",
]

args = sys.argv[1:]
picked = [int(a) for a in args if a.isdigit()] or list(range(1, len(SLIDES) + 1))
for n in picked:
    mod = importlib.import_module(SLIDES[n - 1])
    mod.build()
    print(f"built slide {n:02d}")
