# -*- coding: utf-8 -*-
"""把本轮改动精确投放到测试包体（只碰列出的文件 + equip/fx 整目录增量）。"""
import os
import shutil

SRC = r'D:/数据包/fallendream/data/fallendream/function'
DST = (r'D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/'
       r'saves/测试包体/datapacks/fallendream/data/fallendream/function')

FILES = [
    # 伤害/逻辑修复
    'equipment/sword/tinder/hit',
    'equipment/sword/tinder/burn/victim_body',
    'equipment/sword/remelt/strike_go',
    'equipment/sword/thunder_wedge/strike',
    'equipment/bow/dark_sun/volley',
    'equipment/axe/ballad/hit',
    'equipment/armor/lethe_shore/passive',
    # 弩的魔力提示
    'equipment/bow/arc/shot',
    'equipment/bow/backstring/shot',
    'equipment/bow/bone_breaker/shot',
    'equipment/bow/bone_erode/shot',
    'equipment/bow/burst_dawn/shot',
    'equipment/bow/cloudtrail/shot',
    'equipment/bow/cold_crow/shot',
    'equipment/bow/dark_sun/shot',
    'equipment/bow/dragon_tongue/shot',
    'equipment/bow/ember_string/shot',
    'equipment/bow/feather_sleep/shot',
    'equipment/bow/lucid_dream/shot',
    'equipment/bow/rainbow/shot',
    'equipment/bow/reverse_string/shot',
    'equipment/bow/sculk_echo/shot',
]

copied = 0
for rel in FILES:
    s = os.path.join(SRC, rel + '.mcfunction')
    d = os.path.join(DST, rel + '.mcfunction')
    if not os.path.isfile(s):
        print('!! 缺源', rel)
        continue
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copyfile(s, d)
    copied += 1
print('逻辑/文案文件 %d 个已复制' % copied)

# equip/fx 整目录增量同步：复制所有源文件，再删目标里源没有的
fx_src = os.path.join(SRC, 'equip', 'fx')
fx_dst = os.path.join(DST, 'equip', 'fx')
n_copy = n_del = 0
want = set()
for dp, _, fns in os.walk(fx_src):
    for fn in fns:
        sp = os.path.join(dp, fn)
        rel = os.path.relpath(sp, fx_src)
        want.add(rel)
        dpth = os.path.join(fx_dst, rel)
        os.makedirs(os.path.dirname(dpth), exist_ok=True)
        shutil.copyfile(sp, dpth)
        n_copy += 1
for dp, _, fns in os.walk(fx_dst):
    for fn in fns:
        tp = os.path.join(dp, fn)
        rel = os.path.relpath(tp, fx_dst)
        if rel not in want:
            try:
                os.remove(tp)
                n_del += 1
                print('  - 删除陈旧', rel)
            except OSError as e:
                print('  ! 删不掉（不影响，无接线）', rel, e)
print('特效文件复制 %d，删除陈旧 %d' % (n_copy, n_del))
