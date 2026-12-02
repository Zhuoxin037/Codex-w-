# -*- coding: utf-8 -*-
import io, os, re, glob
base = 'fallendream/data/fallendream/function/equipment'
names = {}
for p in sorted(glob.glob(base + '/*/*/give.mcfunction')):
    s = io.open(p, encoding='utf-8').read()
    m = re.search(r'item_name=\{text:"([^"]+)"', s)
    nm = m.group(1) if m else None
    if nm:
        names.setdefault(nm, p)
print('已实装 give 数:', len(names))
want = ('共鸣 痛楚 意识与本我 织星 牺牲 共感 雷楔 归途 虚位 天穹 幽匿残响 调色盘 交响 '
        '倾囊 沉砣 负离子 夜缚 灰度 饮鸩 魔导论 穿孔 沉锚 对景 迟庭 断碑 缺月 终末天启 寄宿').split()
print()
print('=== 文档条目 / 是否已有 give ===')
miss = []
for w in want:
    p = names.get(w)
    print('%-10s %s' % (w, p or '—— 无'))
    if not p:
        miss.append(w)
print()
print('文档有、代码无：%d 把 ->' % len(miss), ' '.join(miss))
