from deck_common import (
    BLUE, HAIR, HAIR_DARK, INK, INK_SOFT, MONO, MUTED, OCHRE, RED, SANS,
    SERIF, TEAL, WHITE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)

    with s.group("map-copy") as g:
        kicker(g, "09 / THE MAP")
        g.text(72, 96, 960, "四科不是四本孤岛。", size=48, font=SERIF,
               weight="bold", color=INK)
        g.text(72, 160, 1050,
               "25+ 联结点，7 个综合题高发套路；讲完主科，它会递给你一条具体的追问路径。",
               size=18, font=SANS, color=INK_SOFT)

    with s.group("map") as g:
        # Edges first, then the bridge, nodes, and numbered hub markers.
        g.line(425, 275, 540, 380, stroke=HAIR_DARK, width=1.4)
        g.line(335, 275, 220, 380, stroke=HAIR_DARK, width=1.4)
        for y1, y2 in [(297, 402), (418, 452), (478, 523)]:
            g.line(380, y1, 380, y2, stroke=HAIR_DARK, width=1.4)
        for x1, x2 in [(237, 287), (313, 367), (393, 442), (468, 523)]:
            g.line(x1, 410, x2, 410, stroke=HAIR_DARK, width=1.4)
        g.line(220, 440, 335, 545, stroke=HAIR_DARK, width=1.4)
        g.circle(380, 410, 8, fill=WHITE, stroke=HAIR, stroke_width=1.0)

        nodes = [
            ("DS", "数据结构", 380, 245, BLUE),
            ("CO", "计算机组成原理", 575, 410, RED),
            ("OS", "操作系统", 185, 410, TEAL),
            ("NET", "计算机网络", 380, 575, OCHRE),
        ]
        for abbr, name, cx, cy, color in nodes:
            g.circle(cx, cy, 52, fill=WHITE, stroke=color, stroke_width=2.4)
            g.text(cx, cy - 30, 84, abbr, size=30, font=SERIF, color=color,
                   align="center", weight="bold")
            g.text(cx, cy + 8, 100, name, size=13.5, font=SANS,
                   color=INK_SOFT, align="center")

        markers = [
            ("01", 482, 327),
            ("02", 292, 315),
            ("03", 255, 350),
            ("04", 380, 465),
            ("05", 300, 410),
            ("06", 455, 410),
            ("07", 277, 493),
        ]
        for label, x, y in markers:
            g.circle(x, y, 13, fill=RED, stroke=WHITE, stroke_width=1.5)
            g.text(x, y - 10, 24, label, size=15, font=MONO, color=WHITE,
                   align="center", weight="bold")

        g.line(660, 220, 660, 600, stroke=HAIR, width=0.8)

    with s.group("map-list") as g:
        hubs = [
            ("01", "指令流水线 + 数据依赖图", "DS × CO"),
            ("02", "进程调度 + 优先级队列", "OS × DS"),
            ("03", "文件系统 + B+ 树", "OS × DS"),
            ("04", "路由协议 + 图算法", "NET × DS"),
            ("05", "虚拟内存 + Cache + TLB", "OS × CO"),
            ("06", "I/O 管理 + 中断 + DMA", "OS × CO"),
            ("07", "TCP 拥塞控制 + 滑动窗口", "NET × OS"),
        ]
        for i, (num, title, pair) in enumerate(hubs):
            y = 202 + i * 54
            g.text(700, y + 2, 34, num, size=15, font=MONO, color=RED,
                   weight="bold")
            g.text(742, y - 4, 466, title, size=19, font=SERIF,
                   weight="bold", color=INK)
            g.text(742, y + 24, 466, pair, size=17, font=MONO, color=MUTED,
                   letter_spacing=0.4)

        g.text(700, 596, 508, "冲刺模式命中联结点 → 主动推荐跨科综合题",
               size=17, font=SANS, color=RED, italic=True)

    footer(s, 10)
    s.save(project / "svg_output" / "10_map.svg")
