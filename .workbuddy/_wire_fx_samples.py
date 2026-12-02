# -*- coding: utf-8 -*-
"""把 4 件样板装备的"胸口一团烟"换成通用特效库里的形状。"""
import io
from pathlib import Path

EQ = Path(r'D:/数据包/fallendream/data/fallendream/function/equipment')
FX = 'function fallendream:equip/fx'

JOBS = [
    # (文件, 原行, 替换)
    ('sword/aftersound/cast.mcfunction',
     'execute at @s run particle minecraft:note ~ ~1 ~ 1.0 0.7 1.0 0.4 20 normal',
     f'execute at @s rotated ~ 0 run {FX}/ripple/t3'),

    ('axe/ballad/cast.mcfunction',
     'execute at @s run particle minecraft:note ~ ~1 ~ 0.6 0.6 0.6 0.05 20 normal',
     f'execute at @s rotated ~ 0 run {FX}/sweep/t3'),

    ('axe/ballad/hit.mcfunction',
     'execute at @s run particle minecraft:note ~ ~1 ~ 1.6 0.6 1.6 0.08 40 normal',
     f'execute at @s rotated ~ 0 run {FX}/arc/t3'),

    ('bow/burst_dawn/ammo.mcfunction',
     'execute at @s run particle minecraft:soul ~ ~1.2 ~ 0.6 0.6 0.6 0.05 24 normal',
     f'execute at @s rotated ~ 0 run {FX}/lance/t4'),

    ('sword/remelt/cast.mcfunction',
     'execute at @s run particle minecraft:lava ~ ~1 ~ 1.6 0.7 1.6 0.02 24 normal',
     f'execute at @s rotated ~ 0 run {FX}/burst/t4'),
]

# 肉盾：减伤确实吸收到伤害后，补一层贴身光壳
HURT = 'armor/bulwark/hurt.mcfunction'
HURT_ANCHOR = 'execute if score #bw_x zx.meta matches 1.. run function fallendream:equipment/armor/bulwark/boost'
HURT_ADD = 'execute if score #bw_x zx.meta matches 1.. at @s rotated ~ 0 run ' + FX + '/veil/t4'


def main():
    for rel, old, new in JOBS:
        p = EQ / rel
        s = io.open(p, encoding='utf-8').read()
        if new in s:
            print(f'  跳过（已改） {rel}')
            continue
        if old not in s:
            print(f'  !! 未找到原文 {rel}')
            continue
        s = s.replace(old, new, 1)
        io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
        print(f'  已替换 {rel}')

    p = EQ / HURT
    s = io.open(p, encoding='utf-8').read()
    if HURT_ADD in s:
        print('  跳过（已改） bulwark/hurt')
    elif HURT_ANCHOR in s:
        s = s.replace(HURT_ANCHOR, HURT_ANCHOR + '\n' + HURT_ADD, 1)
        io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
        print('  已插入 bulwark/hurt')
    else:
        print('  !! bulwark/hurt 未找到锚点')


if __name__ == '__main__':
    main()
