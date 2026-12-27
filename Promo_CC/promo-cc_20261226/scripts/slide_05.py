"""P05 — The question loop: search → clip → answer → correction (with a real clip)."""
from deck_common import *

BLUE_M = "#B8C1F7"

STEPS = [
    ("01", "知识点讲完", "该出题检验了"),
    ("02", "倒排索引检索", "知识点 → 年份 + 题号，--syn 扩展同义词"),
    ("03", "命中真题", "展示年份 + 题号 + 题型元信息"),
    ("04", "单题裁剪", "question_clip 只裁这一题，公式图表原貌"),
]
CORRECTION = ["鼓励", "指出错因", "重讲推理", "变式题", "易错汇总"]


def build():
    s = new_slide()

    with s.group("p05-head") as g:
        head(s, g, "04", "FLAGSHIP · 出题闭环", "讲完一个点，就从真题里挑一道",
             "不是随机编题 —— 优先命中 17 年真题，裁剪为单题图，答错走四步纠错。")

    # ---------- left: four steps as a vertical numbered list ----------
    with s.group("p05-chain") as g:
        for i, (num, title, desc) in enumerate(STEPS):
            y = 196 + i * 86
            g.text(PAGE_X, y, 70, num, size=34, font=SERIF, weight="bold",
                   color=BLUE if i in (1, 2, 3) else MUTED, leading=0.9)
            g.text(PAGE_X + 62, y + 2, 300, title, size=21, color=INK, weight="bold")
            g.text(PAGE_X + 62, y + 36, 440, desc, size=17, color=INK2, leading=1.4)
            if i < 3:
                g.line(PAGE_X + 34, y + 50, PAGE_X + 34, y + 76, stroke=BLUE_M, stroke_width=2)

    # ---------- right: real clip of 2012 Q10 ----------
    with s.group("p05-clip") as g:
        cx, cw = 640, 540
        g.text(cx, 206, cw, "命中示例：search --syn 快排", size=14, color=BLUE, weight="bold",
               font=MONO, letter_spacing=1.6)
        g.rect(cx, 232, cw, 32, fill=INK)
        g.text(cx + 14, 232, cw - 28, "", size=15, color=WHITE, font=MONO, box_h=32,
               valign="middle", spans=[
                   ("2012 年 · 第 10 题", {"fill": WHITE, "weight": "bold"}),
                   ("　数据结构 · 排序　TOPIC 一趟排序", {"fill": "#C9C6BF"}),
               ])
        h = shot(s, g, cx, 264, cw, "2012_Q10.png")
        g.text(cx, 268 + h, cw, "question_clip 只裁这一题 —— 邻题不剧透，公式图表保留原貌。",
               size=16, color=INK2)
        # the fallback path: no match -> self-authored question
        ny = 418
        g.rect(cx, ny, cw, 84, fill=PAPER, stroke=HAIR2, stroke_width=1, dash=(6, 5))
        g.text(cx + 18, ny + 12, 260, "无匹配 · 匹配质量差", size=16, color=INK, weight="bold")
        g.text(cx + 18, ny + 42, cw - 36, "Skill 自出题补位：琐碎知识点、未考过的角度。", size=16,
               color=INK2)
        g.text(cx, ny + 104, cw, "近 6 年（2020–2025）优先，老题补位；官方解析确认后再懒提取。",
               size=16, color=INK2)

    # ---------- correction ribbon ----------
    with s.group("p05-correction") as g:
        y = 592
        g.text(PAGE_X, y - 8, 500, "答错后 · 纠错四步 + 易错汇总", size=14, color=INK, weight="bold",
               letter_spacing=1)
        cw = (PAGE_W - 4 * 12) / 5
        for i, label in enumerate(CORRECTION):
            x = PAGE_X + i * (cw + 12)
            last = i == len(CORRECTION) - 1
            g.rect(x, y + 26, cw, 34, fill=RED_D if last else PAPER, stroke=RED_D if last else INK,
                   stroke_width=1)
            g.text(x, y + 36, cw, label, size=17, color=WHITE if last else INK, weight="bold",
                   align="center", box_h=26, valign="middle")

    footer(s, 5, "连错同一知识点 2 题 → 换讲法 + 降深度 + 降题难度，只在当前知识点闭环内生效。")
    s.save(OUT / "05_question_loop.svg")
