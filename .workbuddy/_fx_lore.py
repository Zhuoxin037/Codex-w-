# -*- coding: utf-8 -*-
"""把装备 give.mcfunction 的 lore 抽成纯文本，供逐件读机制配特效。"""
import io, os, re, json, sys

ROOT = r'D:/数据包/fallendream/data/fallendream/function/equipment'
TABLE = r'D:/数据包/.workbuddy/_fx_equip_table.json'
rows = json.load(open(TABLE, encoding='utf-8'))

def lore_text(path):
    t = io.open(path, encoding='utf-8').read()
    # 头部注释（技能原文常写在这里）
    head = []
    for line in t.split('\n'):
        if line.startswith('give '):
            break
        if line.startswith('#'):
            head.append(line.lstrip('# ').strip())
    # lore=[...] 里的每个 {"text":"..."} 串起来
    i = t.find('lore=[')
    parts = []
    if i >= 0:
        j = t.find(']', i)
        parts = re.findall(r'"text"\s*:\s*"([^"]*)"', t[i:j])
    return '【注释】' + ' '.join(head) + '\n【lore】' + ''.join(parts)

out = []
for r in rows:
    fp = os.path.join(ROOT, r['cat'], r['eq'], 'give.mcfunction')
    out.append(dict(r, lore=lore_text(fp)))

with io.open(r'D:/数据包/.workbuddy/_fx_lore_table.json', 'w', encoding='utf-8', newline='\n') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# 命令行：可指定 id 列表打印
ids = sys.argv[1:]
if ids:
    for r in out:
        if r['id'] in ids:
            print('=== %s  %s  %s  %s ===' % (r['id'], r['name'], r['color'], r['rarity']))
            print('tags:', ','.join(r['tags']))
            print('funcs:', ','.join(r['fns']))
            print(r['lore'][:1200])
            print()
else:
    print('共 %d 件，已写入 _fx_lore_table.json' % len(out))
