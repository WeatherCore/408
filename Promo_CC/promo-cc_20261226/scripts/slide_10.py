"""P10 — Usage: plain chat, optional tags, and the three-step start."""
from deck_common import *

TAGS = [("ds", "数据结构"), ("co", "计组"), ("os", "操作系统"), ("net", "计网")]
SIGS = [("零基础", "「第一次接触」", BLUE), ("复习中", "「学过但忘了」", "#0C7A70"),
        ("冲刺中", "「考点是什么」", RED)]


def build():
    s = new_slide()

    with s.group("p10-head") as g:
        head(s, g, "09", "USAGE · 怎么用", "直接说话，不用记命令",
             "自动识别科目，自动判断水平 —— 科目标签、水平信号都是可选项。")

    lx, lw = PAGE_X, 612

    # ---------- tags row ----------
    with s.group("p10-tags") as g:
        g.text(lx, 206, 300, "可选 · 科目标签", size=12, color=BLUE, weight="bold", font=MONO,
               letter_spacing=1.8)
        for i, (tag, name) in enumerate(TAGS):
            x = lx + i * 148
            g.rect(x, 234, 136, 36, fill=WHITE, stroke=INK, stroke_width=1)
            g.text(x + 10, 234, 70, f"[{tag}]", size=16, color=BLUE, weight="bold", font=MONO,
                   box_h=36, valign="middle")
            g.text(x + 66, 234, 70, name if len(name) <= 3 else "计组", size=16, color=INK,
                   box_h=36, valign="middle")

    # ---------- level signals ----------
    with s.group("p10-signals") as g:
        g.text(lx, 292, 400, "水平信号 · 这样说就行", size=12, color=BLUE, weight="bold",
               font=MONO, letter_spacing=1.8)
        for i, (lvl, phrase, col) in enumerate(SIGS):
            x = lx + i * 200
            g.circle(x + 6, 328, 6, fill=col)
            g.text(x + 20, 316, 160, lvl, size=17, color=INK, weight="bold")
            g.text(x + 20, 342, 180, phrase, size=16, color=INK2)

    # ---------- chat / answer skeleton ----------
    with s.group("p10-chat") as g:
        g.text(lx, 392, 460, "回答结构示例（实际回答更长）", size=12, color=BLUE, weight="bold",
               font=MONO, letter_spacing=1.8)
        # user bubble: ink block right-aligned
        g.rect(lx + 262, 420, 350, 46, fill=INK)
        g.text(lx + 280, 420, 320, "讲一下虚拟内存的工作原理", size=17, color=WHITE, box_h=46,
               valign="middle")
        # mentor reply: white card with the five layers as a compact list
        ry = 480
        g.rect(lx, ry, lw, 168, fill=WHITE, stroke=HAIR2, stroke_width=1)
        g.rect(lx, ry, 4, 168, fill=BLUE)
        g.text(lx + 20, ry + 12, 140, "408-mentor", size=13, color=BLUE, weight="bold", font=MONO)
        rows = [
            ("直觉", "常用的住楼上（内存），不常用的搬到楼下（磁盘）"),
            ("原理", "虚拟地址经 MMU 查页表映射，不在内存即缺页中断"),
            ("易错", "「虚拟内存 = 拿硬盘当内存用」是个常见误解"),
            ("考点", "请求分页 · 页面置换 · 抖动（必考章节）"),
        ]
        yy = ry + 42
        for tag, line in rows:
            g.text(lx + 20, yy, 46, tag, size=15, color=BLUE, weight="bold")
            g.text(lx + 68, yy, lw - 84, line, size=17, color=INK)
            yy += 30

    # ---------- right: three steps ----------
    rx, rw = 736, PAGE_R - 736
    steps = [
        ("01", "安装", "对正在用的 Agent 说「帮我安装这个 skill：」\n再附上仓库地址即可。"),
        ("02", "初始化 PDF 环境", "可选、只做一次：在 scripts/pdfcraft 里跑 setup.bat。\n索引已随仓库提供，开箱即用。"),
        ("03", "直接提问", "不需要命令前缀。首次使用会在当前目录\n自动创建 .408-mentor/profile.json。"),
    ]
    with s.group("p10-steps") as g:
        g.text(rx, 206, rw, "三步开始", size=12, color=BLUE, weight="bold", font=MONO,
               letter_spacing=1.8)
        g.line(rx, 230, PAGE_R, 230, stroke=INK, stroke_width=1.5)
        for i, (num, name, desc) in enumerate(steps):
            y = 252 + i * 132
            g.text(rx, y, 60, num, size=34, font=SERIF, weight="bold", color=BLUE, leading=0.9)
            g.text(rx + 56, y + 2, rw - 60, name, size=21, color=INK, weight="bold")
            g.text(rx + 56, y + 38, rw - 60, desc, size=17, color=INK2, leading=1.5)
            g.line(rx, y + 112, PAGE_R, y + 112, stroke=HAIR, stroke_width=1)

    page_num(s, 10)
    s.save(OUT / "10_usage.svg")
