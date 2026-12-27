from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, PAPER, RED, SANS, SERIF, Rect,
    WHITE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)

    with s.group("engine-copy", bounds=Rect(0, 0, 1280, 720)) as g:
        kicker(g, "06 / THE ENGINE")
        g.text(72, 96, 1000, "不是提示词包。是一条可验证的工程链路。",
               size=46, font=SERIF, weight="bold", color=INK)
        g.text(72, 160, 1050,
               "从 17 年 PDF 到可检索的真题，每一步都有脚本、数据和校验。",
               size=18, font=SANS, color=INK_SOFT)

        for x1, x2 in [(117, 323), (357, 563), (597, 803), (837, 1043), (1077, 1180)]:
            g.line(x1, 282, x2, 282, stroke=HAIR, width=1.2)
        nodes = [
            ("17 年 PDF", "2009—2025"),
            ("文本提取", "PyMuPDF + OCR"),
            ("按题分割", "每年 47 题"),
            ("知识点标注", "4,740 条关联"),
            ("倒排索引", "1,947 个键"),
        ]
        xs = [100, 340, 580, 820, 1060]
        for i, ((title, body), x) in enumerate(zip(nodes, xs)):
            g.circle(x, 282, 17, fill=PAPER, stroke=RED, stroke_width=1.5)
            g.text(x, 273, 24, f"{i + 1}", size=12, font=MONO,
                   color=RED, align="center", weight="bold")
            g.text(x, 312, 200, title, size=20, font=SERIF, weight="bold",
                   color=INK, align="center")
            g.text(x, 340, 200, body, size=18, font=SANS, color=MUTED,
                   align="center")

        g.rect(72, 400, 560, 170, fill=WHITE, stroke=HAIR, stroke_width=0.8)
        g.rect(72, 400, 4, 170, fill=RED)
        g.text(92, 416, 500, "REAL OUTPUT / 节选", size=13, font=MONO,
               color=RED, letter_spacing=0.8, weight="bold")
        g.text(92, 448, 516,
               "$ node scripts/exam-pdf-loader.js stats\n"
               "总题目数：799\n"
               "choice: 680 / comprehensive: 119\n"
               "ds 218 · co 218 · os 209 · net 154",
               size=18, font=MONO, color=INK, leading=1.55)

        metrics = [
            ("99.87%", "单题裁剪覆盖"),
            ("1,947", "倒排索引键"),
            ("2,020", "知识点词条"),
            ("38", "同义词组"),
        ]
        for i, (value, label) in enumerate(metrics):
            col = i % 2
            row = i // 2
            x = 680 + col * 272
            y = 400 + row * 92
            g.line(x, y - 10, x + 252, y - 10, stroke=HAIR, width=0.8)
            g.text(x, y, 252, value, size=40, font=SERIF, color=INK,
                   weight="bold")
            g.text(x, y + 48, 252, label, size=18, font=SANS, color=MUTED)

        g.text(72, 606, 560,
               "索引一次构建，运行时只读；检索走 search 子命令，不直接读 800KB JSON。",
               size=18, font=SANS, color=MUTED)
        g.text(680, 606, 528, "官方答案：17 年 × 40 题，逐题视觉核验。",
               size=18, font=SANS, color=RED, italic=True)

    footer(s, 7)
    s.save(project / "svg_output" / "07_engine.svg")
