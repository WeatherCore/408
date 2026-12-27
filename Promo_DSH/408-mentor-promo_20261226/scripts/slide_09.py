from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, OCHRE, PAPER, RED, SANS,
    SERIF, SERIF_QUOTE, WHITE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)
    shadow = s.drop_shadow(dx=0, dy=10, blur=24, opacity=0.10)

    with s.group("memory-copy") as g:
        kicker(g, "08 / MEMORY", size=18)
        g.text(72, 112, 540, "下一次打开对话，\n它还记得你。", size=52,
               font=SERIF, weight="bold", color=INK, leading=1.32)
        g.text(72, 264, 490,
               "画像写在工作目录的 .408-mentor/profile.json，换一个窗口，不用重新自我介绍。",
               size=18, font=SANS, color=INK_SOFT, leading=1.65)

        g.line(64, 346, 64, 520, stroke=RED, width=1.2, opacity=0.38)
        g.circle(64, 346, 4, fill=RED)
        g.circle(64, 476, 4, fill=RED)
        g.text(88, 338, 420, "SESSION 01", size=18, font=MONO, color=RED,
               letter_spacing=1.0, weight="bold")
        g.text(88, 364, 460, "你说：我第一次接触虚拟内存。", size=19,
               font=SERIF, weight="bold", color=INK)
        g.text(88, 396, 460, "→ 初始化画像：level = beginner", size=18,
               font=MONO, color=MUTED)
        g.text(88, 468, 420, "SESSION 02", size=18, font=MONO, color=RED,
               letter_spacing=1.0, weight="bold")
        g.text(88, 494, 460, "新窗口，你说：接着讲 TLB。", size=19,
               font=SERIF, weight="bold", color=INK)
        g.text(88, 526, 460, "→ 读取画像：知道你的水平与弱项", size=18,
               font=MONO, color=MUTED)
        g.text(88, 584, 500, "回答开头：这个点你最近错得多，我们重点过一遍。",
               size=18, font=SERIF_QUOTE, color=RED, italic=True)

    with s.group("memory-code") as g:
        g.rect(650, 110, 558, 400, fill=WHITE, stroke=HAIR, stroke_width=0.8,
               filter=shadow)
        g.rect(650, 110, 4, 400, fill=RED)
        g.text(674, 126, 510, "profile.json / 示例画像（字段节选）",
               size=18, font=MONO, color=RED, letter_spacing=0.6, weight="bold")
        g.text(
            674,
            162,
            508,
            size=17,
            font=MONO,
            color=INK,
            leading=1.5,
            spans=[
                ("{\n  ", {}),
                ("\"version\"", {"fill": BLUE}), (": ", {}),
                ("2", {"fill": RED}), (",\n  ", {}),
                ("\"level\"", {"fill": BLUE}), (": ", {}),
                ("\"review\"", {"fill": OCHRE}), (",\n  ", {}),
                ("\"stats\"", {"fill": BLUE}), (": {\n    ", {}),
                ("\"totalQuestions\"", {"fill": BLUE}), (": ", {}),
                ("9", {"fill": RED}), (",\n    ", {}),
                ("\"correct\"", {"fill": BLUE}), (": ", {}),
                ("4", {"fill": RED}), ("\n  },\n  ", {}),
                ("\"weakTopics\"", {"fill": BLUE}), (": [\n    { ", {}),
                ("\"topic\"", {"fill": BLUE}), (": ", {}),
                ("\"TLB\"", {"fill": OCHRE}), (", ", {}),
                ("\"correctRate\"", {"fill": BLUE}), (": ", {}),
                ("0.25", {"fill": RED}), (" },\n    { ", {}),
                ("\"topic\"", {"fill": BLUE}), (": ", {}),
                ("\"页面置换\"", {"fill": OCHRE}), (", ", {}),
                ("\"correctRate\"", {"fill": BLUE}), (": ", {}),
                ("0.33", {"fill": RED}), (" }\n  ]\n}", {}),
            ],
        )
        g.text(674, 482, 510, "示例数据 · 字段节选", size=18, font=MONO,
               color=MUTED)

        g.text(650, 540, 548,
               "弱项规则：最近 10 题同一知识点 ≥3 答且正确率 <50% → 入列；回升自动出列。",
               size=18, font=SANS, color=MUTED, leading=1.6)
        g.text(650, 640, 548, "原子写入 + 写锁 + 审计轨迹", size=18,
               font=SANS, color=BLUE)

    footer(s, 9)
    s.save(project / "svg_output" / "09_memory.svg")
