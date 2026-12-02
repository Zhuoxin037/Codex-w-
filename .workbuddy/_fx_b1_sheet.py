# -*- coding: utf-8 -*-
"""第一批特效总览：每件一格，标名字/形状/机制/主题色。"""
import io, os, json
from PIL import Image, ImageDraw, ImageFont

OUT = r'D:/数据包/outputs/坠梦_特效预览_20261130'
CELL_W, CELL_H = 500, 350
PAD, HEAD, LBL = 12, 78, 62
COLS = 3

# (PNG, 名称, 形状, 机制, 主题色) —— 只收精器(t3)/秘器(t4)
ITEMS = [
    ('v2_爆裂黎明_直刺', '爆裂黎明', 'lance',  '红黄黑三阶直刺',  'ember'),
    ('v2_热熔_爆发',     '热熔',     'burst',  '爆发点燃',        'magma'),
    ('v2_歌谣_音环法阵', '歌谣',     'score',  '释放·音环法阵',   'song_gold'),
    ('v2_歌谣_定格梦罩', '歌谣',     'cadence','命中·时停梦罩',   'song_gold'),
    ('v2_余响_涟漪',     '余响',     'ripple', '涟漪回响',        'song_rose'),
    ('v2_肉盾_护壳_轻量','肉盾',     'veil',   '挨打·轻量护壳',   'earth'),
    ('b1v_雷楔_雷柱',    '雷楔',     'pillar', '雷楔释放闪电',    'gold'),
    ('b1v_焱_挨打',      '焱',       'veil',   '挨打点燃反击',    'fire'),
    ('b1v_火种_点燃',    '火种',     'ignite', '燃烧态范围点燃',  'amber'),
    ('b1v_长夜_夜原',    '长夜',     'sigil',  '夜原领域+暗焰',   'night'),
    ('b1v_涤火_回血',    '涤火',     'ripple', '消耗流火回血',    'holy'),
    ('b1v_蛊毒_点杀',    '蛊毒',     'fang',   '施法·三道毒牙',   'jade'),
    ('b1v_蛊毒_噬心',    '蛊毒',     'fang_mark','命中·噬心点杀', 'jade'),
    ('b1_沉溺忘川_爆发', '沉溺忘川彼岸','burst','残念解除爆发',   'night'),
    ('b1v_海棠_漩涡',    '海棠',     'sigil',  '漩涡吸引+收拢',   'abyss'),
    ('b1v_启示录_灾示',  '启示录',   'sigil',  '灾示领域+光柱',   'holy'),
    ('b1v_黯日_影矢',    '黯日',     'lance',  '影矢+夜火',       'blood'),
]

rows = (len(ITEMS) + COLS - 1) // COLS
W = PAD + (CELL_W + PAD) * COLS
H = HEAD + (CELL_H + LBL + PAD) * rows
img = Image.new('RGB', (W, H), (14, 14, 16))
d = ImageDraw.Draw(img)
try:
    f0 = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 28)
    f1 = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 18)
    f2 = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 14)
except OSError:
    f0 = f1 = f2 = None

d.text((PAD + 6, 18), '坠梦 · 精器/秘器特效（17 处）· 按机制配形状 / 按主题色定色',
       font=f0, fill=(238, 222, 186))
d.text((PAD + 8, 54), '常器/异器/禁器待超限后再做。蛊毒已改点杀：施法吐毒牙 + 命中钉噬心；术阵走原生，不重复画圈。',
       font=f2, fill=(150, 145, 136))

for i, (fn, name, shape, mech, color) in enumerate(ITEMS):
    p = os.path.join(OUT, fn + '.png')
    if not os.path.isfile(p):
        continue
    cx = PAD + (i % COLS) * (CELL_W + PAD)
    cy = HEAD + (i // COLS) * (CELL_H + LBL + PAD)
    im = Image.open(p).convert('RGB').resize((CELL_W, CELL_H), Image.LANCZOS)
    img.paste(im, (cx, cy))
    d.rectangle([cx, cy, cx + CELL_W - 1, cy + CELL_H - 1], outline=(46, 44, 42))
    d.text((cx + 8, cy + CELL_H + 4), '%s · %s' % (name, shape), font=f1, fill=(232, 224, 206))
    d.text((cx + 8, cy + CELL_H + 30), '%s   %s' % (mech, color), font=f2, fill=(126, 158, 150))

p = os.path.join(OUT, '特效总览_精器秘器.png')
img.save(p)
print('->', p, img.size)
