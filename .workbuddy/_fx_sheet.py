# -*- coding: utf-8 -*-
"""把 10 张单特效图拼成一张总览（2 行 x 5 列）。"""
import io
import os

from PIL import Image, ImageDraw, ImageFont

OUT = r'D:/数据包/outputs/坠梦_特效预览_20261130'
CELL_W, CELL_H = 640, 446
PAD = 10
HEAD = 96
LBL = 40

ITEMS = [
    ('v2_爆裂黎明_直刺', '爆裂黎明', '直刺', '圣 / 魂灵 · t4', '63 点'),
    ('葬火_蓄力收拢',   '葬火', '蓄力收拢', '火 · t5 cast',   '668 点'),
    ('葬火_两格点燃',   '葬火', '两格点燃', '火 · t5 hit',    '672 点'),
    ('葬火_五格爆发',   '葬火', '五格爆发', '火 · t5 boom',   '804 点'),
    ('v2_歌谣_音环法阵', '歌谣', '音环法阵', '音 / 金 · t3', '612 点'),
    ('v2_歌谣_定格梦罩', '歌谣', '定格梦罩', '音 / 金 · t3', '423 点'),
    ('v2_聚能_环绕',     '聚能',     '环绕', '奥术 · t2',      '41 点'),
    ('v2_余响_涟漪',     '余响',     '涟漪', '音 / 品红 · t3', '70 点'),
    ('v2_热熔_爆发',     '热熔',     '爆发', '熔岩 · t4',      '112 点'),
    ('v2_踏空_涟漪',     '踏空',     '涟漪', '风 · t2',        '58 点'),
    ('v2_肉盾_护壳',     '肉盾',     '护壳', '土 · t4',        '162 点'),
]

COLS = 3
W = PAD + (CELL_W + PAD) * COLS
H = HEAD + (CELL_H + LBL + PAD) * 4

img = Image.new('RGB', (W, H), (14, 14, 16))
d = ImageDraw.Draw(img)
try:
    f0 = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 30)
    f1 = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 19)
    f2 = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 15)
except OSError:
    f0 = f1 = f2 = None

d.text((PAD + 6, 22), '坠梦 · 装备特效 v2 · 按元素定色（11 处已接入）', font=f0, fill=(238, 222, 186))
d.text((PAD + 8, 62), '每件独立取色与辅粒子，不再是稀有度 5 色板通铺。机位为近似点云，游戏内 dust 有贴图与飘动。',
       font=f2, fill=(150, 145, 136))

for i, (fn, name, shape, elem, cnt) in enumerate(ITEMS):
    cx = PAD + (i % COLS) * (CELL_W + PAD)
    cy = HEAD + (i // COLS) * (CELL_H + LBL + PAD)
    p = os.path.join(OUT, fn + '.png')
    if not os.path.exists(p):
        continue
    im = Image.open(p).convert('RGB').resize((CELL_W, CELL_H), Image.LANCZOS)
    img.paste(im, (cx, cy))
    d.rectangle([cx, cy, cx + CELL_W - 1, cy + CELL_H - 1], outline=(46, 44, 42))
    d.text((cx + 8, cy + CELL_H + 4), '%s · %s' % (name, shape), font=f1, fill=(232, 224, 206))
    d.text((cx + 8, cy + CELL_H + 22), '%s   %s' % (elem, cnt), font=f2, fill=(126, 158, 150))

p = os.path.join(OUT, 'v2_十处总览.png')
img.save(p)
print('->', p, img.size)
