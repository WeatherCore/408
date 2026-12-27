from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, PAPER, RED, SANS, SERIF,
    SERIF_BOLD, SERIF_QUOTE, WHITE, footer, new_slide, paper_margin,
    red_underline,
)


def build(project):
    s = new_slide(role="cover")
    paper_margin(s)

    shadow = s.drop_shadow(dx=0, dy=14, blur=28, opacity=0.14)

    # Two real, unretouched exam clips form the cover's paper stack.
    with s.group("cover-papers") as g:
        g.photo(810, 72, 390, 155, "clips/2024_Q45.png", fit="contain",
                border=WHITE, border_width=5, filter=shadow, rotate=3.2,
                alt="2024 年 408 真题第 45 题，综合题")
        g.photo(720, 252, 490, 169, "clips/2021_Q28.png", fit="contain",
                border=WHITE, border_width=5, filter=shadow, rotate=-3.0,
                alt="2021 年 408 真题第 28 题，操作系统选择题")

    with s.group("cover-type") as g:
        g.text(72, 58, 700, "AN AI MENTOR FOR CHINA'S 408 EXAM", size=15,
               font=MONO, color=BLUE, letter_spacing=1.6, weight="bold")
        g.text(62, 88, 430, "408", size=202, font=SERIF_BOLD, color=INK,
               weight="bold", letter_spacing=-4)
        g.text(430, 198, 300, "mentor", size=76, font=SANS, color=RED,
               weight="normal", letter_spacing=1.2)
        red_underline(g, 434, 690, 282, width=3.2)

        g.text(
            72,
            340,
            660,
            size=42,
            font=SERIF,
            weight="bold",
            color=INK,
            leading=1.34,
            spans=[
                ("把 17 年真题，\n装进一份会讲\n「", {}),
                ("为什么", {"fill": RED}),
                ("」的教案。", {}),
            ],
        )

        g.text(72, 544, 700,
               "2009—2025  ·  799 道真题  ·  4 科  ·  1 位记得住你的 AI 良师",
               size=18, font=SANS, color=INK_SOFT, letter_spacing=0.2)

    with s.group("cover-note") as g:
        g.text(748, 466, 430, "真题，不是装饰。", size=25, font=SERIF_QUOTE,
               color=RED, italic=True, rotate=-2.2)
        g.text(748, 508, 430, "是每一次讲解的起点。", size=19, font=SANS,
               color=INK_SOFT, rotate=-2.2)

    with s.group("cover-meta") as g:
        g.line(72, 622, 300, 622, stroke=HAIR, stroke_width=0.8)
        g.text(72, 638, 400, "WEATHERCORE / 408  ·  MIT LICENSE", size=15,
               font=MONO, color=MUTED, letter_spacing=0.9)
        g.text(1008, 638, 200, "2026", size=15, font=MONO, color=MUTED,
               align="end", letter_spacing=0.9)

    s.save(project / "svg_output" / "01_cover.svg")
