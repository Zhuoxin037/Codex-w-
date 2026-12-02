# -*- coding: utf-8 -*-
"""把「哪些 id 真的有超限石文件」写进 zx:config olstone，供黑市校验。

【为什么需要】black/buy_stone 原来的守卫是 `unless data storage zx:config
oldef."<id>"` —— 只要定义表里有这个 id 就允许购买，然后扣费、再调用
`fallendream:overlimit/item/<id>` 给石头。一旦某个 id 只有定义没有石文件
（历史上被裁掉的提案、或千散这种"联动条目"），调用会静默失败：
钱扣了，石头没给。改成查 olstone（真按 overlimit/item/*.mcfunction 生成）后，
"没有石文件"在扣费之前就被挡住。

【真源】fallendream/data/fallendream/function/overlimit/item/*.mcfunction 的**文件名**。
【跑法】python .workbuddy/_gen_olstone_table.py --write
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOAD = os.path.join(ROOT, 'fallendream/data/fallendream/function/overlimit/def/load.mcfunction')
ITEM = os.path.join(ROOT, 'fallendream/data/fallendream/function/overlimit/item')

BEGIN = '# @@OLSTONE_BEGIN@@'
END = '# @@OLSTONE_END@@'
ANCHOR = 'data remove storage zx:config oldef'


def block(ids):
    out = [BEGIN,
           '# 哪些 id 真的有超限石文件（真源 overlimit/item/*.mcfunction 的文件名）。',
           '# 黑市 black/buy_stone 用它做扣费前校验: 没有石文件 = 不让买。',
           '# 由 .workbuddy/_gen_olstone_table.py 生成, 别手改。',
           'data remove storage zx:config olstone',
           'data modify storage zx:config olstone set value {}']
    out += ['data modify storage zx:config olstone."%s" set value 1b' % uid for uid in ids]
    out.append(END)
    return '\n'.join(out) + '\n'


def main():
    ids = sorted(x[:-11] for x in os.listdir(ITEM) if x.endswith('.mcfunction'))
    txt = io.open(LOAD, encoding='utf-8').read()
    # 去掉旧块（含标记行）
    txt = re.sub(re.escape(BEGIN) + r'.*?' + re.escape(END) + r'\n?', '', txt, flags=re.S)
    lines = txt.split('\n')
    ins = None
    for i, ln in enumerate(lines):
        if ln.startswith(ANCHOR):
            ins = i + 1
            break
    if ins is None:
        raise SystemExit('找不到锚点行: ' + ANCHOR)
    new = '\n'.join(lines[:ins]) + '\n\n' + block(ids) + '\n'.join(lines[ins:])
    new = re.sub(r'\n{4,}', '\n\n\n', new)
    print('石文件 %d 个' % len(ids))
    if '--write' in sys.argv:
        with io.open(LOAD, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(new)
        print('已写入', LOAD)


if __name__ == '__main__':
    main()
