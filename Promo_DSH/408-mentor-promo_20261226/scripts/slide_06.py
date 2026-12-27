import json
from pathlib import Path

from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, OCHRE, PAPER, RED, SANS,
    SERIF, SERIF_BOLD, SERIF_QUOTE, SUBJECT_COLORS, TEAL, WHITE, footer,
    kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)

    data = json.loads((Path(project) / "analysis" / "exam_dots.json").read_text(encoding="utf-8"))
    rows = data["rows"]

    with s.group("archive-copy") as g:
        kicker(g, "05 / THE ARCHIVE", size=18)
        g.text(72, 88, 560, "17 年，799 道题。", size=48, font=SERIF,
               weight="bold", color=INK)
        g.text(64, 168, 470, "799", size=220, font=SERIF_BOLD, color=INK,
               weight="bold", letter_spacing=-3)
        g.text(72, 432, 480, "道真题，全部可检索。", size=24, font=SANS,
               color=INK)
        g.text(72, 478, 480, "2009—2025  ·  每年 47 题", size=18, font=MONO,
               color=MUTED, letter_spacing=0.4)

        # A tiny two-part bar: 680 choice + 119 comprehensive.
        total = 799
        bar_x, bar_y, bar_w, bar_h = 72, 520, 440, 10
        choice_w = bar_w * 680 / total
        g.rect(bar_x, bar_y, choice_w, bar_h, fill=INK)
        g.rect(bar_x + choice_w, bar_y, bar_w - choice_w, bar_h, fill=RED)
        g.text(72, 542, 240, "680 选择", size=18, font=MONO, color=INK)
        g.text(292, 542, 220, "119 综合", size=18, font=MONO, color=RED)

        g.text(72, 596, 500, "每个点，都是一道真题。", size=22,
               font=SERIF_QUOTE,
               color=RED, italic=True)

    # One dot per question: 17 rows (years) x 47 columns (question numbers).
    with s.group("archive-dots") as g:
        cell = 11.8
        radius = 3.2
        x0, y0 = 650, 160
        g.line(616, y0 + 4, 616, y0 + 17 * cell - 4, stroke=RED, width=1.0,
               opacity=0.38)

        for i, row in enumerate(rows):
            y = y0 + i * cell + cell / 2
            for j, subject in enumerate(row["subjects"]):
                x = x0 + j * cell + cell / 2
                g.circle(x, y, radius, fill=SUBJECT_COLORS[subject])

        for i, row in enumerate(rows):
            if i % 4 == 0 or i == len(rows) - 1:
                y = y0 + i * cell + cell / 2
                g.text(610, y - 12, 44, str(row["year"]), size=18, font=MONO,
                       color=MUTED, align="end")

        legend = [
            ("ds", "DS", "218", BLUE),
            ("co", "CO", "218", RED),
            ("os", "OS", "209", TEAL),
            ("net", "NET", "154", OCHRE),
        ]
        for i, (_, label, count, color) in enumerate(legend):
            x = 650 + i * 142
            g.circle(x + 4, 396, 4.2, fill=color)
            g.text(x + 16, 384, 120, f"{label}  {count}", size=18, font=MONO,
                   color=INK)

        g.text(650, 436, 540, "行 = 年份  ·  列 = 题号  ·  颜色 = 科目",
               size=18, font=SANS, color=MUTED)
        g.text(650, 478, 540, "数据口径：exam-index.json / 799 questions",
               size=18, font=MONO, color=MUTED)

    footer(s, 6)
    s.save(project / "svg_output" / "06_archive.svg")
