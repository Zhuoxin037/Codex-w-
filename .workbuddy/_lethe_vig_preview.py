# -*- coding: utf-8 -*-
"""残念屏罩 · 三联对比预览（常态 / 只加屏罩 / 屏罩+darkness）"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

VIG = r'D:\数据包\fallendream_rp_完整版\assets\fallendream\textures\font\vignette_lethe.png'
OUT = r'D:\数据包\outputs\坠梦_特效预览_20261130'
os.makedirs(OUT, exist_ok=True)

W, H = 800, 450

_FP = r'C:\Windows\Fonts\msyh.ttc'
_cache = {}


def _f(size):
    if size not in _cache:
        try:
            from PIL import ImageFont
            _cache[size] = ImageFont.truetype(_FP, size)
        except Exception:
            _cache[size] = None
    return _cache[size]


def scene():
    """昏暗林间：远雾 + 三层树影 + 少量地面，刻意干净，别让噪点盖住压边。"""
    r = random.Random(20261201)
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        f = y / H
        d.line([(0, y), (W, y)],
               fill=(int(20 + 30 * f), int(28 + 34 * f), int(24 + 26 * f)))
    # 远景雾带
    fog = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    df = ImageDraw.Draw(fog)
    df.ellipse([-200, H * 0.52, W + 200, H * 1.05], fill=(56, 70, 60, 90))
    fog = fog.filter(ImageFilter.GaussianBlur(28))
    im = Image.alpha_composite(im.convert('RGBA'), fog).convert('RGB')
    # 树影三层
    for layer, alpha, blur in ((0, 46, 3.4), (1, 88, 2.0), (2, 150, 0.8)):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        base = int(H * (0.28 + 0.11 * layer))
        for i in range(16):
            x = int(r.uniform(-50, W + 50))
            tw = int(r.uniform(7, 18) + layer * 9)
            dl.rectangle([x, base - int(r.uniform(30, 160)), x + tw, H],
                         fill=(8 + layer * 7, 12 + layer * 9, 10 + layer * 7, alpha))
        im = Image.alpha_composite(im.convert('RGBA'),
                                   lay.filter(ImageFilter.GaussianBlur(blur))).convert('RGB')
    # 一点地面积水反光
    d = ImageDraw.Draw(im)
    d.ellipse([W * 0.30, H * 0.80, W * 0.72, H * 0.94], fill=(34, 44, 44))
    im = im.filter(ImageFilter.GaussianBlur(0.7))
    return im.convert('RGBA')


def darken(im, k=0.62):
    """粗模拟 darkness: 整体压暗 + 去一点饱和。"""
    a = ImageEnhance.Brightness(im.convert('RGB')).enhance(k)
    a = ImageEnhance.Color(a).enhance(0.82)
    return a.convert('RGBA')


vig = Image.open(VIG).convert('RGBA').resize((W, H), Image.LANCZOS)
base = scene()
p1 = base
p2 = Image.alpha_composite(base, vig)
p3 = Image.alpha_composite(darken(base), vig)

keys = [(p1, '① 常态'), (p2, '② 残念：只加屏罩'), (p3, '③ 残念：屏罩 + darkness（游戏里就是这层）')]
pad, top = 20, 78
canvas = Image.new('RGB', (pad * 4 + W * 3, top + H + 24), (20, 18, 24))
for i, (img, label) in enumerate(keys):
    x = pad + i * (W + pad)
    canvas.paste(img.convert('RGB'), (x, top))
    d = ImageDraw.Draw(canvas)
    d.rectangle([x, top, x + W - 1, top + H - 1], outline=(60, 54, 66))
    d.text((x + 10, top + 8), label, font=_f(17), fill=(214, 204, 220))

d = ImageDraw.Draw(canvas)
d.text((pad, 20), '沉溺忘川彼岸 · 「残念」屏罩  资源包贴图 512×288 → 字体 U+E200 → see_through 文字层',
       font=_f(24), fill=(238, 228, 242))
d.text((pad, 50), '贴图中心全透明（alpha=0 直接 discard，不写深度），只在四周压紫黑；屏幕按 70° FOV / 16:9 铺满',
       font=_f(15), fill=(150, 142, 156))
p = os.path.join(OUT, '残念屏罩_三联.png')
canvas.save(p)
print('->', p)
