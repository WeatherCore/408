"""P08 — Persistent learner profile: the JSON document as the hero."""
from deck_common import *

JSON_LINES = [
    '{',
    '  "level": "review",',
    '  "levelHistory": [',
    '    { "from": "beginner", "to": "review",',
    '      "reason": "user_declared" }',
    '  ],',
    '  "weakTopics": [',
    '    { "topic": "页面置换", "rate": 0.33 }',
    '  ],',
    '  "stats": { "OS": 8/11 }',
    '}',
]


def _tokens(line):
    out, i = [], 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            j = line.index('"', i + 1)
            k = j + 1
            while k < len(line) and line[k] in ' \t':
                k += 1
            is_key = k < len(line) and line[k] == ':'
            out.append((line[i:j + 1], {"font": MONO, "fill": "#9EC1FF" if is_key else "#F5F2EC",
                                        "weight": "bold" if is_key else "normal"}))
            i = j + 1
        elif ch.isdigit():
            j = i
            while j < len(line) and (line[j].isdigit() or line[j] == '.'):
                j += 1
            out.append((line[i:j], {"font": MONO, "fill": "#FFB86B", "weight": "bold"}))
            i = j
        else:
            out.append((ch, {"font": MONO, "fill": "#B9B4AA"}))
            i += 1
    return out


def build():
    s = new_slide()

    with s.group("p08-head") as g:
        head(s, g, "07", "MEMORY · 跨会话画像", "换个窗口，它还记得你",
             "学习画像就是当前目录下的一个小 JSON —— 重启会话不丢档案，不依赖任何云端账户。")

    # ---------- left: the JSON document as an ink-plate hero ----------
    cx, cy, cw, ch = PAGE_X, 206, 588, 426
    with s.group("p08-json") as g:
        g.rect(cx, cy, cw, ch, fill=INK)
        g.rect(cx, cy, cw, 40, fill="#242220")
        for i, col in enumerate([RED, "#FFB86B", "#7ED7A5"]):
            g.circle(cx + 22 + i * 18, cy + 20, 5, fill=col)
        g.text(cx + 78, cy, cw - 120, ".408-mentor / profile.json", size=15, color="#D8D2C7",
               font=MONO, box_h=40, valign="middle")
        g.text(cx + cw - 70, cy, 60, "V2", size=13, color="#A8A298", font=MONO, align="end",
               box_h=40, valign="middle")
        ty = cy + 48
        for line in JSON_LINES:
            spans = _tokens(line)
            g.text(cx + 26, ty, cw - 30, "".join(t for t, _ in spans), size=19, font=MONO,
                   leading=1.05, spans=spans)
            ty += 31

    # ---------- right: engineering guarantees ----------
    rx, rw = 700, PAGE_R - 700
    props = [
        ("database", "原子写入", "临时文件 + rename，并发写入加锁串行，不写坏画像。"),
        ("list-check", "弱项自动追踪", "同一知识点近 10 题内作答 ≥3 次、正确率 <50%，自动入列。"),
        ("file-text", "留痕可审计", "每次水平变更写入 levelHistory 与原因，随时回溯。"),
        ("shield-check", "全程本地", "只落在工作目录的 .408-mentor/，已在 .gitignore。"),
    ]
    with s.group("p08-props") as g:
        g.line(rx, 200, PAGE_R, 200, stroke=INK, stroke_width=1.5)
        for i, (icon, name, desc) in enumerate(props):
            ry = 222 + i * 100
            g.text(rx, ry - 2, 50, f"0{i+1}", size=22, font=SERIF, weight="bold", color=BLUE,
                   leading=0.9)
            g.icon(f"tabler-outline/{icon}", rx + 46, ry + 2, 26, fill=INK, stroke_width=1.8)
            g.text(rx + 88, ry - 4, rw - 90, name, size=20, color=INK, weight="bold")
            g.text(rx + 88, ry + 26, rw - 90, desc, size=16, color=INK2, leading=1.45)
            g.line(rx, ry + 80, PAGE_R, ry + 80, stroke=HAIR, stroke_width=1)

    # ---------- bottom: lifecycle strip ----------
    with s.group("p08-strip") as g:
        by = 638
        steps = [("init", "首次触发静默建档"), ("update-question", "每题实时写入"),
                 ("update-level", "水平变更留痕"), ("read", "下个会话读起")]
        each = (PAGE_W - 3 * 18) / 4
        for i, (cmd, note) in enumerate(steps):
            x = PAGE_X + i * (each + 18)
            g.text(x, by - 6, 110, f"0{i+1}", size=22, font=SERIF, weight="bold", color=BLUE,
                   leading=0.9)
            g.text(x + 40, by - 8, each - 40, cmd, size=16, color=INK, weight="bold", font=MONO)
            g.text(x + 40, by + 14, each - 40, note, size=15, color=INK2)
            if i < 3:
                g.icon("tabler-outline/arrow-right", x + each + 2, by + 2, 16, fill=MUTED,
                       stroke_width=2)

    page_num(s, 8)
    s.save(OUT / "08_profile.svg")
