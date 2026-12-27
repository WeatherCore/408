from deck_common import (
    BLUE, HAIR, INK, INK_SOFT, MONO, MUTED, RED, SANS, SERIF, WHITE,
    SERIF_BOLD, SERIF_QUOTE, footer, kicker, new_slide, paper_margin,
)


def build(project):
    s = new_slide()
    paper_margin(s)
    shadow = s.drop_shadow(dx=0, dy=10, blur=24, opacity=0.10)

    with s.group("proof-copy") as g:
        kicker(g, "11 / THE PROOF")
        g.text(72, 96, 720, "可验证的工程，\n不是一句「我测过」。", size=48,
               font=SERIF, weight="bold", color=INK, leading=1.32)
        g.text(64, 228, 520, "31/31", size=150, font=SERIF_BOLD, color=RED,
               weight="bold", letter_spacing=-2)
        g.text(72, 404, 500, "项冒烟测试全部通过", size=22, font=SANS,
               color=INK)
        g.text(72, 458, 540,
               "画像 / 弱项 / 并发 / 索引 / 裁剪 / 检索 / 同义扩展",
               size=16, font=SANS, color=INK_SOFT, leading=1.6)
        g.text(72, 590, 520, "不是「应该能跑」。是每一项都有输出。", size=22,
               font=SERIF_QUOTE, color=RED, italic=True)

    with s.group("proof-code") as g:
        g.rect(660, 120, 548, 250, fill=WHITE, stroke=HAIR, stroke_width=0.8,
               filter=shadow)
        g.rect(660, 120, 4, 250, fill=RED)
        g.text(684, 136, 500, "smoke-test.js / 真实输出（节选）", size=14,
               font=MONO, color=RED, letter_spacing=0.5, weight="bold")
        g.text(
            684,
            168,
            500,
            size=18,
            font=MONO,
            color=INK,
            leading=1.45,
            spans=[
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": init 创建 review 等级画像\n", {}),
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": --correct True 被拒绝并报错\n", {}),
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": 5 条并发 update-question 全部成功\n", {}),
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": 并发写入的 5 条记录全部落盘\n", {}),
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": questionLog 超限归档（2000 + 51）\n", {}),
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": clip 覆盖率 ≥ 99%（实际 798/799）\n", {}),
                ("PASS", {"fill": BLUE, "weight": "bold"}),
                (": --syn 同义扩展扩大召回（快排 1 → 13 条）", {}),
            ],
        )

        proofs = [
            ("680", "17 × 40 个选择题答案，逐题视觉核验"),
            ("111", "个综合题答案页码预定位"),
            ("99.87%", "单题裁剪覆盖（798 / 799）"),
        ]
        for i, (value, label) in enumerate(proofs):
            y = 404 + i * 66
            g.line(660, y - 10, 1208, y - 10, stroke=HAIR, width=0.8)
            g.text(660, y, 190, value, size=29, font=SERIF, color=INK,
                   weight="bold")
            g.text(860, y + 8, 348, label, size=16, font=SANS, color=INK_SOFT)

    footer(s, 12)
    s.save(project / "svg_output" / "12_proof.svg")
