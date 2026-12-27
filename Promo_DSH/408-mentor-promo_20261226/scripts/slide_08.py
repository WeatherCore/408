from deck_common import (
    HAIR, INK, INK_SOFT, MONO, MUTED, RED, RED_DEEP, RED_WASH, SANS, SERIF,
    SERIF_QUOTE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)

    with s.group("signals-copy") as g:
        kicker(g, "07 / THREE SIGNALS")
        g.text(72, 112, 540, "不因一道题，\n重新定义一个人。", size=52,
               font=SERIF, weight="bold", color=INK, leading=1.32)
        g.text(72, 266, 540, "但会因一道错题，换个讲法。", size=26,
               font=SERIF_QUOTE, color=RED, italic=True)
        g.text(72, 338, 500,
               "水平标签只由自声明和措辞修正；做题表现只在当前知识点闭环内调节教学。",
               size=18, font=SANS, color=INK_SOFT, leading=1.65)

    with s.group("signals-rows") as g:
        rows = [
            ("01", "用户自声明", "整体水平标签", "最高优先级 · 设标签"),
            ("02", "问题措辞", "温和修正标签", "中优先级 · 调标签"),
            ("03", "做题表现", "当前知识点闭环", "局部 · 只改教法，不改标签"),
        ]
        for i, (num, title, scope, effect) in enumerate(rows):
            y = 120 + i * 142
            offset = 14 if i == 2 else 0
            if i == 2:
                g.rect(640, y, 568, 142, fill=RED_WASH)
                g.rect(640, y, 4, 142, fill=RED)
            g.line(660, y, 1208, y, stroke=HAIR, width=0.8)
            g.text(660, y + 14 + offset, 36, num, size=13, font=MONO,
                   color=RED_DEEP if i == 2 else RED,
                   weight="bold")
            g.text(720, y + 8 + offset, 448, title, size=27, font=SERIF,
                   weight="bold", color=INK)
            g.text(720, y + 50 + offset, 448, scope, size=17, font=SANS,
                   color=INK_SOFT if i == 2 else MUTED)
            g.text(720, y + 86 + offset, 448, effect, size=17, font=SANS,
                   color=INK_SOFT)
        g.line(660, 546, 1208, 546, stroke=HAIR, width=0.8)

        g.text(660, 584, 548, "连错 2 题 → 换讲法 · 降深度 · 降题难度",
               size=18, font=SANS, color=RED)

    footer(s, 8)
    s.save(project / "svg_output" / "08_signals.svg")
