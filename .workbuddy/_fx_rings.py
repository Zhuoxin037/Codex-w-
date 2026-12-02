# -*- coding: utf-8 -*-
"""给"有作用范围"的装备特效补一圈地面范围环（AoE 半径可视化）。

为什么单独一个脚本：环是纯几何，和现有 shape 的形态无关；
直接往已生成的 <装备>/<形状>.mcfunction 顶部插一行调用最省事，
重跑本脚本幂等（已有 '# [范围圈]' 就不重复插）。

环的画法：
  · 主环 = 半径 r 的圆，均分点，主题色（亮/中交替）
  · 四向刻度 = 正前/正后/正左/正右各一条 0.45 格的外伸短线，读起来"这是边界"
  · 高度 ^0.06（贴脚底），只给 48 格内的玩家发（远处看不见就不发）
"""
import io
import math
import os

ROOT = r'D:/数据包/fallendream/data/fallendream/function/equip/fx'
TAU = math.pi * 2

# 主题色：(亮, 中)
COL = {
    'gold':  ((1.00, 0.96, 0.72), (1.00, 0.86, 0.32)),
    'amber': ((1.00, 0.82, 0.45), (1.00, 0.52, 0.12)),
    'night': ((0.74, 0.62, 0.94), (0.34, 0.22, 0.52)),
    'jade':  ((0.64, 1.00, 0.70), (0.16, 0.62, 0.32)),
    'abyss': ((0.54, 0.82, 1.00), (0.12, 0.34, 0.66)),
    'holy':  ((1.00, 0.97, 0.80), (1.00, 0.85, 0.42)),
    'magma': ((1.00, 0.85, 0.42), (1.00, 0.40, 0.10)),
    'blood': ((1.00, 0.58, 0.52), (0.78, 0.13, 0.22)),
}

FMT = ('particle minecraft:dust{{color:[{c}],scale:{s}}} ^{l:.4f} ^0.0600 ^{f:.4f} '
       '0.01 0.01 0.01 0 1 normal @a[distance=..{d}]')


def build(r, key, title):
    b, m = COL[key]
    # 点距 ≈0.5 格，20..120 个点
    n = int(round(TAU * r / 0.5))
    n = max(20, min(120, n))
    scale = 0.95 if r <= 3 else 1.05
    far = max(32, int(r * 5))
    out = ['# %s · 范围圈 %.1f 格  (由 .workbuddy/_fx_rings.py 生成，别手改)' % (title, r),
           '# 调用：execute at @s rotated ~ 0 run function ...',
           '# 高度贴脚底；只看不伤，纯几何。']
    for i in range(n):
        a = TAU * i / n
        c = b if i % 4 == 0 else m
        out.append(FMT.format(c='%.2f,%.2f,%.2f' % c, s=('%.2f' % (scale * (1.0 if i % 4 == 0 else 0.78))),
                              l=r * math.cos(a), f=r * math.sin(a), d=far))
    # 四向刻度：从 r 往外 0.45 格
    for k in range(4):
        a = TAU * k / 4
        for t in (0.16, 0.31, 0.46):
            rr = r + t
            out.append(FMT.format(c='%.2f,%.2f,%.2f' % b, s='%.2f' % (scale * 0.9),
                                  l=rr * math.cos(a), f=rr * math.sin(a), d=far))
    return '\n'.join(out) + '\n'


def write(equip, name, text):
    d = os.path.join(ROOT, equip)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + '.mcfunction')
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return p


def hook(equip, shape, call_lines):
    """把调用行插到 shape 文件顶部（头两行注释之后），幂等。"""
    p = os.path.join(ROOT, equip, shape + '.mcfunction')
    lines = io.open(p, encoding='utf-8').read().split('\n')
    if any('[范围圈]' in x for x in lines):
        return False
    # 找第一行 particle 的位置，插在它前面
    idx = next(i for i, x in enumerate(lines) if x.startswith('particle') or x.startswith('$'))
    block = ['# [范围圈] 作用半径可视化（由 _fx_rings.py 插入）'] + call_lines
    lines[idx:idx] = block
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))
    return True


def main():
    # (装备, 形状, 半径, 色, 中文名)
    STATIC = [
        ('thunder_wedge', 'pillar', 1.0, 'gold',  '雷楔·落雷'),
        ('dark_sun',      'lance',  6.0, 'blood', '黯日·影矢'),
        ('remelt',        'burst',  8.0, 'magma', '热熔·熔解'),
        ('apocalypse',    'sigil',  8.0, 'holy',  '启示录·灾示'),
        ('long_night',    'sigil',  6.0, 'night', '长夜·夜原'),
        ('begonia',       'sigil', 16.0, 'abyss', '海棠·选敌'),
        ('gu_poison',     'fang',   8.0, 'jade',  '蛊毒·点杀'),
        ('lethe_shore',   'burst',  3.0, 'night', '沉溺忘川·残念'),
    ]
    n = 0
    for eq, shape, r, key, title in STATIC:
        write(eq, 'ring', build(r, key, title))
        hook(eq, shape, ['execute at @s rotated ~ 0 run function fallendream:equip/fx/%s/ring' % eq])
        n += 1
        print('  %-14s %-8s r=%.1f  ok' % (eq, shape, r))

    # 火种：原版 2 格 / 超限 3 格
    write('tinder', 'ring2', build(2.0, 'amber', '火种·点燃(原版)'))
    write('tinder', 'ring3', build(3.0, 'amber', '火种·点燃(超限)'))
    hook('tinder', 'ignite', [
        'execute unless score #td_ol zx.meta matches 1.. run function fallendream:equip/fx/tinder/ring2',
        'execute if score #td_ol zx.meta matches 1.. run function fallendream:equip/fx/tinder/ring3',
    ])
    print('  tinder         ignite   2/3 格 ok')

    # 歌谣：X = 曲调层数（1..8）
    rows = []
    for x in range(1, 9):
        write('ballad', 'ring%d' % x, build(float(x), 'gold', '歌谣·奏响 X=%d' % x))
        rows.append('execute if score #bd_x zx.meta matches %d run function fallendream:equip/fx/ballad/ring%d' % (x, x))
    hook('ballad', 'cadence', ['scoreboard players add #bd_x zx.meta 0'] + rows)
    print('  ballad         cadence  1..8 格 ok')
    print('合计 %d 件（含动态档）' % n)


main()
