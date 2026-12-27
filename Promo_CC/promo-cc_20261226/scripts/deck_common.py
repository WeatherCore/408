"""Shared palette, typography and tiny helpers — 408-mentor promo deck, v2.

Design read: editorial magazine (ui-ux-pro-max "editorial-grid-magazine" + "Magazine
Style" pairing) on a strict light ground. Hard black/paper contrast, a single
electric accent, a crimson spot colour, real exam-page screenshots as the visual
anchor. No dark slides; ink only as accent bands and 1-inch badges.
"""
from pathlib import Path
import sys

SKILL_DIR = Path(r"C:\Users\lenovo\.claude\skills\PPT-master")
if str(SKILL_DIR / "scripts") not in sys.path:
    sys.path.insert(0, str(SKILL_DIR / "scripts"))

from svg_slide import Grid, Rect, Slide  # noqa: E402

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / "svg_output"
IMG = PROJECT / "images"

# ---- Color tokens --------------------------------------------------------
BG = "#F5F2EC"         # warm paper
PAPER = BG
WHITE = "#FFFFFF"      # clean plate for screenshots / cards
INK = "#111111"        # near-black text
INK2 = "#4A4742"       # secondary text (7.8:1)
MUTED = "#6B655C"      # tertiary (5.2:1 on BG)
HAIR = "#D8D2C7"       # hairlines
HAIR2 = "#B9B2A6"      # stronger rules

BLUE = "#1F3AF0"       # signature accent — electric Klein blue
BLUE_D = "#1529B8"     # pressed / darker blue for small text (7.3:1 on paper)
BLUE_S = "#E3E7FE"     # blue tint
RED = "#E23D2E"        # spot colour — 真题红
RED_D = "#C4301F"      # red for small text on paper (4.6:1)
RED_S = "#FBE5E1"
GOLD = "#C79A2E"       # warm accent sparingly
TEAL = "#0C7A70"
TEAL_S = "#DDF1EE"

# Subject identity (only used where a subject needs a colour, kept quiet)
SUBJ = {"DS": BLUE, "CO": "#0C7A70", "OS": "#B07A16", "NET": RED}
SUBJ_NAME = {"DS": "数据结构", "CO": "计组", "OS": "操作系统", "NET": "计网"}

# ---- Typography tokens ---------------------------------------------------
SANS = "Arial, Microsoft YaHei"
SERIF = "Cambria, Microsoft YaHei"
MONO = "Consolas"

T_HERO = 92
T_TITLE = 46
T_SUB = 21
T_BODY = 20
T_SMALL = 17
T_CAP = 14

PAGE_X = 72
PAGE_R = 1208
PAGE_W = PAGE_R - PAGE_X


def new_slide(role="content", bg=BG):
    return Slide(1280, 720, project_path=PROJECT, role=role, lang="zh-CN", bg=bg, font=SANS)


def grid():
    return Grid(1280, 720, margin_x=PAGE_X, margin_y=52, cols=12, gutter=20)


def kicker(g, x, y, text, color=BLUE):
    """Eyebrow label: small caps tracking, always the same treatment."""
    g.text(x, y, 760, text, size=T_CAP, color=color, weight="bold", letter_spacing=2.2)


def head(s, g, num, eyebrow, title, standfirst=None, eyebrow_color=BLUE):
    """Consistent editorial masthead: number + eyebrow, serif title, standfirst."""
    kicker(g, PAGE_X, 58, f"{num}   {eyebrow}", color=eyebrow_color)
    g.text(PAGE_X, 86, PAGE_W, title, size=T_TITLE, font=SERIF, weight="bold", color=INK,
           leading=1.15)
    if standfirst:
        g.text(PAGE_X, 150, 1020, standfirst, size=T_SUB, color=INK2, leading=1.45)


def page_num(s, n, total=12, color=None):
    c = color or MUTED
    with s.group(f"p{n:02d}-pageno") as g:
        g.text(PAGE_R - 90, 684, 90, f"{n:02d} / {total:02d}", size=12, color=c, align="end",
               font=MONO, weight="bold", letter_spacing=0.6)


def footer(s, n, text, color=None):
    """Bottom hairline with running footer copy and page number."""
    c = color or MUTED
    with s.group(f"p{n:02d}-footer") as g:
        g.line(PAGE_X, 662, PAGE_R, 662, stroke=HAIR, stroke_width=1)
    with s.group(f"p{n:02d}-footnote") as g:
        g.text(PAGE_X, 672, 900, text, size=15, color=c, leading=1.4)
    page_num(s, n, color=c)


def shot(s, g, x, y, w, image, border=HAIR2, shadow=True):
    """Place a real exam-page screenshot as a clean white plate with a frame."""
    from PIL import Image
    path = IMG / image if not str(image).startswith(("http", "/", "D:", "C:")) else Path(image)
    iw, ih = Image.open(path).size
    h = w * ih / iw
    sh = s.drop_shadow(dx=0, dy=10, blur=26, opacity=0.16) if shadow else None
    g.rect(x - 1, y - 1, w + 2, h + 2, fill=WHITE, stroke=border, stroke_width=1, filter=sh)
    g.photo(x, y, w, h, path, fit="contain")
    return h
