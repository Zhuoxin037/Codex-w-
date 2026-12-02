# -*- coding: utf-8 -*-
"""把 dream_service_rooms.py 的 merchant_decor 换成开放式市集街版本。"""
import io
import shutil
from pathlib import Path

SRC = Path("D:/数据包/地图设计/甜梦回廊_密林_20261119/dream_service_rooms.py")

NEW = '''# ------------------------------------------------------------------ 行商
# 2026-11-30 v4：拆掉「大厅里再砌一间小店」的双层墙，改成开放式市集街。
# 依据是 MC 市集摊位的通行做法：两格深柜台 + 后墙三层堆货 + 平棚带滴水檐 +
# 垂幡 + 棚下吊灯，四个摊位把 25x25 的房间填满，中央只留五格宽十字走道。
# 配色锁死三主色（灰凝灰地面 / 暖白砂岩台面 / 深橡木框架）+ 每摊一色布，不再出现紫蓝大块。

STALL = {(1, 1): ("orange", "red"),
         (1, -1): ("red", "orange"),
         (-1, 1): ("yellow", "brown"),
         (-1, -1): ("brown", "yellow")}


def stall(b, sx, sz, dyed, trim):
    """一个靠墙摊位。v 是离墙深度 0..7，u 是沿墙 0..6。"""
    face = "west" if sx > 0 else "east"

    def P(u, v, y):
        return (sx * (11 - v), y, sz * (5 + u))

    # 两端立柱：把摊位门面框出来，也让墙看起来有进深
    for u in (0, 6):
        b.box(P(u, 4, 1), P(u, 4, 6), "stripped_dark_oak_log[axis=y]")

    # 后墙货架 —— 底层木桶，中层杂货交错，隔板，顶层小物
    goods = ("barrel[facing=up]", f"chiseled_bookshelf[facing={face}]",
             "decorated_pot", f"chest[facing={face}]", "barrel[facing=up]")
    for u in range(7):
        b.set(*P(u, 0, 1), "barrel[facing=up]")
        b.set(*P(u, 0, 2), goods[(u + (0 if sz > 0 else 2)) % len(goods)])
        b.set(*P(u, 0, 3), "dark_oak_slab[type=top]")
        b.set(*P(u, 0, 4), ("flower_pot", "decorated_pot", "potted_fern")[u % 3])

    # 柜台：贴 v=3，深木柜身 + 暖白台面 + 台面小物
    b.box(P(0, 3, 1), P(6, 3, 1), "dark_oak_planks")
    b.box(P(0, 3, 2), P(6, 3, 2), "smooth_sandstone")
    for u, item in ((1, "flower_pot"), (3, "decorated_pot"), (5, "lantern")):
        b.set(*P(u, 3, 3), item)

    # 柜台前的等候毯（两格深，压在地面表层）
    b.box(P(0, 7, 1), P(6, 4, 1), f"{dyed}_carpet")

    # 棚：靠墙半段高一格，前沿压下来，最外一格做滴水檐
    b.box(P(0, 0, 7), P(6, 2, 7), "dark_oak_planks")
    b.box(P(0, 3, 6), P(6, 4, 6), "dark_oak_planks")
    b.box(P(0, 5, 6), P(6, 5, 6), f"dark_oak_stairs[facing={face},half=bottom]")
    # 棚下沿垂幡：两格布，一眼能认出这摊卖什么色系
    for u in (1, 2, 5, 6):
        b.set(*P(u, 5, 5), f"{dyed}_wool")
        b.set(*P(u, 5, 4), f"{trim}_wool")

    # 棚下吊灯 + 摊前散货
    for u in (1, 5):
        b.set(*P(u, 3, 5), "lantern[hanging=true]")
    for u in (0, 6):
        b.set(*P(u, 6, 1), "barrel[facing=up]")
        b.set(*P(u, 6, 2), "spruce_slab[type=bottom]")


def merchant_decor(b, h):
    """市集街：四摊 + 十字走道 + 路口吊灯。"""
    zones(b, "polished_tuff", "smooth_sandstone")
    halls(b, "smooth_sandstone")
    # 走道中线一条深色石带，把长走道从中间劈开
    b.box((-1, 0, -12), (1, 0, 12), "polished_blackstone")
    b.box((-12, 0, -1), (12, 0, 1), "polished_blackstone")

    for (sx, sz), (dyed, trim) in STALL.items():
        stall(b, sx, sz, dyed, trim)

    # 路口中央：灰毯拼花 + 吊灯架
    b.box((-2, 1, -2), (2, 1, 2), "gray_carpet")
    b.box((-1, 1, -1), (1, 1, 1), "black_carpet")
    b.set(0, 9, 0, "chain[axis=y]")
    b.box((-1, 8, 0), (1, 8, 0), "dark_oak_fence")
    b.box((0, 8, -1), (0, 8, 1), "dark_oak_fence")
    b.set(0, 8, 0, "dark_oak_fence")
    for x, z in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        b.set(x, 7, z, "lantern[hanging=true]")
    b.set(0, 7, 0, "lantern[hanging=true]")

    # 四角：堆货 + 盆栽，压住空着的墙角
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = sx * 10, sz * 10
            b.box((x, 1, z), (x, 3, z), "barrel[facing=up]")
            b.set(x - sx, 1, z, "barrel[facing=up]")
            b.set(x - sx, 2, z, "spruce_slab[type=bottom]")
            b.set(x, 4, z, "decorated_pot")
            b.set(x - sx * 2, 1, z, "potted_fern")
'''

lines = io.open(SRC, encoding="utf-8").read().split("\n")
start = next(i for i, row in enumerate(lines) if row.startswith("def merchant_decor(b, h):"))
end = next(i for i, row in enumerate(lines) if row.startswith("def blackmarket_decor(b, h):"))
# 保留 blackmarket 上方的分隔注释行
while lines[end - 1].strip().startswith("#"):
    end -= 1
shutil.copy2(SRC, SRC.with_suffix(".py.bak_merchant"))
out = lines[:start] + NEW.rstrip("\n").split("\n") + ["", ""] + lines[end:]
io.open(SRC, "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("replaced lines", start + 1, "..", end, "->", len(NEW.split("\n")), "new lines")
