"""P09 — Cross-subject graph: a printed matrix of subject pairs, plus the extension link."""
from deck_common import *

PAIRS = [
    ("DS", "CO", "存储结构 ↔ 寻址方式", "链表 / 数组 的内存布局决定寻址计算"),
    ("CO", "OS", "Cache · TLB · 虚拟内存", "硬件翻译 + 软件页表，同一套机制"),
    ("OS", "NET", "进程调度 ↔ 协议栈", "阻塞 / 就绪 ↔ 发送 / 接收缓冲"),
    ("DS", "OS", "算法 ↔ 调度", "优先级队列就是堆"),
    ("CO", "NET", "二进制 ↔ 子网划分", "掩码计算本质是按位运算"),
]
HUBS = ["虚拟内存 × Cache × TLB", "页面置换 × 地址翻译", "进程同步 × I/O 中断",
        "流水线 × 指令周期", "TCP 拥塞 × 滑动窗口", "磁盘调度 × 文件系统", "内存管理 × 分段分页"]


def build():
    s = new_slide()

    with s.group("p09-head") as g:
        head(s, g, "08", "CONNECTION · 跨科图谱", "讲一科时，顺手把另一科牵出来",
             "25+ 个跨科联结点写进图谱 —— 冲刺模式还会主动出「七大联结点」综合大题。")

    # ---------- left: pair matrix ----------
    mx0, mw = PAGE_X, 712
    with s.group("p09-matrix") as g:
        g.line(mx0, 200, mx0 + mw, 200, stroke=INK, stroke_width=1.5)
        for x, h in [(mx0, "跨度"), (mx0 + 170, "联结点"), (mx0 + 470, "为什么连在一起")]:
            g.text(x, 208, 300, h, size=12, color=BLUE, weight="bold", font=MONO,
                   letter_spacing=1.8)
        for i, (a, b, name, why) in enumerate(PAIRS):
            y = 240 + i * 72
            # two dots joined by a hairline — the "span" glyph
            g.circle(mx0 + 10, y + 22, 9, fill=SUBJ[a])
            g.line(mx0 + 20, y + 22, mx0 + 62, y + 22, stroke=INK, stroke_width=1.4)
            g.circle(mx0 + 72, y + 22, 9, fill=SUBJ[b])
            g.text(mx0 + 90, y + 12, 200, f"{a} × {b}", size=17, color=INK, weight="bold", font=MONO)
            g.text(mx0 + 170, y + 10, 300, name, size=19, color=INK, weight="bold")
            g.text(mx0 + 470, y + 12, 240, why, size=16, color=INK2, leading=1.4)
            g.line(mx0, y + 60, mx0 + mw, y + 60, stroke=HAIR, stroke_width=1)

    # ---------- right: the extension link mock ----------
    rx, rw = 812, PAGE_R - 812
    with s.group("p09-link") as g:
        g.text(rx, 200, rw, "回答末尾的「拓展链接」", size=12, color=BLUE, weight="bold", font=MONO,
               letter_spacing=1.8)
        g.rect(rx, 224, rw, 150, fill=WHITE, stroke=HAIR2, stroke_width=1)
        g.rect(rx, 232, 4, 150, fill=RED)
        g.icon("tabler-outline/link", rx + 20, 248, 22, fill=RED, stroke_width=2)
        g.text(rx + 50, 246, rw - 60, "这也涉及 计算机组成原理", size=16, color=RED_D, weight="bold")
        g.text(rx + 20, 284, rw - 36, "存储系统 · TLB 快表", size=21, color=INK, weight="bold")
        g.text(rx + 20, 320, rw - 36, "想了解 TLB 在硬件层面如何加速？", size=15, color=INK2)
        g.text(rx + 20, 344, rw - 36, "可以追问！", size=15, color=INK2)

        g.text(rx, 404, rw, "冲刺模式 · 七大联结点", size=12, color=BLUE, weight="bold",
               font=MONO, letter_spacing=1.8)
        for i, h in enumerate(HUBS):
            yy = 430 + i * 26
            g.text(rx, yy, 26, f"{i+1}", size=14, color=MUTED, weight="bold", font=MONO)
            g.text(rx + 22, yy - 1, rw - 22, h, size=16, color=INK2)
            g.line(rx, yy + 19, PAGE_R, yy + 19, stroke=HAIR, stroke_width=1)

    footer(s, 9, "策略：主科详讲 + 关联科拓展链接 —— 不灌水，也不放过那道跨科大题。")
    s.save(OUT / "09_cross_subject.svg")
