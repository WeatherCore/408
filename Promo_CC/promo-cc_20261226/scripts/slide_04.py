"""P04 — Flagship: 17 years of real questions in one index (dot matrix + subject bars)."""
from deck_common import *

YEARS = list(range(2025, 2008, -1))  # newest first
DIST = [("DS", 218, "数据结构"), ("CO", 218, "计组"), ("OS", 209, "操作系统"), ("NET", 154, "计网")]


def build():
    s = new_slide()

    with s.group("p04-head") as g:
        head(s, g, "03", "FLAGSHIP · 真题驱动", "17 年真题，全部装进一张索引表",
             "2009–2025 每一道真题都被标上科目、章节与知识点 —— 讲完一个点，从这里挑真题。")

    # ---------- left: big number + subject distribution ----------
    with s.group("p04-kpi") as g:
        g.text(PAGE_X - 4, 190, 360, "799", size=100, font=SERIF, weight="bold", color=INK,
               leading=0.86)
        g.text(PAGE_X + 6, 304, 300, "", spans=[
            ("道真题", {"size": 24, "weight": "bold", "fill": INK}),
            ("　17 年 · 每年 47 题", {"size": 18, "fill": INK2}),
        ])
        g.line(PAGE_X, 364, 560, 364, stroke=INK, stroke_width=1.5)

        g.text(PAGE_X, 378, 300, "四科分布", size=13, color=BLUE, weight="bold", font=MONO,
               letter_spacing=1.8)
        bx, bar_w, maxv = PAGE_X + 62, 300, 218
        for i, (k, v, name) in enumerate(DIST):
            yy = 408 + i * 42
            g.text(PAGE_X, yy - 2, 50, k, size=18, color=INK, weight="bold", font=MONO)
            g.rect(bx, yy, bar_w, 24, fill="#E4DED3")
            g.rect(bx, yy, bar_w * v / maxv, 24, fill=SUBJ[k])
            g.text(bx + bar_w * v / maxv + 12, yy - 2, 70, str(v), size=22, color=INK,
                   weight="bold", font=SERIF)
            g.text(560, yy + 2, 120, name, size=14, color=INK2)

        g.line(PAGE_X, 584, 680, 584, stroke=HAIR, stroke_width=1)
        g.text(PAGE_X, 594, 640, "选择题 680　·　综合题 119　·　每题附单题裁剪框", size=17,
               color=INK2)

    # ---------- right: the 17 × 47 dot matrix ----------
    with s.group("p04-matrix") as g:
        gx0, gy0 = 706, 212
        g.text(gx0, gy0 - 16, 500, "年份 × 题号矩阵 · 每点一题", size=14, color=RED_D, weight="bold",
               font=MONO, letter_spacing=1.8)
        pitch_x, pitch_y = 94, 97
        for i, y in enumerate(YEARS):
            col, row = i % 5, i // 5
            x = gx0 + col * pitch_x
            yv = gy0 + row * pitch_y
            g.text(x, yv, 86, str(y), size=19, color=INK, weight="bold", font=MONO, leading=1.0)
            # 47 questions: DS 1-11, CO 12-22, OS 23-32, NET 33-40, comprehensive 41-47
            for q in range(47):
                tc, tr = q % 12, q // 12
                tx = x + tc * 6.6
                ty = yv + 28 + tr * 9.5
                if q >= 40:
                    g.rect(tx, ty, 4.6, 4.6, fill="none", stroke=INK, stroke_width=1.1)
                else:
                    k = "DS" if q < 11 else "CO" if q < 22 else "OS" if q < 32 else "NET"
                    g.rect(tx, ty, 4.6, 4.6, fill=SUBJ[k])
            if y == 2025:
                g.rect(x - 7, yv - 5, 88, 74, fill="none", stroke=INK, stroke_width=1.4)

        # legend
        lx, ly = gx0, 606
        for k, name in [("DS", "数据结构"), ("CO", "计组"), ("OS", "操作系统"), ("NET", "计网")]:
            g.rect(lx, ly + 5, 6, 6, fill=SUBJ[k])
            g.text(lx + 12, ly, 110, name, size=16, color=INK2)
            lx += 100
        g.rect(lx, ly + 5, 6, 6, fill="none", stroke=INK, stroke_width=1)
        g.text(lx + 12, ly, 90, "综合题", size=16, color=INK2)
        g.text(gx0, 632, 500, "按每年 47 题的真实题量排布；细框为 2025 年", size=16, color=INK2)

    footer(s, 4, "全部数字来自 exam-pdf-loader.js stats 的真实输出。")
    s.save(OUT / "04_exam_index.svg")
