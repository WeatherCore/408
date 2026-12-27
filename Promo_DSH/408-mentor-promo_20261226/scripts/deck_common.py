"""Shared constants and lightweight helpers for the 408-mentor promo deck."""

from pathlib import Path
import sys

SKILL_DIR = Path(r"C:\Users\lenovo\.dsh\skills\PPT-master")
sys.path.insert(0, str(SKILL_DIR / "scripts"))

from svg_slide import Grid, Rect, Slide  # noqa: E402


PROJECT = Path(__file__).resolve().parents[1]
W, H = 1280, 720
TOTAL_SLIDES = 13

# Paper, ink, and the three editorial accents.
PAPER = "#F7F4EC"
PAPER_DEEP = "#EFEADF"
WHITE = "#FFFFFF"
INK = "#17191C"
INK_SOFT = "#3E4247"
MUTED = "#6B6C69"
HAIR = "#D7D0C2"
HAIR_DARK = "#BDB5A5"
RED = "#B93A24"
RED_DEEP = "#A83422"
RED_SOFT = "#C85A43"
RED_WASH = "#F1DDD6"
BLUE = "#2F5D8A"
BLUE_WASH = "#DDE6EF"
TEAL = "#2E6B62"
TEAL_WASH = "#DCE8E4"
OCHRE = "#8F5E22"
OCHRE_WASH = "#F0E4D0"

SERIF = "Noto Serif SC"
SERIF_BOLD = "Noto Serif SC"
SERIF_QUOTE = "Microsoft YaHei"
SANS = "Microsoft YaHei"
MONO = "Consolas"

SUBJECT_COLORS = {
    "ds": BLUE,
    "co": RED,
    "os": TEAL,
    "net": OCHRE,
}


def new_slide(role: str = "content", bg: str = PAPER) -> Slide:
    return Slide(
        W,
        H,
        project_path=PROJECT,
        role=role,
        lang="zh-CN",
        bg=bg,
        font=SANS,
    )


def paper_margin(s: Slide, *, x: float = 44, opacity: float = 0.16) -> None:
    """A single red notebook margin line, kept away from all live copy."""
    s.rule(x, 0, x, H, stroke=RED, width=1.1, opacity=opacity)


def footer(s: Slide, number: int, *, dark: bool = False) -> None:
    """Lightweight running footer; no shared header or card template."""
    color = MUTED
    with s.group(f"footer-{number:02d}", role="footer") as g:
        g.rect(72, 684, 6, 6, fill=RED)
        g.text(86, 679, 340, "408-mentor  /  WeatherCore/408", size=12, font=MONO,
               color=color, letter_spacing=0.3)
        g.text(1008, 679, 200, f"{number:02d} / {TOTAL_SLIDES:02d}", size=12,
               font=MONO, color=color, align="end", letter_spacing=0.3)


def kicker(g, text: str, x: float = 72, y: float = 58, color: str = RED,
           size: float = 15.0, spacing: float = 1.4) -> float:
    return g.text(x, y, 760, text, size=size, font=MONO, color=color,
                  letter_spacing=spacing, weight="bold")


def red_underline(g, x1: float, x2: float, y: float, *, width: float = 2.6,
                  opacity: float = 1.0) -> None:
    mid = (x1 + x2) / 2
    g.path(
        f"M {x1:.1f} {y:.1f} Q {mid:.1f} {y + 4.5:.1f} {x2:.1f} {y - 2.5:.1f}",
        stroke=RED,
        stroke_width=width,
        stroke_opacity=opacity,
        fill="none",
        cap="round",
    )


def red_circle(g, cx: float, cy: float, rx: float, ry: float, *,
               width: float = 2.4, opacity: float = 1.0, rotate: float = -4) -> None:
    g.ellipse(cx, cy, rx, ry, fill="none", stroke=RED, stroke_width=width,
              stroke_opacity=opacity, rotate=rotate)


def hairline(g, x1: float, y1: float, x2: float, y2: float, *,
             color: str = HAIR, width: float = 0.8, opacity: float = 1.0) -> None:
    g.line(x1, y1, x2, y2, stroke=color, stroke_width=width, stroke_opacity=opacity)
