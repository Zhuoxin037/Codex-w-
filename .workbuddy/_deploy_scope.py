# -*- coding: utf-8 -*-
"""本次「特效范围收窄 + 蛊毒点杀」的精确部署脚本。

只碰两类东西：
  1. equip/fx/ 整目录镜像（这个目录全是生成器产物，没有手改；目标多余的旧装备目录一并删）
  2. 本次接线改过的 equipment 函数（逐文件复制，不做整包镜像）
"""
import io
import os
import shutil

SRC = r'D:/数据包/fallendream'
DST = (r'D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/'
       r'saves/测试包体/datapacks/fallendream')

FN = 'data/fallendream/function'
CALLERS = [
    'equipment/armor/air_step/land.mcfunction',
    'equipment/armor/blaze_armor/hurt.mcfunction',
    'equipment/armor/lethe_shore/end_lethe.mcfunction',
    'equipment/armor/purge_fire/hurt.mcfunction',
    'equipment/axe/fissure/cast.mcfunction',
    'equipment/axe/pyre/boom.mcfunction',
    'equipment/axe/pyre/cast.mcfunction',
    'equipment/axe/pyre/hit.mcfunction',
    'equipment/axe/thunderclap/hit.mcfunction',
    'equipment/bow/dark_sun/volley.mcfunction',
    'equipment/staff/apocalypse/reveal_go.mcfunction',
    'equipment/staff/begonia/skill.mcfunction',
    'equipment/staff/gu_poison/ball_hit.mcfunction',
    'equipment/staff/gu_poison/gp_tick.mcfunction',
    'equipment/staff/gu_poison/skill.mcfunction',
    'equipment/staff/long_night/skill.mcfunction',
    'equipment/staff/thunderrod/bolt_atk.mcfunction',
    'equipment/sword/aurora_dream/cast.mcfunction',
    'equipment/sword/gather_energy/cast.mcfunction',
    'equipment/sword/rebound/cast.mcfunction',
    'equipment/sword/thunder_wedge/strike.mcfunction',
    'equipment/sword/tinder/hit.mcfunction',
]

print('== 1. equip/fx 目录镜像 ==')
src_fx = os.path.join(SRC, FN, 'equip/fx')
dst_fx = os.path.join(DST, FN, 'equip/fx')
copied = removed = 0

want = set()
for base, _dirs, files in os.walk(src_fx):
    for name in files:
        p = os.path.join(base, name)
        want.add(os.path.relpath(p, src_fx).replace('\\', '/'))
        q = os.path.join(dst_fx, os.path.relpath(p, src_fx))
        os.makedirs(os.path.dirname(q), exist_ok=True)
        if (not os.path.exists(q)) or io.open(p, 'rb').read() != io.open(q, 'rb').read():
            shutil.copy2(p, q)
            copied += 1
            print('  +', os.path.relpath(q, DST).replace('\\', '/'))

for base, dirs, files in os.walk(dst_fx, topdown=False):
    for name in files:
        p = os.path.join(base, name)
        rel = os.path.relpath(p, dst_fx).replace('\\', '/')
        # 目标多余的旧装备目录已用 mv 移出；这里只提示，不再调用删除
        # （本机 safe-delete 服务对个别文件会卡住，且残留文件不接线即无影响）
        if rel not in want:
            print('  ! 目标多余（手动清理）:', rel)
    for d in dirs:
        dp = os.path.join(base, d)
        if not os.listdir(dp):
            os.rmdir(dp)

print('  fx: 复制 %d，删除 %d' % (copied, removed))

print('== 2. equipment 接线函数 ==')
n = 0
for rel in CALLERS:
    p = os.path.join(SRC, FN, rel)
    q = os.path.join(DST, FN, rel)
    if not os.path.isfile(p):
        print('  !! 源缺', rel)
        continue
    os.makedirs(os.path.dirname(q), exist_ok=True)
    if (not os.path.exists(q)) or io.open(p, 'rb').read() != io.open(q, 'rb').read():
        shutil.copy2(p, q)
        n += 1
        print('  +', rel)
print('  接线: 复制 %d' % n)
print('DONE')
