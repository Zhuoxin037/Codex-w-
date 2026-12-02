# -*- coding: utf-8 -*-
"""把 10 处 equip/fx/<shape>/tN 调用换成 equip/fx/<equip>/<shape>，并清理旧通用库。"""
import io
import os
import shutil

BASE = r'D:/数据包/fallendream/data/fallendream/function'

MAP = {
    'equipment/bow/burst_dawn/ammo.mcfunction':    ('lance/t4', 'burst_dawn/lance'),
    'equipment/axe/pyre/hit.mcfunction':           ('arc/t5', 'pyre/arc'),
    'equipment/axe/pyre/cast.mcfunction':          ('burst/t5', 'pyre/burst'),
    'equipment/sword/gather_energy/cast.mcfunction': ('orbit/t2', 'gather_energy/orbit'),
    'equipment/sword/aftersound/cast.mcfunction':  ('ripple/t3', 'aftersound/ripple'),
    'equipment/sword/remelt/cast.mcfunction':      ('burst/t4', 'remelt/burst'),
    'equipment/axe/ballad/hit.mcfunction':         ('arc/t3', 'ballad/arc'),
    'equipment/axe/ballad/cast.mcfunction':        ('sweep/t3', 'ballad/sweep'),
    'equipment/armor/air_step/land.mcfunction':    ('ripple/t2', 'air_step/ripple'),
    'equipment/armor/bulwark/hurt.mcfunction':     ('veil/t4', 'bulwark/veil'),
}

for rel, (old, new) in MAP.items():
    fp = os.path.join(BASE, rel)
    t = io.open(fp, encoding='utf-8').read()
    o = 'fallendream:equip/fx/%s' % old
    n = 'fallendream:equip/fx/%s' % new
    if o not in t:
        print('  !! 未找到 %s  (%s)' % (o, rel))
        continue
    t = t.replace(o, n)
    with io.open(fp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print('  ok %-46s %s -> %s' % (rel.split('/')[-2] + '/' + rel.split('/')[-1], old, new))

# 清旧通用库：（shape 名 / tN.mcfunction）
FX = os.path.join(BASE, 'equip', 'fx')
SHAPES = ['arc', 'sweep', 'burst', 'ring', 'dome', 'lance',
          'pillar', 'orbit', 'veil', 'ripple']
rm = 0
for s in SHAPES:
    d = os.path.join(FX, s)
    if os.path.isdir(d):
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
            rm += 1
        os.rmdir(d)
print('\n清理旧通用函数 %d 个' % rm)
print('现存 equip/fx 目录: %s' % sorted(os.listdir(FX)))
