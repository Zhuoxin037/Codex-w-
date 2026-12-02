# -*- coding: utf-8 -*-
"""8+2 种形状一览表。"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SRC = Path(r'D:/数据包/outputs/坠梦_特效预览_20261130')
OUT = SRC / '形状库一览.png'
CELL = (360, 251)
GAP = 12
TOP = 108
PAD = 20
COLS = 5

ITEMS = [
    ('s_arc', 'arc 横斩弧', '剑 · 近战挥砍'),
    ('s_sweep', 'sweep 大横扫', '斧 · 范围攻击'),
    ('s_burst', 'burst 爆发', '伤害 · 爆燃'),
    ('s_lance', 'lance 直刺', '弩 · 远程弹道'),
    ('s_pillar', 'pillar 蓄力柱', '位移 · 升腾'),
    ('s_ring', 'ring 地面环', '法阵 · 召唤'),
    ('s_dome', 'dome 护罩', '自身增益'),
    ('s_orbit', 'orbit 环绕', '法球 · 持续'),
    ('s_veil', 'veil 护体壳', '盔甲 · 受击'),
    ('s_ripple', 'ripple 涟漪', '治疗 · 领域'),
]


def main():
    rows = (len(ITEMS) + COLS - 1) // COLS
    w = PAD * 2 + CELL[0] * COLS + GAP * (COLS - 1)
    h = TOP + rows * (CELL[1] + 30) + PAD
    img = Image.new('RGB', (w, h), '#131211')
    d = ImageDraw.Draw(img)
    try:
        title = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 30)
        small = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 15)
        mid = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 17)
    except OSError:
        title = small = mid = None
    d.text((PAD + 4, 22), '通用特效库 · 10 种形状', font=title, fill='#f0dcb4')
    d.text((PAD + 4, 60), '每种 5 档稀有度配色（灰白 / 青蓝 / 青绿 / 金 / 暗红），t2 起自带音效',
           font=small, fill='#8d887e')
    d.text((PAD + 4, 80), '同一形状换档只换密度与颜色，骨架一致，所以整包观感统一',
           font=small, fill='#6f6a62')
    for i, (stem, name, use) in enumerate(ITEMS):
        c, r = i % COLS, i // COLS
        x = PAD + c * (CELL[0] + GAP)
        y = TOP + r * (CELL[1] + 30)
        p = SRC / f'{stem}.png'
        if p.is_file():
            img.paste(Image.open(p).convert('RGB').resize(CELL, Image.Resampling.LANCZOS), (x, y))
        else:
            d.rectangle([x, y, x + CELL[0], y + CELL[1]], fill='#1b1917')
        d.text((x + 6, y + CELL[1] + 4), name, font=mid, fill='#e6d3a9')
        d.text((x + 6 + (110 if mid else 100), y + CELL[1] + 6), use, font=small, fill='#7d776d')
    img.save(OUT)
    print(OUT, img.size)


if __name__ == '__main__':
    main()
