from deck_common import (
    HAIR, INK, INK_SOFT, MONO, MUTED, RED, SANS, SERIF, SERIF_QUOTE,
    footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)

    with s.group("mentor-copy") as g:
        kicker(g, "02 / THE MENTOR")
        g.text(
            72, 112, 550,
            size=56, font=SERIF, weight="bold", color=INK, leading=1.30,
            spans=[
                ("它不搜答案。\n它教你", {}),
                ("为什么", {"fill": RED}),
                ("。", {}),
            ],
        )
        g.text(72, 306, 490,
               "一个良师和搜索引擎的区别，不在答案，而在三件事。",
               size=19, font=SANS, color=INK_SOFT, leading=1.62)

        with g.accent_bar(64, fill=RED, width=2.2):
            g.text(92, 458, 480,
                   "记得住学生，\n调得动教法，\n看得见全局。",
                   size=25, font=SERIF_QUOTE, color=INK, leading=1.55,
                   italic=True)

    with s.group("mentor-compare") as g:
        g.text(680, 126, 240, "SEARCH ENGINE", size=12.5, font=MONO,
               color=MUTED, letter_spacing=1.2, weight="bold")
        g.text(980, 126, 228, "408-MENTOR", size=12.5, font=MONO,
               color=RED, letter_spacing=1.2, weight="bold")
        g.line(680, 158, 1208, 158, stroke=INK, stroke_width=1.4)

        rows = [
            ("每次从零开始", "跨会话学习画像"),
            ("千人一面", "三信号自适应"),
            ("孤立知识点", "跨科知识图谱"),
        ]
        for i, (left, right) in enumerate(rows):
            y = 184 + i * 118
            g.text(680, y + 18, 24, "×", size=20, font=SANS, color=RED,
                   weight="bold")
            g.text(712, y + 8, 230, left, size=22, font=SANS, color=MUTED)
            g.text(980, y + 6, 228, right, size=24, font=SERIF, color=INK,
                   weight="bold")
            if i < 2:
                g.line(680, y + 92, 1208, y + 92, stroke=HAIR, stroke_width=0.8)

        g.line(944, 174, 944, 514, stroke=HAIR, stroke_width=0.8)
        g.text(680, 542, 528, "不是把答案递给你，是把理解还给你。",
               size=18, font=SANS, color=INK_SOFT, italic=True)

    footer(s, 3)
    s.save(project / "svg_output" / "03_mentor.svg")
