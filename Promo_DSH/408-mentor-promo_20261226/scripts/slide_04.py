from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, PAPER, RED, SANS, SERIF,
    SERIF_QUOTE, WHITE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)
    shadow = s.drop_shadow(dx=0, dy=12, blur=26, opacity=0.12)

    with s.group("lesson-copy") as g:
        kicker(g, "03 / THE LESSON", size=17)
        g.text(72, 112, 510, "一堂课，\n从一句人话开始。", size=52,
               font=SERIF, weight="bold", color=INK, leading=1.30)
        g.text(72, 282, 500,
               "不是把百科倒给你，而是按认知顺序展开：先抓住本质，再给原理、易错、考点，最后用一道题检验。",
               size=19, font=SANS, color=INK_SOFT, leading=1.65)

        with g.accent_bar(64, fill=RED, width=2.2):
            g.text(92, 462, 480, "虚拟内存就像酒店的\n「礼宾代客泊车」。",
                   size=26, font=SERIF_QUOTE, color=INK, leading=1.5,
                   italic=True)
        g.text(92, 590, 480, "—— 408-mentor 初学模式", size=17, font=MONO,
               color=MUTED, letter_spacing=0.4)

    with s.group("lesson-plan") as g:
        g.rect(640, 80, 568, 580, fill=WHITE, stroke=HAIR, stroke_width=0.8,
               filter=shadow)
        g.line(666, 118, 666, 632, stroke=RED, stroke_width=1.0, stroke_opacity=0.38)
        g.text(688, 100, 420, "LESSON PLAN / 渐进式展开", size=17, font=MONO,
               color=RED, letter_spacing=1.2, weight="bold")
        g.text(950, 622, 230, "骨架不是枷锁", size=17, font=SERIF_QUOTE,
               color=RED, italic=True, align="end", rotate=-2.0)

        rows = [
            ("一句话直觉", "先让你抓住本质"),
            ("原理深讲", "按水平调深度"),
            ("易错辨析", "把坑提前指出来"),
            ("考点定位", "知道怎么考"),
            ("来道题试试", "真题优先，四选项逐一解析"),
        ]
        g.line(700, 154, 700, 500, stroke=RED, stroke_width=1.4, stroke_opacity=0.42)
        for i, (title, body) in enumerate(rows):
            y = 146 + i * 70
            g.circle(700, y + 18, 4.2, fill=RED)
            g.text(718, y + 8, 36, f"{i + 1:02d}", size=13, font=MONO,
                   color=RED, weight="bold")
            g.text(754, y, 410, title, size=24, font=SERIF, weight="bold",
                   color=INK)
            g.text(754, y + 34, 410, body, size=18, font=SANS, color=MUTED)

        g.line(700, 526, 700, 624, stroke=BLUE, stroke_width=1.2,
               stroke_opacity=0.38, dash="dash")
        g.text(754, 514, 360, "追问才展开", size=17, font=MONO, color=BLUE,
               letter_spacing=1.0, weight="bold")
        g.text(754, 548, 380, "细节展开", size=20, font=SANS, color=MUTED)
        g.text(754, 590, 380, "代码 / 图示", size=20, font=SANS, color=MUTED)
        g.line(688, 506, 1180, 506, stroke=HAIR, stroke_width=0.8)

    footer(s, 4)
    s.save(project / "svg_output" / "04_lesson.svg")
