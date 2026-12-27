"""P02 — The problem: 408 is four bricks that borrow from each other."""
from deck_common import *

SUBJECTS = ["DS", "CO", "OS", "NET"]
FULL = {"DS": "数据结构", "CO": "计算机组成原理", "OS": "操作系统", "NET": "计算机网络"}
LINKS = [
    (0, 1, "存储结构 × 寻址方式"),
    (1, 2, "Cache × 虚拟内存"),
    (2, 3, "进程 × 协议栈"),
    (0, 2, "算法 × 调度"),
]


def build():
    s = new_slide()

    with s.group("p02-head") as g:
        head(s, g, "01", "PROBLEM · 问题",
             "四本砖头，还互相勾连",
             "408 考的不是四门孤立科目 —— 一个知识点横跨两三科，单科讲不透，跨科靠自学。")

    # ---------- four subject columns as tall type-led panels ----------
    col_w, gap = 196, 16
    x0 = PAGE_X
    with s.group("p02-cols") as g:
        for i, k in enumerate(SUBJECTS):
            x = x0 + i * (col_w + gap)
            g.text(x, 220, col_w + 60, k, size=118, font=SERIF, weight="bold", color=SUBJ[k],
                   leading=0.86)
            g.text(x, 356, col_w, FULL[k], size=21, color=INK, weight="bold", leading=1.15)
            g.text(x, 384, col_w, "一门统考科目", size=16, color=MUTED)
            g.rect(x, 412, col_w, 3, fill=INK)

    # ---------- links: a printed ledger of cross-subject pairs ----------
    with s.group("p02-links") as g:
        hy = 434
        g.line(PAGE_X, hy, PAGE_R, hy, stroke=INK, stroke_width=1.5)
        heads = [(PAGE_X, "跨科对", 120), (216, "知识牵连", 330), (600, "涉及科目", 560)]
        for x, txt, w in heads:
            g.text(x, hy + 8, w, txt, size=13, color=BLUE, weight="bold", font=MONO,
                   letter_spacing=1.8)
        g.rect(PAGE_X, hy + 32, PAGE_R - PAGE_X, 16, fill=BG)
        for i, (a, b, label) in enumerate(LINKS):
            y = hy + 52 + i * 27
            g.circle(PAGE_X + 8, y + 13, 7, fill=SUBJ[SUBJECTS[a]])
            g.text(PAGE_X + 20, y + 1, 56, SUBJECTS[a], size=17, color=INK, weight="bold")
            g.text(PAGE_X + 58, y + 4, 26, "×", size=14, color=MUTED)
            g.circle(PAGE_X + 96, y + 13, 7, fill=SUBJ[SUBJECTS[b]])
            g.text(PAGE_X + 108, y + 1, 56, SUBJECTS[b], size=17, color=INK, weight="bold")
            g.text(216, y + 1, 360, label, size=19, color=INK, weight="bold")
            g.text(600, y + 2, 560, FULL[SUBJECTS[a]] + "  ↔  " + FULL[SUBJECTS[b]], size=16,
                   color=INK2)
            g.line(PAGE_X, y + 26, PAGE_R, y + 26, stroke=HAIR, stroke_width=1)

    with s.group("p02-takeaway") as g:
        # ink band anchoring the bottom
        g.rect(PAGE_X, 616, PAGE_W, 40, fill=INK)
        g.text(PAGE_X + 20, 616, PAGE_W - 40, "", size=18, box_h=40, valign="middle", spans=[
            ("刷题能查漏；但「为什么错、牵连哪一科、下次怎么避开」—— ", {"fill": "#EDEAE3"}),
            ("408-mentor 补的正是这三件事。", {"fill": WHITE, "weight": "bold"}),
        ])

    page_num(s, 2)
    s.save(OUT / "02_problem.svg")
