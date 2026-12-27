from deck_common import (
    HAIR, INK, INK_SOFT, MONO, MUTED, RED, SANS, SERIF, SERIF_QUOTE,
    footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)
    shadow = s.drop_shadow(dx=0, dy=10, blur=24, opacity=0.10)

    with s.group("gap-copy") as g:
        kicker(g, "01 / THE GAP")
        g.text(
            72, 112, 760,
            size=58, font=SERIF, weight="bold", color=INK, leading=1.30,
            spans=[
                ("刷题能查漏。\n查完缺的那块，", {}),
                ("谁来补？", {"fill": RED}),
            ],
        )
        g.text(72, 322, 552,
               "408 从来不缺题。缺的是有人把「为什么这样、怎么考、坑在哪」讲清楚。",
               size=21, font=SANS, color=INK_SOFT, leading=1.62)
        g.text(72, 500, 520, "缺的不是题量，是理解。", size=27,
               font=SERIF_QUOTE, color=RED, italic=True)

    with s.group("gap-symptoms") as g:
        rows = [
            ("01", "背下了结论", "却说不清为什么"),
            ("02", "换个问法", "就不会了"),
            ("03", "四科各学各的", "综合题一考就散"),
        ]
        for i, (num, title, body) in enumerate(rows):
            y = 132 + i * 148
            g.line(760, y, 1208, y, stroke=HAIR, stroke_width=0.8)
            g.text(760, y + 22, 50, num, size=13, font=MONO, color=RED,
                   weight="bold", letter_spacing=0.6)
            g.text(812, y + 12, 396, title, size=29, font=SERIF,
                   weight="bold", color=INK)
            g.text(812, y + 60, 396, body, size=18, font=SANS, color=MUTED)
        g.line(760, 576, 1208, 576, stroke=HAIR, stroke_width=0.8)

    with s.group("gap-close") as g:
        g.text(760, 602, 448, "这就是 408-mentor 要补的那块。", size=18,
               font=SERIF_QUOTE, color=RED, italic=True)

    footer(s, 2)
    s.save(project / "svg_output" / "02_gap.svg")
