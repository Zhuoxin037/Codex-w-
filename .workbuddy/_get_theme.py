# -*- coding: utf-8 -*-
import io, re, os

base = r'D:/数据包/fallendream/data/fallendream/function/equipment'
ids = ['bow/burst_dawn', 'axe/pyre', 'sword/gather_energy', 'sword/aftersound',
       'sword/remelt', 'axe/ballad', 'armor/air_step', 'armor/bulwark']
for p in ids:
    fp = os.path.join(base, p, 'give.mcfunction')
    t = io.open(fp, encoding='utf-8').read()
    # 名字
    m = re.search(r'item_name=\{"?text"?:"([^"]*)"', t)
    name = m.group(1) if m else '?'
    # lore 里所有 ✦ 标题
    heads = re.findall(r'"text":"✦ ([^"]{1,14})"', t)
    # 第一段正文（✦ 后第一条 gray 文本）
    body = re.findall(r'"text":"([^"]{6,60})","color":"gray"', t)
    print('=== %-22s %s' % (p, name))
    print('    段: %s' % ' / '.join(dict.fromkeys(heads)))
    for b in body[:3]:
        print('    >', b)
