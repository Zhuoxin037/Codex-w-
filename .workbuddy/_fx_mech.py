# -*- coding: utf-8 -*-
"""从装备各函数注释里抽机制原文（【文案】/【技能原文】/【做什么】），按可读性给分批排序。"""
import io, os, re, json

ROOT = r'D:/数据包/fallendream/data/fallendream/function/equipment'
rows = json.load(open(r'D:/数据包/.workbuddy/_fx_equip_table.json', encoding='utf-8'))
DONE = {'aftersound','air_step','ballad','bulwark','burst_dawn','gather_energy','pyre','remelt'}

def mech_of(cat, eq, fns):
    chunks = []
    for fn in fns:
        if fn in ('give',):
            continue
        fp = os.path.join(ROOT, cat, eq, fn + '.mcfunction')
        if not os.path.isfile(fp):
            continue
        lines = io.open(fp, encoding='utf-8', errors='ignore').read().split('\n')
        head = []
        for line in lines:
            if line and not line.startswith('#'):
                break
            head.append(line.lstrip('# ').strip())
        txt = ' '.join(head)
        # 取【文案】/【技能原文】/【做什么】后面的一段
        m = re.search(r'【(?:文案|技能原文\(?[^】]*\)?|做什么)】(.{20,600}?)(?=【|====|$)', txt)
        if m:
            chunks.append('%s: %s' % (fn, m.group(1).strip()))
    return ' || '.join(chunks)

out = []
for r in rows:
    if r['eq'] in DONE:
        continue
    mech = mech_of(r['cat'], r['eq'], r['fns'])
    out.append(dict(r, mech=mech))

with io.open(r'D:/数据包/.workbuddy/_fx_mech_table.json', 'w', encoding='utf-8', newline='\n') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# 机制文本长的优先（可读性好）
out.sort(key=lambda x: -len(x['mech']))
print('共 %d 件，机制文本可读(>=80字) %d 件' % (len(out), sum(1 for x in out if len(x['mech']) >= 80)))
for x in out[:40]:
    print('%-22s %-8s %-6s %4d  %s' % (x['id'], x['name'], x['color'], len(x['mech']), x['mech'][:70]))
