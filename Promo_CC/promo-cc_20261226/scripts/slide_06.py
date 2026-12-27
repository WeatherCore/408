"""P06 — Progressive answer structure: five always-on layers, three on demand."""
from deck_common import *

ALWAYS = [
    ("target", "一句话直觉", "生活类比，一句话抓住本质"),
    ("book", "原理深讲", "核心概念与机制，按水平调深度"),
    ("alert-triangle", "易错辨析", "考试里学生最常踩的坑"),
    ("list-check", "考点定位", "考纲位置 · 考查频率 · 命题角度"),
    ("pencil", "来道题试试", "真题优先，四选项逐一解析"),
]
ON_DEMAND = [
    ("microscope", "细节展开", "底层 / 源码级 / 硬件级"),
    ("code", "代码 · 图示", "DS 出 C 代码，CO 出 ASCII 图"),
]


def build():
    s = new_slide()

    with s.group("p06-head") as g:
        head(s, g, "05", "TEACHING · 回答结构", "一次不灌完，分层给",
             "每一轮回答都是「必出五层」加「追问才出三层」—— 尊重你的认知节奏。")

    # ---------- left: five always-on layers as a numbered editorial ladder ----------
    lx = PAGE_X
    y0 = 206
    with s.group("p06-always") as g:
        g.text(lx, y0, 400, "必出 · 每轮都在", size=13, color=BLUE, weight="bold", font=MONO,
               letter_spacing=1.8)
        g.line(lx, y0 + 24, 700, y0 + 24, stroke=INK, stroke_width=1.5)
        row_h = 80
        for i, (icon, title, desc) in enumerate(ALWAYS):
            ry = y0 + 44 + i * row_h
            # numbered tick + title + desc
            g.text(lx, ry - 4, 50, f"{i+1:02d}", size=22, font=SERIF, weight="bold",
                   color=BLUE, leading=1.0)
            g.icon(f"tabler-outline/{icon}", lx + 44, ry + 4, 28, fill=INK, stroke_width=1.8)
            g.text(lx + 86, ry - 2, 220, title, size=22, color=INK, weight="bold")
            g.text(lx + 300, ry + 2, 300, desc, size=16, color=INK2, leading=1.45)
            if i < len(ALWAYS) - 1:
                g.line(lx, ry + 62, 700, ry + 62, stroke=HAIR, stroke_width=1)

    # ---------- right: on-demand in a dashed column ----------
    rx = 740
    rw = PAGE_R - rx
    with s.group("p06-demand") as g:
        g.text(rx, y0, rw, "追问才出 · 不抢戏", size=13, color=INK2, weight="bold", font=MONO,
               letter_spacing=1.8)
        for i, (icon, title, desc) in enumerate(ON_DEMAND):
            ry = y0 + 44 + i * 126
            g.rect(rx, ry, rw, 100, fill=PAPER, stroke=HAIR2, stroke_width=1, dash=(7, 5))
            g.icon(f"tabler-outline/{icon}", rx + 18, ry + 14, 26, fill=INK2, stroke_width=1.8)
            g.text(rx + 54, ry + 12, rw - 60, title, size=20, color=INK, weight="bold")
            g.text(rx + 18, ry + 54, rw - 36, desc, size=17, color=INK2, leading=1.45)
        g.text(rx, y0 + 44 + 2 * 126 + 16, rw, "模板是骨架不是枷锁 —— 形式服务于教学效果。", size=16,
               color=INK2, leading=1.45)

    # ---------- bottom: answer order chips ----------
    with s.group("p06-skeleton") as g:
        by = 630
        g.text(PAGE_X, by - 8, 190, "实际回答顺序", size=14, color=INK, weight="bold",
               letter_spacing=1, box_h=40, valign="middle")
        chips = ["直觉", "原理", "易错", "考点", "出题"]
        cw, cgap = 118, 14
        gx = PAGE_X + 168
        for i, chip in enumerate(chips):
            x = gx + i * (cw + cgap)
            hot = i in (0, 4)
            g.rect(x, by - 8, cw, 40, fill=BLUE if hot else PAPER, stroke=BLUE if hot else HAIR2,
                   stroke_width=1)
            g.text(x, by + 6, cw, chip, size=18, color=WHITE if hot else INK, weight="bold",
                   align="center", box_h=26, valign="middle")
            if i < len(chips) - 1:
                g.icon("tabler-outline/arrow-right", x + cw + 1, by - 2, 14, fill=MUTED,
                       stroke_width=2)
        g.text(gx + 5 * (cw + cgap) + 16, by - 8, 340, "骨架固定 → 细节按追问展开", size=17,
               color=INK2, box_h=40, valign="middle")

    page_num(s, 6)
    s.save(OUT / "06_answer_structure.svg")
