"""P12 — Closing: one sentence to install, the repo, the star."""
from deck_common import *


def build():
    s = new_slide(role="closing")

    # ---------- left: giant call, echoing the cover's 408 ----------
    with s.group("p12-call") as g:
        kicker(g, PAGE_X, 58, "11   GET STARTED · 开始使用", color=BLUE)
        g.text(PAGE_X, 86, 720, "把这个链接\n丢给 Agent 就行", size=46, font=SERIF, weight="bold",
               color=INK, leading=1.28)
        g.rect(PAGE_X, 224, 180, 6, fill=BLUE)

        g.rect(PAGE_X, 266, 720, 96, fill=INK)
        g.text(PAGE_X + 24, 280, 660, "帮我安装这个 skill：", size=20, color="#D8D2C7",
               leading=1.4)
        g.text(PAGE_X + 24, 312, 660, "https://github.com/WeatherCore/408", size=25, color=WHITE,
               weight="bold", font=MONO)

        # GitHub mark + repo
        g.rect(PAGE_X, 408, 44, 44, fill=INK)
        g.icon("simple-icons/github", PAGE_X + 9, 417, 26, fill=WHITE, preserve_color=False)
        g.text(PAGE_X + 58, 410, 500, "WeatherCore/408", size=24, color=INK, weight="bold", font=MONO)
        g.text(PAGE_X + 58, 444, 600, "MIT License · 开源 · 可 Fork 与贡献易错档案", size=16, color=INK2)

        g.line(PAGE_X, 500, 792, 500, stroke=HAIR2, stroke_width=1)
        g.icon("tabler-outline/star", PAGE_X, 522, 26, fill="#8A6A18", stroke_width=2)
        g.text(PAGE_X + 40, 518, 700, "如果它帮到了你的 408 备考，点一颗 Star 让更多考研人看到。",
               size=18, color=INK2)
        g.text(PAGE_X, 574, 720, "408-mentor —— 把 17 年真题装进教案的 AI 良师", size=18, color=INK2)

    # ---------- right: the echo mark, ink ring + 408 ----------
    with s.group("p12-mark") as g:
        cx, cy, r = 1000, 330, 150
        g.ring(cx, cy, r, r - 26, fill=INK)
        # four subject segments breaking the ring, echoing the cover
        gap = 4
        for i, k in enumerate(["DS", "CO", "OS", "NET"]):
            g.ring(cx, cy, r, r - 26, start_deg=-90 + i * 90 + gap, sweep_deg=90 - 2 * gap,
                   fill=SUBJ[k])
        size = 130
        adv = 0.66338 * size
        x0 = cx - adv * 1.5 + 2
        g.text(x0, cy - 0.36 * size, 3 * adv + 20, "408", size=size, font=SERIF, weight="bold",
               color=INK, leading=0.9)

    with s.group("p12-marks") as g:
        for (mx, my) in [(36, 36), (1244, 36), (36, 684), (1244, 684)]:
            g.line(mx - 8, my, mx + 8, my, stroke=HAIR2, stroke_width=1)
            g.line(mx, my - 8, mx, my + 8, stroke=HAIR2, stroke_width=1)

    s.save(OUT / "12_closing.svg")
