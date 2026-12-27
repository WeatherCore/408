"""P11 — Not a prompt pack: numbers you can re-run, plus a terminal ledger."""
from deck_common import *

STATS = [
    ("799", "道真题", "17 年 · 每年 47 题", "680 选择 + 119 综合"),
    ("1947", "个倒排词条", "知识点 → 年份 · 题号", "支持 --syn 同义扩展"),
    ("680", "个官方答案", "17 年 × 40 题", "答案页逐题视觉核验"),
    ("5", "个工作脚本", "Node + Python", "含冒烟测试 · 部署同步"),
]
CMDS = [
    ("exam-pdf-loader.js stats", "799 题 · 47 题/年 · 四科分布"),
    ("exam-pdf-loader.js search --syn 快排", "命中 2012 年第 10 题"),
    ("profile-manager.js read", "当前目录的学习画像 JSON"),
    ("question_clip.py shot 2012 10", "单题裁剪 PNG，不泄露邻题"),
]
GATES = [
    ("circle-check", "冒烟测试", "5 路并发写入"),
    ("shield-check", "防污染", "--correct 严格校验"),
    ("list-check", "裁剪嵌套", "裁剪框覆盖 ≥ 99%"),
    ("certificate", "答案核验", "17 年官方答案逐题读图"),
]


def build():
    s = new_slide()

    with s.group("p11-head") as g:
        head(s, g, "10", "ENGINEERING · 可验证的工程", "它不是提示词包，每个数字都能跑出来",
             "索引、答案、画像全部是结构化数据 —— 运行仓库里的命令就能复现页面上的每一项。")

    # ---------- four numbers on a single baseline ----------
    col_w = PAGE_W / 4
    with s.group("p11-stats") as g:
        g.line(PAGE_X, 200, PAGE_R, 200, stroke=INK, stroke_width=1.5)
        for i, (num, unit, line1, line2) in enumerate(STATS):
            x = PAGE_X + i * col_w
            if i:
                g.line(x - 14, 214, x - 14, 370, stroke=HAIR, stroke_width=1)
            g.text(x, 208, col_w, num, size=76, font=SERIF, weight="bold", color=INK, leading=0.86)
            g.text(x + 4, 300, col_w - 10, unit, size=20, color=BLUE, weight="bold")
            g.text(x + 4, 332, col_w - 12, line1, size=17, color=INK)
            g.text(x + 4, 358, col_w - 12, line2, size=17, color=INK2)

    # ---------- terminal block on ink ----------
    with s.group("p11-cmds") as g:
        tx, ty, tw, th = PAGE_X, 408, 790, 200
        g.rect(tx, ty, tw, th, fill=INK)
        g.rect(tx, ty, tw, 32, fill="#242220")
        g.text(tx + 14, ty, 400, "408-mentor / scripts", size=13, color="#B9B4AA", font=MONO,
               box_h=32, valign="middle")
        for i, (cmd, out) in enumerate(CMDS):
            y = ty + 42 + i * 38
            g.text(tx + 18, y, 14, "$", size=17, color="#7ED7A5", weight="bold", font=MONO)
            g.text(tx + 38, y, 420, cmd, size=16, color=WHITE, font=MONO)
            g.text(tx + 486, y, 300, out, size=16, color="#B5B0A7", font=MONO)

    # ---------- gates ledger ----------
    rx, rw = 886, PAGE_R - 886
    with s.group("p11-gates") as g:
        g.text(rx, 408, rw, "质量闸门", size=12, color=BLUE, weight="bold", font=MONO,
               letter_spacing=1.8)
        for i, (icon, name, text) in enumerate(GATES):
            y = 438 + i * 44
            g.icon(f"tabler-outline/{icon}", rx, y + 4, 18, fill=RED, stroke_width=2)
            g.text(rx + 26, y, rw - 26, name, size=16, color=INK, weight="bold", leading=1.2)
            g.text(rx + 26, y + 20, rw - 26, text, size=15, color=INK2, leading=1.3)
            g.line(rx, y + 40, PAGE_R, y + 40, stroke=HAIR, stroke_width=1)

    footer(s, 11, "本页所有数字均可在仓库中复现；裁剪框覆盖率与核验口径见 README。")
    s.save(OUT / "11_engineering.svg")
