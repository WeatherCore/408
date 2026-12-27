"""P07 — Three signals: one ledger row per signal, priority shown as ink intensity."""
from deck_common import *

SIGNALS = [
    dict(num="01", name="用户自声明", pri="最高优先级", scope="设定 / 覆盖水平标签",
         body="「第一次接触」→ 初学　「学过但忘了」→ 复习　「考前冲刺」→ 冲刺",
         out="写入 profile.json · level", fill=BLUE, label=WHITE, text_on=WHITE),
    dict(num="02", name="问题措辞推断", pri="中优先级", scope="温和修正水平标签",
         body="自报初学但措辞专业 → 温和上调；反之亦然，不粗暴推翻自声明。",
         out="写入 levelHistory 审计轨迹", fill=INK, label=WHITE, text_on=WHITE),
    dict(num="03", name="做题表现", pri="局部 · 不改标签", scope="当前知识点闭环内即时调节",
         body="连错同一知识点 2 题 → 换讲法、降深度、降题难度。",
         out="不写标签，只做局部调节", fill=RED, label=WHITE, text_on=WHITE),
]

COL = [PAGE_X, PAGE_X + 88, PAGE_X + 300, PAGE_X + 700]
HEADERS = ["信号", "名称", "作用域", "它写什么"]


def build():
    s = new_slide()

    with s.group("p07-head") as g:
        head(s, g, "06", "ADAPTIVE · 三信号分层", "三条信号，各管各的事",
             "不是「错一题就重新定义你」—— 每条信号有明确的作用域和优先级。")

    with s.group("p07-table") as g:
        # column headers
        g.line(PAGE_X, 200, PAGE_R, 200, stroke=INK, stroke_width=1.5)
        for x, h in zip(COL, HEADERS):
            g.text(x, 208, 300, h, size=12, color=BLUE, weight="bold", font=MONO,
                   letter_spacing=1.8)

        for i, c in enumerate(SIGNALS):
            y = 240 + i * 124
            # colour key bar spanning the row
            g.rect(PAGE_X, y, 10, 104, fill=c["fill"])
            g.text(COL[0] + 18, y + 2, 60, c["num"], size=36, font=SERIF, weight="bold",
                   color=c["fill"], leading=0.9)
            # name + priority pill
            g.text(COL[1], y, 210, c["name"], size=23, color=INK, weight="bold")
            g.rect(COL[1], y + 38, 190, 26, fill=RED_D if c["fill"] == RED else c["fill"])
            g.text(COL[1], y + 38, 190, c["pri"], size=13, color=c["label"], weight="bold",
                   align="center", box_h=26, valign="middle")
            g.text(COL[1], y + 74, 240, c["out"], size=16, color=INK2)
            # scope
            g.text(COL[2], y, 380, c["scope"], size=19, color=INK, weight="bold")
            g.text(COL[2], y + 34, 400, c["body"], size=17, color=INK2, leading=1.5)
            if i < len(SIGNALS) - 1:
                g.line(PAGE_X, y + 116, PAGE_R, y + 116, stroke=HAIR, stroke_width=1)

    with s.group("p07-takeaway") as g:
        g.rect(PAGE_X, 640, PAGE_W, 40, fill=INK)
        g.text(PAGE_X + 18, 640, PAGE_W - 36, "", size=17, box_h=40, valign="middle", spans=[
            ("真实老师：不会因一道题重新定义学生，", {"fill": "#EDEAE3"}),
            ("但会因一道错题换一种讲法。", {"fill": WHITE, "weight": "bold"}),
        ])

    page_num(s, 7)
    s.save(OUT / "07_three_signals.svg")
