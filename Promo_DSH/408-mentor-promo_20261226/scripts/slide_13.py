from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, RED, SANS, SERIF,
    SERIF_BOLD, SERIF_QUOTE, WHITE, new_slide, paper_margin, red_underline,
)


def build(project):
    s = new_slide(role="closing")
    paper_margin(s)

    with s.group("closing-copy") as g:
        g.text(72, 58, 700, "START HERE", size=15, font=MONO, color=RED,
               letter_spacing=1.6, weight="bold")
        g.text(72, 110, 760, "把 17 年真题，\n变成一位记得住你的老师。",
               size=52, font=SERIF, weight="bold", color=INK, leading=1.34)
        g.text(72, 270, 600, "开源  ·  MIT License  ·  即装即用", size=20,
               font=SANS, color=INK_SOFT)

        g.rect(72, 330, 760, 142, fill=WHITE, stroke=HAIR, stroke_width=0.8)
        g.rect(72, 330, 4, 142, fill=RED)
        g.text(92, 355, 700, "在任意 Agent 里说：", size=15, font=MONO,
               color=RED, letter_spacing=0.4, weight="bold")
        g.text(92, 383, 700, "帮我安装这个 skill：", size=18, font=SANS,
               color=INK)
        g.text(92, 419, 700, "https://github.com/WeatherCore/408", size=22,
               font=MONO, color=BLUE)

        g.text(72, 500, 600, "然后直接问：", size=15, font=MONO, color=MUTED,
               letter_spacing=0.4)
        g.text(72, 530, 650,
               "讲一下虚拟内存\n[os] 页面置换算法有哪些？\n我第一次接触，完全不懂 Cache",
               size=18, font=SANS, color=INK, leading=1.6)

        g.icon("simple-icons/github", 72, 636, size=22, fill=INK)
        g.text(104, 634, 360, "WeatherCore/408", size=15, font=MONO,
               color=INK)
        g.text(104, 658, 360, "MIT License  ·  2026", size=13, font=MONO,
               color=MUTED)

    with s.group("closing-mark") as g:
        g.text(860, 286, 360, "408", size=180, font=SERIF_BOLD, color="#958073",
               weight="bold", letter_spacing=-3)
        g.ellipse(1032, 402, 186, 128, fill="none", stroke=RED,
                  stroke_width=2.4, rotate=-4)
        g.text(850, 556, 360, "不用重新自我介绍。", size=24,
               font=SERIF_QUOTE,
               color=RED, italic=True)

    s.save(project / "svg_output" / "13_closing.svg")
