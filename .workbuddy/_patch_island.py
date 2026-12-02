# -*- coding: utf-8 -*-
"""把 merchant 相关段落换成「中央岛台店铺」版本。"""
import io
import shutil
from pathlib import Path

SRC = Path("D:/数据包/地图设计/甜梦回廊_密林_20261119/dream_service_rooms.py")

NEW = '''STALL = {(1, 1): ("orange", "red"), (1, -1): ("orange", "red"),
         (-1, 1): ("orange", "red"), (-1, -1): ("orange", "red")}

SHOP_GOODS = ("barrel[facing=up]", "chiseled_bookshelf[facing=south]", "decorated_pot",
              "hay_block", "chest[facing=south]", "barrel[facing=up]",
              "flower_pot", "pumpkin")


def shop_shelves(b):
    """四面墙三级阶梯货架：贴墙高柜 → 中层 → 矮台，中间走道只留五格。

    门洞（|坐标| <= 4）整段留空，货架不挡任何一扇门。
    """
    for side in (-1, 1):
        for o in range(-11, 12):
            if abs(o) <= 4:
                continue
            face = "south" if side < 0 else "north"
            # 贴墙高柜
            b.set(o, 1, side * 11, "barrel[facing=up]")
            b.set(o, 2, side * 11, SHOP_GOODS[o % len(SHOP_GOODS)])
            b.set(o, 3, side * 11, "dark_oak_slab[type=top]")
            b.set(o, 4, side * 11, "decorated_pot" if o % 4 else "flower_pot")
            # 中层
            b.set(o, 1, side * 10, "barrel[facing=up]")
            b.set(o, 2, side * 10, SHOP_GOODS[(o + 3) % len(SHOP_GOODS)])
            # 矮台
            b.set(o, 1, side * 9, f"chest[facing={face}]")
            # 侧墙（东西两向，同一套逻辑换轴）
            sideface = "east" if side < 0 else "west"
            b.set(side * 11, 1, o, "barrel[facing=up]")
            b.set(side * 11, 2, o, SHOP_GOODS[(o + 2) % len(SHOP_GOODS)])
            b.set(side * 11, 3, o, "dark_oak_slab[type=top]")
            b.set(side * 11, 4, o, "decorated_pot" if o % 4 else "flower_pot")
            b.set(side * 10, 1, o, "barrel[facing=up]")
            b.set(side * 10, 2, o, SHOP_GOODS[(o + 5) % len(SHOP_GOODS)])
            b.set(side * 9, 1, o, f"chest[facing={sideface}]")


def shop_island(b):
    """中央 7x7 柜台岛：实心柜身、石台面、四角撑柱、独立顶棚、棚下吊灯。"""
    b.box((-3, 1, -3), (3, 1, 3), "dark_oak_planks")
    b.box((-3, 2, -3), (3, 2, 3), "polished_tuff")
    # 台面货：中心和四向各一样，边角小罐
    b.set(0, 3, 0, "cake")
    for x, z in ((2, 0), (-2, 0), (0, 2), (0, -2)):
        b.set(x, 3, z, "barrel[facing=up]")
    for x, z in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        b.set(x, 3, z, "decorated_pot")
    # 四角柱
    for x in (-3, 3):
        for z in (-3, 3):
            b.box((x, 3, z), (x, 5, z), "stripped_dark_oak_log[axis=y]")
    # 顶棚 + 一圈滴水檐
    b.box((-3, 6, -3), (3, 6, 3), "dark_oak_planks")
    for i in (-4, 4):
        b.box((i, 6, -4), (i, 6, 4), f"dark_oak_stairs[facing={'east' if i < 0 else 'west'},half=bottom]")
        b.box((-4, 6, i), (4, 6, i), f"dark_oak_stairs[facing={'south' if i < 0 else 'north'},half=bottom]")
    b.set(-4, 6, -4, "dark_oak_planks")
    b.set(4, 6, -4, "dark_oak_planks")
    b.set(-4, 6, 4, "dark_oak_planks")
    b.set(4, 6, 4, "dark_oak_planks")
    # 棚下吊灯
    for x, z in ((0, 0), (2, 0), (-2, 0), (0, 2), (0, -2)):
        b.set(x, 5, z, "lantern[hanging=true]")


def merchant_decor(b, h):
    """中央岛台店铺：四面满货架，中间一座带顶棚的柜台岛，人绕着岛走。"""
    # 地面：整间灰石，岛台周围一圈暖色广场，四向门各引一条石道
    b.box((-11, 0, -11), (11, 0, 11), "polished_tuff")
    b.box((-4, 0, -4), (4, 0, 4), "smooth_sandstone")
    b.box((-1, 0, -11), (1, 0, -5), "smooth_sandstone")
    b.box((-1, 0, 5), (1, 0, 11), "smooth_sandstone")
    b.box((-11, 0, -1), (-5, 0, 1), "smooth_sandstone")
    b.box((5, 0, -1), (11, 0, 1), "smooth_sandstone")
    # 走道外侧压一圈深石收边，避免灰地铺满没有边际
    b.box((-11, 0, -11), (11, 0, -11), "polished_blackstone")
    b.box((-11, 0, 11), (11, 0, 11), "polished_blackstone")
    b.box((-11, 0, -11), (-11, 0, 11), "polished_blackstone")
    b.box((11, 0, -11), (11, 0, 11), "polished_blackstone")

    shop_shelves(b)
    shop_island(b)

    # 四角：地毯 + 堆货，把墙角填住
    for sx in (-1, 1):
        for sz in (-1, 1):
            b.box((sx * 7, 1, sz * 7), (sx * 6, 1, sz * 6), "gray_carpet")
            b.set(sx * 8, 1, sz * 8, "barrel[facing=up]")
            b.set(sx * 8, 2, sz * 8, "spruce_slab[type=bottom]")
            b.set(sx * 7, 1, sz * 8, "flower_pot")

    # 墙脚壁灯：每面墙两盏，照亮货架正面
    for side in (-1, 1):
        for o in (-8, 8):
            b.set(o, 3, side * 12, f"wall_torch[facing={'south' if side < 0 else 'north'}]")
            b.set(side * 12, 3, o, f"wall_torch[facing={'east' if side < 0 else 'west'}]")
'''

lines = io.open(SRC, encoding="utf-8").read().split("\n")
start = next(i for i, row in enumerate(lines) if row.startswith("STALL = {"))
end = next(i for i, row in enumerate(lines) if row.startswith("def blackmarket_decor(b, h):"))
while lines[end - 1].strip().startswith("#"):
    end -= 1
shutil.copy2(SRC, SRC.with_suffix(".py.bak_island"))
out = lines[:start] + NEW.rstrip("\n").split("\n") + ["", ""] + lines[end:]
io.open(SRC, "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("replaced", start + 1, "..", end)
