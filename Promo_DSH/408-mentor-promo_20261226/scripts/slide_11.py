from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, OCHRE, RED, SANS, SERIF,
    TEAL, WHITE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)

    with s.group("subjects-copy") as g:
        kicker(g, "10 / FOUR SUBJECTS")
        g.text(72, 96, 960, "四科，四套讲法。", size=48, font=SERIF,
               weight="bold", color=INK)
        g.text(72, 160, 1100,
               "数据结构给 C 代码，计组给 ASCII 结构图，操作系统给状态机，网络给协议流程。",
               size=18, font=SANS, color=INK_SOFT)

    with s.group("subjects-grid") as g:
        g.line(630, 200, 630, 660, stroke=HAIR, width=0.8)
        g.line(72, 430, 1208, 430, stroke=HAIR, width=0.8)

        cells = [
            {
                "abbr": "DS", "name": "数据结构", "color": BLUE,
                "x": 72, "y": 208, "method": "C 代码 + 复杂度对比",
                "code": "while (l <= r) {\n  int m = (l + r) / 2;\n  if (a[m] == x) return m;",
                "caption": "讲执行过程，不只讲定义",
            },
            {
                "abbr": "CO", "name": "计算机组成原理", "color": RED,
                "x": 660, "y": 208, "method": "ASCII 结构图 + 数据通路",
                "code": "CPU --VA--> MMU --PA--> 主存\n              |\n           TLB / 页表",
                "caption": "推演信号流动，不只背结构",
            },
            {
                "abbr": "OS", "name": "操作系统", "color": TEAL,
                "x": 72, "y": 448, "method": "状态机 + PV 操作推演",
                "code": "运行 --时间片--> 就绪\n  ^                |\n  +--- 被调度 -----+",
                "caption": "推演状态转换，不只背定义",
            },
            {
                "abbr": "NET", "name": "计算机网络", "color": OCHRE,
                "x": 660, "y": 448, "method": "协议流程 + 报文格式",
                "code": "SYN ------>\n      <------ SYN + ACK\nACK ------>",
                "caption": "逐层推演，不只记端口",
            },
        ]

        for cell in cells:
            x, y, color = cell["x"], cell["y"], cell["color"]
            g.text(x, y, 80, cell["abbr"], size=38, font=SERIF, color=color,
                   weight="bold")
            g.text(x + 86, y + 16, 200, cell["name"], size=15, font=SANS,
                   color=INK_SOFT)
            g.text(x, y + 46, 520, cell["method"], size=18, font=SANS, color=INK)

            g.rect(x, y + 74, 540 if x == 72 else 548, 112, fill=WHITE,
                   stroke=HAIR, stroke_width=0.8)
            g.rect(x, y + 74, 4, 112, fill=color)
            g.text(x + 16, y + 88, 512, cell["code"], size=18, font=MONO,
                   color=INK, leading=1.45)
            g.text(x, y + 198, 540, cell["caption"], size=16, font=SANS,
                   color=MUTED)

    footer(s, 11)
    s.save(project / "svg_output" / "11_subjects.svg")
