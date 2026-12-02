# -*- coding: utf-8 -*-
"""把改前/改后的粒子云渲染拼成一张对比图。"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SRC = Path(r'D:/数据包/outputs/坠梦_特效预览_20261130')
OUT = SRC / '特效改造_对比.png'
CELL = (470, 328)
GAP = 14
TOP = 144
PAD = 22

ROWS = [
    ('余响 · 剑 t3', '余响施法.png', '余响_改后.png', '地面术阵涟漪'),
    ('民谣 · 斧 t3', '民谣_改前.png', '民谣_改后.png', '三层横扫弧'),
    ('破晓 · 弩 t4', '破晓_改前.png', '破晓_侧视.png', '向前 3.6 格的刺线'),
    ('熔毁 · 剑 t4', '熔毁_改前.png', '熔毁_改后.png', '径向爆发条纹'),
    ('肉盾 · 胸甲 t4', None, '肉盾_改后.png', '受击时贴身光壳'),
]


def main():
    cols = 2
    w = PAD * 2 + CELL[0] * cols + GAP
    h = TOP + len(ROWS) * (CELL[1] + GAP + 6) + PAD
    img = Image.new('RGB', (w, h), '#131211')
    d = ImageDraw.Draw(img)
    try:
        title = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 30)
        mid = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc', 20)
        small = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 15)
    except OSError:
        title = mid = small = None

    d.text((PAD + 4, 22), '装备特效改造前后对比', font=title, fill='#f0dcb4')
    d.text((PAD + 4, 62), '8 种形状库 · 10 处接入 · 粒子按局部坐标画出形状，不再在胸口撒粉',
           font=small, fill='#8d887e')
    d.text((PAD + 4, 84), '离线点云近似；游戏内 dust 贴图与飘动会比这更连贯、更柔',
           font=small, fill='#6f6a62')
    d.line([PAD, 112, w - PAD, 112], fill='#2c2a26', width=1)

    for i, (name, before, after, note) in enumerate(ROWS):
        y = TOP + i * (CELL[1] + GAP + 6)
        d.text((PAD + 4, y - 24), name, font=mid, fill='#d9c79c')
        for j, f in enumerate((before, after)):
            x = PAD + j * (CELL[0] + GAP)
            if f is None:
                d.rectangle([x, y, x + CELL[0], y + CELL[1]], fill='#1b1917')
                d.text((x + 16, y + CELL[1] // 2 - 24), '改前：零粒子', font=mid, fill='#5d5850')
                d.text((x + 16, y + CELL[1] // 2 + 4), note, font=small, fill='#6f6a62')
                continue
            p = SRC / f
            if not p.is_file():
                d.rectangle([x, y, x + CELL[0], y + CELL[1]], fill='#1b1917')
                d.text((x + 16, y + 20), f'缺少 {f}', font=small, fill='#7a4a4a')
                continue
            tile = Image.open(p).convert('RGB').resize(CELL, Image.Resampling.LANCZOS)
            img.paste(tile, (x, y))
            d.text((x + 8, y + CELL[1] - 24), '改前' if j == 0 else '改后 · ' + note,
                   font=small, fill='#e8d3a8')

    img.save(OUT)
    print(OUT, img.size)


if __name__ == '__main__':
    main()
