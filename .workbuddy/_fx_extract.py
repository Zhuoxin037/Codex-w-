# -*- coding: utf-8 -*-
"""提取全包装备的真名 / 主题色 / 稀有度 / tags / 已有粒子 / 触发点，供特效批量接入。"""
import io, os, re, json, collections

ROOT = r'D:/数据包/fallendream/data/fallendream/function/equipment'

def parse_give(path):
    t = io.open(path, encoding='utf-8').read()
    # item_name={text:"真名",bold:true,color:XXX}  —— color 可能带引号也可能不带
    # 同时兼容 text:"x" 与 "text":"x" 两种写法（生成器新旧混用）
    seg = t[t.find('item_name='):t.find('item_name=') + 200]
    # 分开抓：名字 = text 后第一个非空引号串；颜色 = seg 里第一个 16 色词
    mt = re.search(r'text"?\s*:\s*"([^"]+)"', seg)
    COLORS = ('light_purple','dark_purple','dark_blue','dark_green','dark_aqua','dark_gray',
              'dark_red','aqua','gold','red','white','yellow','blue','gray','green','black')
    mc = re.search(r'"?\b(' + '|'.join(COLORS) + r')\b', seg)
    name = mt.group(1) if mt else None
    color = mc.group(1) if mc else None
    r = re.search(r'rarity:"(t\d)"', t)
    rarity = r.group(1) if r else None
    tagm = re.search(r'tags:\[([^\]]*)\]', t)
    tags = re.findall(r'"([^"]+)"', tagm.group(1)) if tagm else []
    return name, color, rarity, tags

rows = []
for cat in sorted(os.listdir(ROOT)):
    d = os.path.join(ROOT, cat)
    if not os.path.isdir(d):
        continue
    for eq in sorted(os.listdir(d)):
        g = os.path.join(d, eq, 'give.mcfunction')
        if not os.path.isfile(g):
            continue
        name, color, rarity, tags = parse_give(g)
        # 该装备目录下所有函数（触发点）
        fns = [f[:-11] for f in os.listdir(os.path.join(d, eq)) if f.endswith('.mcfunction')]
        # 已有粒子类型
        parts = set()
        for f in fns:
            fp = os.path.join(d, eq, f + '.mcfunction')
            for line in io.open(fp, encoding='utf-8', errors='ignore'):
                mm = re.search(r'\bparticle\s+(?:minecraft:)?([a-z_]+)', line)
                if mm:
                    parts.add(mm.group(1))
        rows.append(dict(id='%s/%s' % (cat, eq), cat=cat, eq=eq,
                         name=name, color=color, rarity=rarity, tags=tags,
                         fns=fns, particles=sorted(parts)))

# 已有视觉层的：目录里有 visual/ 或者已有 equip/fx 接入
out = r'D:/数据包/.workbuddy/_fx_equip_table.json'
with io.open(out, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)

print('总数', len(rows))
print('--- 主题色分布 ---')
for c, n in collections.Counter(r['color'] for r in rows).most_common():
    print('  %-12s %d' % (c, n))
print('--- 稀有度分布 ---')
for c, n in collections.Counter(r['rarity'] for r in rows).most_common():
    print('  %-6s %d' % (c, n))
print('--- tags 分布 ---')
for c, n in collections.Counter(t for r in rows for t in r['tags']).most_common():
    print('  %-16s %d' % (c, n))
print('--- 缺名字/颜色 ---')
print([r['id'] for r in rows if not r['name'] or not r['color']][:20])
print('--- 已接入 equip/fx 的触发函数名 ---')
FX = r'D:/数据包/fallendream/data/fallendream/function/equip/fx'
for cat in sorted(os.listdir(FX)):
    print(' ', cat, sorted(f[:-11] for f in os.listdir(os.path.join(FX, cat))))
