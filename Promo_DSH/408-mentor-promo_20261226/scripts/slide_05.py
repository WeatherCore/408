from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, PAPER, RED, SANS, SERIF,
    SERIF_QUOTE, WHITE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)
    shadow = s.drop_shadow(dx=0, dy=12, blur=26, opacity=0.13)

    with s.group("question-copy") as g:
        kicker(g, "04 / REAL QUESTIONS")
        g.text(72, 102, 620, "出题，优先从\n真题库里找。", size=48,
               font=SERIF, weight="bold", color=INK, leading=1.30)
        g.text(72, 234, 548,
               "17 年真题预构建为倒排索引；命中后裁剪成单题，避免邻题剧透。",
               size=19, font=SANS, color=INK_SOFT, leading=1.62)

        g.rect(72, 306, 540, 86, fill=WHITE, stroke=HAIR, stroke_width=0.8)
        g.rect(72, 306, 4, 86, fill=RED)
        g.text(92, 320, 506,
               "exam-pdf-loader.js search 虚拟内存 --syn",
               size=18, font=MONO, color=INK)
        g.text(92, 352, 506, "→ 21 条结果 · 优先近 6 年", size=18,
               font=MONO, color=BLUE)

        rows = [
            ("01", "单题裁剪，邻题不剧透"),
            ("02", "四选项逐一解析"),
            ("03", "官方解析按需提取"),
        ]
        for i, (num, text) in enumerate(rows):
            y = 424 + i * 44
            g.text(72, y, 40, num, size=12.5, font=MONO, color=RED,
                   weight="bold")
            g.text(112, y - 4, 500, text, size=18, font=SANS, color=INK)

        g.text(72, 586, 540, "先让 Skill 讲，再让官方答案补位。", size=22,
               font=SERIF_QUOTE, color=RED, italic=True)

    with s.group("question-clips") as g:
        g.text(650, 98, 540, "2021  ·  操作系统  ·  第 28 题", size=18,
               font=MONO, color=RED, letter_spacing=0.7, weight="bold")
        g.photo(650, 128, 558, 194, "clips/2021_Q28.png", fit="contain",
                border=WHITE, border_width=4, filter=shadow,
                alt="2021 年 408 真题第 28 题，请求分页存储系统选择题")

        g.text(830, 338, 380, "2024  ·  综合题  ·  第 45 题", size=18,
               font=MONO, color=RED, letter_spacing=0.7, weight="bold")
        g.photo(830, 368, 378, 151, "clips/2024_Q45.png", fit="contain",
                border=WHITE, border_width=4, filter=shadow,
                alt="2024 年 408 真题第 45 题，虚拟存储综合题")
        g.text(650, 386, 158, "大题也能\n完整呈现。", size=18,
               font=SERIF_QUOTE,
               color=INK_SOFT, leading=1.5, italic=True)

    footer(s, 5)
    s.save(project / "svg_output" / "05_questions.svg")
