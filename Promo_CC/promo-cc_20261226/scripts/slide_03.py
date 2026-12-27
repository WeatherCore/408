"""P03 — Positioning: a mentor, not a search engine (pull-quote + comparison list)."""
from deck_common import *

ROWS = [
    ("users", "记得住你", "每次对话从零开始，上一次答错的题不再提起",
     "跨会话学习画像：水平标签与做题记录写入本地 profile.json"),
    ("adjustments", "调得动教法", "千人一面，同一套解释丢给所有人",
     "三信号分层：自声明定标签，措辞温和修正，做题表现即时调节"),
    ("hierarchy-2", "看得见全局", "只回答你问的那一个点，关联知识靠你自己想起来",
     "跨科图谱：讲 OS 虚拟内存时，主动提示它牵连计组的 TLB"),
]


def build():
    s = new_slide()

    with s.group("p03-head") as g:
        head(s, g, "02", "POSITIONING · 定位", "它是良师，不是搜索引擎",
             "良师与搜索引擎的差别只有三件事\n—— 三个支柱，各自落到具体文件与脚本。")

    # ---------- oversized pull quote on the right ----------
    with s.group("p03-quote") as g:
        qx = 806
        g.text(qx, 196, 60, "“", size=54, font=SERIF, weight="bold", color=RED, leading=0.8)
        g.text(qx, 306, 400, "", size=30, font=SERIF, weight="bold", color=INK, leading=1.32, spans=[
            ("它讲的是", {"font": SERIF}),
            ("为什么这样", {"font": SERIF, "fill": BLUE}),
            ("、\n怎么考、\n", {"font": SERIF}),
            ("坑在哪", {"font": SERIF, "fill": RED}),
            ("，\n而不是选 C 因为 ABCD。", {"font": SERIF}),
        ])
        g.text(qx, 524, 400, "—— 设计哲学 · README", size=16, color=INK2, weight="bold")
        g.rect(qx, 560, 60, 4, fill=INK)

    # ---------- left: three pillars, each a two-column comparison ----------
    x4 = PAGE_X
    c_search, c_mentor = 252, 544
    y0 = 206
    with s.group("p03-cols") as g:
        g.text(c_search, y0, 240, "搜索引擎", size=12, color=MUTED, weight="bold", letter_spacing=1.8,
               font=MONO)
        g.text(c_mentor, y0, 220, "408-mentor", size=12, color=BLUE, weight="bold",
               letter_spacing=1.8, font=MONO)
        g.line(PAGE_X, y0 + 24, 760, y0 + 24, stroke=INK, stroke_width=1.5)

    row_h = 142
    for i, (icon, name, search, mentor) in enumerate(ROWS):
        ry = y0 + 42 + i * row_h
        with s.group(f"p03-row{i+1}") as g:
            g.text(x4, ry - 2, 60, f"0{i+1}", size=28, font=SERIF, weight="bold",
                   color=BLUE if i == 0 else MUTED, leading=0.9)
            g.icon(f"tabler-outline/{icon}", x4 + 2, ry + 46, 26, fill=INK, stroke_width=1.8)
            g.text(x4 + 40, ry + 8, 220, name, size=23, color=INK, weight="bold",
                   box_h=44, valign="middle")
            g.text(c_search, ry + 10, 280, search, size=17, color=MUTED, leading=1.45)
            g.text(c_mentor, ry + 2, 200, mentor, size=17, color=INK, leading=1.45)
            g.rect(c_mentor - 14, ry + 2, 3, 42, fill=BLUE)
            g.line(PAGE_X, ry + row_h - 12, 760, ry + row_h - 12, stroke=HAIR, stroke_width=1)

    footer(s, 3, "数据来源：README「三大支柱」与「设计哲学」；每一根支柱都落到具体文件与脚本。")
    s.save(OUT / "03_positioning.svg")
