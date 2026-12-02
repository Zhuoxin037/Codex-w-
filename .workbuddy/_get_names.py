# -*- coding: utf-8 -*-
import io, re, os

base = r'D:/数据包/fallendream/data/fallendream/function/equipment'
ids = ['bow/burst_dawn', 'axe/pyre', 'sword/gather_energy', 'sword/aftersound',
       'sword/remelt', 'axe/ballad', 'armor/air_step', 'armor/bulwark']
for p in ids:
    fp = os.path.join(base, p, 'give.mcfunction')
    t = io.open(fp, encoding='utf-8').read()
    m = re.search(r'item_name=\{text:"([^"]*)",bold:true,color:(\w+)\}', t)
    r = re.search(r'rarity:"(t\d)"', t)
    print('%-22s %-10s %-10s %s' % (p, (m.group(1) if m else '?'),
                                    (m.group(2) if m else '?'),
                                    (r.group(1) if r else '?')))
