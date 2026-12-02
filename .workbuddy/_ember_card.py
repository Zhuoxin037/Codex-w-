# -*- coding: utf-8 -*-
"""爆裂黎明红黄黑配色卡：左侧三阶色，右侧放大的特效图。"""
import os

from PIL import Image, ImageDraw, ImageFont

OUT = r'D:/数据包/outputs/坠梦_特效预览_20261130'
W, H = 1440, 860
img = Image.new('RGB', (W, H), (14, 14, 16))
d = ImageDraw.Draw(img)
try:
    f0 = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 32)
    f1 = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 22)
    f2 = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 17)
except OSError:
    f0 = f1 = f2 = None

d.text((28, 18), '爆裂黎明 · 红 / 黄 / 黑', font=f0, fill=(238, 222, 186))
d.text((30, 60), '原为圣/魂灵金白，按你的要求改为红黄黑。形状仍是直刺，只换色与辅粒子。',
       font=f2, fill=(150, 145, 136))

# 三阶色卡
COLORS = [
    ((255, 224, 66), '亮部 · 黄', '#FFE042  (1.00, 0.88, 0.26)'),
    ((255, 43, 13),  '主体 · 红', '#FF2B0D  (1.00, 0.17, 0.05)'),
    ((61, 23, 13),   '暗部 · 焦黑', '#3D170D  (0.24, 0.09, 0.05)'),
]
cw, ch, gap = 448, 118, 16
for i, (col, name, hexv) in enumerate(COLORS):
    x = 28 + i * (cw + gap)
    y = 100
    d.rectangle([x, y, x + cw, y + ch], fill=col, outline=(60, 58, 54))
    ty = y + ch + 8
    d.text((x + 4, ty), name, font=f1, fill=(232, 224, 206))
    d.text((x + 4, ty + 30), hexv, font=f2, fill=(140, 136, 128))

d.text((30, 300), '三阶沿光柱分布：中心亮黄 → 外缘正红 → 尾端焦黑。辅粒子：flame（橙黄） / lava（红） / ash（灰黑）。',
       font=f2, fill=(166, 158, 146))

# 特效图：裁出光柱区域再放大
src = os.path.join(OUT, 'v2_爆裂黎明_直刺.png')
im = Image.open(src).convert('RGB')
crop = im.crop((430, 210, 860, 360)).resize((1360, 480), Image.LANCZOS)
img.paste(crop, (28, 350))
d.rectangle([28, 350, 28 + 1360 - 1, 350 + 480 - 1], outline=(52, 50, 48))

d.text((30, 840), '点云预览为近似；游戏内 dust 有贴图与飘动，实际更连贯。', font=f2, fill=(118, 114, 108))

p = os.path.join(OUT, 'v2_爆裂黎明_红黄黑.png')
img.save(p)
print('->', p, img.size)
