# -*- coding: utf-8 -*-
"""沉溺忘川彼岸 · 残念屏罩贴图生成

产出
  1) 资源包贴图 fallendream_rp_完整版/assets/fallendream/textures/font/vignette_lethe.png
     （512x288 RGBA，16:9；中心全透明，四周紫黑，带低频噪声与角落微亮）
  2) 预览 outputs/坠梦_特效预览_20261130/残念屏罩_对比.png
     （左：无残念 / 右：残念中，用来判断"微有紫黑感"的强度是否合适）

为什么是 512x288：字形会被 text_display 以 0.025 格/像素 渲染，
  k = 需要的画面高 / (288 * 0.025)，纹理按 16:9 画，屏幕按 16:9 铺满。
"""
import io, math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops

W, H = 512, 288
OUT_RP = r'D:\数据包\fallendream_rp_完整版\assets\fallendream\textures\font'
OUT_PV = r'D:\数据包\outputs\坠梦_特效预览_20261130'
os.makedirs(OUT_RP, exist_ok=True)
os.makedirs(OUT_PV, exist_ok=True)
rng = random.Random(20261201)


# ---------------------------------------------------------------- 低频噪声
def value_noise(w, h, cell, seed):
    r = random.Random(seed)
    gw, gh = w // cell + 3, h // cell + 3
    grid = [[r.random() for _ in range(gw)] for _ in range(gh)]
    out = [[0.0] * w for _ in range(h)]
    for y in range(h):
        fy = y / cell
        y0 = int(fy)
        ty = fy - y0
        ty = ty * ty * (3 - 2 * ty)
        row0, row1 = grid[y0], grid[y0 + 1]
        for x in range(w):
            fx = x / cell
            x0 = int(fx)
            tx = fx - x0
            tx = tx * tx * (3 - 2 * tx)
            a = row0[x0] * (1 - tx) + row0[x0 + 1] * tx
            b = row1[x0] * (1 - tx) + row1[x0 + 1] * tx
            out[y][x] = a * (1 - ty) + b * ty
    return out


n_big = value_noise(W, H, 46, 11)     # 大团块
n_mid = value_noise(W, H, 16, 22)     # 中等絮状
n_fin = value_noise(W, H, 4, 33)      # 细颗粒

# 颜色：紫黑，越靠边越浓，角落再压一点亮紫
C_CORE = (14, 6, 24)
C_MID = (30, 10, 46)
C_EDGE = (46, 14, 66)
C_GLOW = (104, 38, 132)

img = Image.new('RGBA', (W, H))
px = img.load()
for y in range(H):
    ny = (y + 0.5 - H / 2) / (H / 2)
    for x in range(W):
        nx = (x + 0.5 - W / 2) / (W / 2)
        r = math.sqrt(nx * nx + ny * ny)

        # 主渐变：r 0.58 起亮，1.30 到顶
        t = (r - 0.58) / 0.72
        t = 0.0 if t < 0 else (1.0 if t > 1 else t)
        t = t * t * (3 - 2 * t)
        # 角落加强
        c = (r - 1.02) / 0.42
        c = 0.0 if c < 0 else (1.0 if c > 1 else c)
        c = c * c * (3 - 2 * c)

        # 噪声：让边界不是完美圆（大块位移 + 中等絮 + 细颗粒）
        wob = (n_big[y][x] - 0.5) * 0.30 + (n_mid[y][x] - 0.5) * 0.16
        t = max(0.0, min(1.0, t + wob * 0.55))
        a = t * 150 + c * 52
        # 絮状丝缕：中等噪声局部压一点
        a *= 0.82 + 0.32 * n_mid[y][x]
        a += (n_fin[y][x] - 0.5) * 6.0

        # 颜色插值
        f = t
        rr = C_CORE[0] + (C_MID[0] - C_CORE[0]) * f
        gg = C_CORE[1] + (C_MID[1] - C_CORE[1]) * f
        bb = C_CORE[2] + (C_MID[2] - C_CORE[2]) * f
        rr += (C_EDGE[0] - rr) * c * 0.8
        gg += (C_EDGE[1] - gg) * c * 0.8
        bb += (C_EDGE[2] - bb) * c * 0.8
        # 角落微亮紫（只在最外）
        g = max(0.0, c - 0.45) * 1.4
        rr += (C_GLOW[0] - rr) * g * 0.35
        gg += (C_GLOW[1] - gg) * g * 0.35
        bb += (C_GLOW[2] - bb) * g * 0.35

        px[x, y] = (int(rr), int(gg), int(bb), int(max(0.0, min(230.0, a))))

# 极轻微模糊，避免硬噪点
img = img.filter(ImageFilter.GaussianBlur(0.6))
img.save(os.path.join(OUT_RP, 'vignette_lethe.png'))
print('贴图 ->', os.path.join(OUT_RP, 'vignette_lethe.png'))

# 中心完全透明（模糊会渗一点进去，重新压平）
p2 = img.load()
for y in range(H):
    ny = (y + 0.5 - H / 2) / (H / 2)
    for x in range(W):
        nx = (x + 0.5 - W / 2) / (W / 2)
        if math.sqrt(nx * nx + ny * ny) < 0.52:
            r0, g0, b0, _ = p2[x, y]
            p2[x, y] = (r0, g0, b0, 0)
img.save(os.path.join(OUT_RP, 'vignette_lethe.png'))

# ---------------------------------------------------------------- 预览合成
def fake_scene(w, h, seed=7):
    """假装是昏暗林间：深绿黑渐变 + 噪点 + 一点中景轮廓。"""
    r = random.Random(seed)
    s = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(s)
    for y in range(h):
        f = y / h
        col = (int(16 + 26 * f), int(24 + 30 * f), int(20 + 22 * f))
        d.line([(0, y), (w, y)], fill=col)
    # 远处几层树影
    for layer, alpha in ((0, 60), (1, 110), (2, 170)):
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        base = int(h * (0.30 + 0.12 * layer))
        for i in range(14):
            x = int(r.uniform(-40, w + 40))
            tw = int(r.uniform(10, 26) + layer * 10)
            dl.rectangle([x, base - int(r.uniform(40, 150)), x + tw, h],
                         fill=(10 + layer * 6, 14 + layer * 8, 12 + layer * 6, alpha))
        lay = lay.filter(ImageFilter.GaussianBlur(1.2 + layer))
        s = Image.alpha_composite(s.convert('RGBA'), lay).convert('RGB')
    # 噪点
    noise = Image.effect_noise((w, h), 18).convert('L')
    s = ImageChops.add(s, Image.merge('RGB', (noise, noise, noise)), scale=1, offset=-128)
    return s.convert('RGBA')


vw, vh = 960, 540
scene = fake_scene(vw, vh)
over = img.resize((vw, vh), Image.LANCZOS)
right = Image.alpha_composite(scene, over)

pad, top = 24, 84
canvas = Image.new('RGB', (pad * 3 + vw * 2, vh + top + 26), (22, 20, 26))
canvas.paste(scene.convert('RGB'), (pad, top))
canvas.paste(right.convert('RGB'), (pad * 2 + vw, top))

d = ImageDraw.Draw(canvas)
try:
    from PIL import ImageFont
    fp = r'C:\Windows\Fonts\msyh.ttc'
    f0 = ImageFont.truetype(fp, 26)
    f1 = ImageFont.truetype(fp, 18)
except Exception:
    f0 = f1 = None
d.text((pad, 22), '沉溺忘川彼岸 · 「残念」屏罩（资源包贴图 + see_through 文字层）', font=f0, fill=(236, 226, 240))
d.text((pad, 56), '左：常态　右：残念中（+darkness）　—— 只看四周压色，中心必须保持干净', font=f1, fill=(150, 142, 156))
d.text((pad + 12, top + 12), '残念前', font=f1, fill=(200, 190, 205))
d.text((pad * 2 + vw + 12, top + 12), '残念中', font=f1, fill=(200, 190, 205))

p = os.path.join(OUT_PV, '残念屏罩_对比.png')
canvas.save(p)
print('对比图 ->', p)
