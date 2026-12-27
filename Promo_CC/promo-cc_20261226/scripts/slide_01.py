"""P01 — Cover (anchor): editorial poster. Giant serif 408, real exam clips as evidence."""
from deck_common import *

DIGIT = 282
ADV = 0.66338  # Cambria bold digit advance / em
BASE = 356  # baseline of "408"


def build():
    s = new_slide(role="cover")

    # subtle paper texture: a faint 12-col baseline grid on the left half only
    with s.group("cover-grid") as g:
        for i in range(1, 12):
            g.line(PAGE_X + i * 96, 0, PAGE_X + i * 96, 720, stroke="#EEE9E0", stroke_width=1)

    # ---- focal numeral ----
    with s.group("cover-408") as g:
        g.text(56, 92, 3.2 * ADV * DIGIT + 20, "408", size=DIGIT, font=SERIF, weight="bold",
               color=INK, leading=0.9)
        # the accent bar the masthead hangs on
        g.rect(56, 404, 300, 8, fill=BLUE)

    with s.group("cover-issue") as g:
        g.text(56, 436, 420, "ISSUE 01  ·  AGENT SKILL", size=16, color=BLUE, weight="bold",
               letter_spacing=2.4, font=MONO)
        g.text(56, 468, 540, "考研 408 学习导师", size=44, font=SERIF, weight="bold", color=INK,
               leading=1.1)
        g.text(56, 544, 560, "", spans=[
            ("一个把 ", {"size": 24, "fill": INK2}),
            ("17 年真题", {"size": 24, "fill": INK, "weight": "bold"}),
            (" 装进教案的 AI 良师", {"size": 24, "fill": INK2}),
        ])
        g.text(56, 588, 540, "讲原理 · 辨易错 · 出真题 · 追弱项", size=22, color=INK2,
               letter_spacing=1)

    with s.group("cover-brand") as g:
        # solid ink badge for the repo mark
        g.rect(56, 640, 30, 30, fill=INK)
        g.icon("simple-icons/github", 63, 647, 16, fill=WHITE, preserve_color=False)
        g.text(98, 640, 320, "WeatherCore/408", size=19, color=INK, weight="bold", font=MONO)
        g.text(98, 668, 320, "MIT License · 开源 Skill", size=16, color=INK2)

    # ---- right column: real exam-page clips stacked like evidence ----
    clips = [("2012_Q10.png", "2012 · 第 10 题 · 排序"), ("2025_Q41.png", "2025 · 第 41 题 · 综合"),
             ("2025_Q25.png", "2025 · 第 25 题 · 调度"), ("2025_Q40.png", "2025 · 第 40 题 · 协议")]
    sx, sw = 694, 514
    y = 86
    with s.group("cover-clips") as g:
        g.text(sx, 58, sw, "真实真题页 · 单题裁剪", size=14, color=RED_D, weight="bold",
               letter_spacing=2.2, font=MONO)
        offsets = [0, 20, -10, 8]
        gap = 22
        for i, (img, label) in enumerate(clips):
            x = sx + offsets[i]
            w = sw - abs(offsets[i])
            g.rect(x, y, w, 30, fill=INK)
            g.text(x + 14, y, w - 28, label, size=15, color=WHITE, font=MONO, box_h=30,
                   valign="middle")
            h = shot(s, g, x, y + 30, w, img)
            y += 30 + h + gap

    # corner marks
    with s.group("cover-marks") as g:
        for (mx, my) in [(36, 36), (1244, 36), (36, 684), (1244, 684)]:
            g.line(mx - 8, my, mx + 8, my, stroke=HAIR2, stroke_width=1)
            g.line(mx, my - 8, mx, my + 8, stroke=HAIR2, stroke_width=1)

    s.save(OUT / "01_cover.svg")
