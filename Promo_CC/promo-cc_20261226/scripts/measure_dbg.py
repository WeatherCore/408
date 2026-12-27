import sys; sys.path.insert(0,'.')
from deck_common import *
s=new_slide()
for txt,w,sz in [("「第一次接触」→ 初学　·　「学过但忘了」→ 复习　·　「考前冲刺」→ 冲刺",356,17),
                 ("自报初学但措辞专业 → 温和上调；反之同理，不粗暴推翻自声明。",356,17),
                 ("连错同知识点 2 题 → 换讲法 + 降深度 + 降题难度，三管齐下。",356,17)]:
    print(s.measure_text(txt,w,size=sz,leading=1.6))
