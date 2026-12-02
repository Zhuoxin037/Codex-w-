"""One complete architectural plan per service, shared by both floors."""
from architecture import Build, radius
from dream_feedback import G
from dream_feedback_rooms import item_room
from forest_new_interiors import interiors


# Floor, lower wall, upper wall, framing, ceiling, trim, and ceiling height.
MATERIALS = {
    "safe": ("spruce_planks", "mud_bricks", "stripped_spruce_wood", "dark_oak_log", "spruce_planks", "spruce_stairs", 8),
    "forge": ("polished_andesite", "deepslate_bricks", "tuff_bricks", "chiseled_tuff_bricks", "polished_deepslate", "deepslate_brick_stairs", 10),
    "astrology": ("polished_tuff", "polished_blackstone_bricks", "calcite", "waxed_oxidized_cut_copper", "polished_blackstone", "polished_tuff_stairs", 11),
    "gamble": ("dark_oak_planks", "red_terracotta", "brown_terracotta", "stripped_dark_oak_log", "dark_oak_planks", "dark_oak_stairs", 8),
    "rental": ("spruce_planks", "stone_bricks", "stripped_spruce_wood", "spruce_log", "spruce_planks", "spruce_stairs", 9),
    "merchant": ("smooth_sandstone", "polished_tuff", "packed_mud", "stripped_dark_oak_log", "spruce_planks", "smooth_sandstone_stairs", 9),
    "blackmarket": ("polished_blackstone", "deepslate_bricks", "gray_terracotta", "chiseled_polished_blackstone", "deepslate_tiles", "polished_blackstone_stairs", 9),
    "item_room": ("tuff_bricks", "polished_tuff", "prismarine_bricks", "cut_copper", "dark_prismarine", "dark_prismarine_stairs", 10),
}


def rooms(pack):
    features = dict(interiors())
    features["safe"] = ()
    features["merchant"] = ()   # 行商整间改由 furnish/merchant_decor 自绘，不再叠 forest_new_interiors 的旧店内饰
    features["item_room"] = item_room()
    for kind, materials in MATERIALS.items():
        pack.mc(G + f"shell/service/{kind}", *building(kind, materials))
        pack.mc(G + f"detail/service/{kind}", *features[kind], *furnish(kind))
        for variant in range(3):
            pack.mc(G + f"shell/{kind}_{variant}", f"function {G}shell/service/{kind}")
            pack.mc(G + f"detail/{kind}_{variant}", f"function {G}detail/service/{kind}")


def building(kind, materials):
    ground, base, wall, beam, ceiling, stairs, height = materials
    soul_torch = "soul_wall_torch" if kind in ("blackmarket", "astrology") else "wall_torch"
    r = radius(kind)
    b = Build(relative=True)
    b.box((-r, -1, -r), (r, 0, r), ground)
    b.box((-r, height, -r), (r, height + 1, r), ceiling)
    b.shell(-r, r, 1, height - 1, -r, r, wall)
    b.shell(-r, r, 1, 2, -r, r, base)
    b.shell(-r + 1, r - 1, 0, 0, -r + 1, r - 1, base)
    for side in (-1, 1):
        wall_edge = side * (r - 1)
        b.box((-r + 1, height - 1, wall_edge), (r - 1, height - 1, wall_edge), along(beam, "x"))
        b.box((wall_edge, height - 1, -r + 1), (wall_edge, height - 1, r - 1), along(beam, "z"))
    # Naves and alcoves flank a clear approach to all four possible doors.
    for side in (-1, 1):
        for offset in (-10, -6, 6, 10):
            for x, z in ((side * 12, offset), (offset, side * 12)):
                b.box((x, 1, z), (x, height - 2, z), beam)
                b.set(x, 1, z, base)
        for offset in (-5, 5):
            panel(b, side, offset, height, base, beam, kind in ("blackmarket", "astrology"))
    if kind in ("safe", "rental", "merchant"):
        for x in (-10, -5, 5, 10):
            b.box((x, height - 2, -12), (x, height - 2, 12), along(beam, "z"))
        for z in (-9, 0, 9):
            b.box((-12, height - 1, z), (12, height - 1, z), along(beam, "x"))
    elif kind in ("astrology", "item_room"):
        for ring, dy in ((11, 2), (8, 1), (5, 0)):
            b.shell(-ring, ring, height - dy, height - dy, -ring, ring, beam)
        for x, z in ((0, 0), (-5, -5), (5, -5), (-5, 5), (5, 5)):
            b.set(x, height, z, "pearlescent_froglight")
    else:
        for z in (-8, -4, 4, 8):
            b.box((-12, height - 2, z), (12, height - 2, z), beam)
            for side in (-1, 1):
                b.set(side * 11, height - 3, z, stairs + f"[facing={'east' if side < 0 else 'west'},half=top]")
    for x in (-8, 0, 8):
        for z in (-8, 0, 8):
            b.set(x, height - 4, z, "light[level=15]")
    # 2026-11-30：统一的墙面壁灯、顶棚十字梁与地面描边，避免大片平墙/平顶。
    torch = "soul_wall_torch" if kind in ("blackmarket", "astrology") else "wall_torch"
    for side in (-1, 1):
        for offset in (-8, 8):
            b.set(side * 12, height - 4, offset, torch + f"[facing={'west' if side > 0 else 'east'}]")
            b.set(offset, height - 4, side * 12, torch + f"[facing={'north' if side > 0 else 'south'}]")
    for offset in (-6, 6):
        b.box((-12, height - 1, offset), (12, height - 1, offset), along(beam, "x"))
        b.box((offset, height - 1, -12), (offset, height - 1, 12), along(beam, "z"))
    # 地面两道嵌线 + 檐下石带：让平墙和平地有横向分层。
    b.shell(-r + 2, r - 2, 0, 0, -r + 2, r - 2, base)
    b.shell(-6, 6, 0, 0, -6, 6, base)
    b.box((-r + 1, height - 2, -r + 1), (r - 1, height - 2, -r + 1), along(beam, "x"))
    b.box((-r + 1, height - 2, r - 1), (r - 1, height - 2, r - 1), along(beam, "x"))
    b.box((-r + 1, height - 2, -r + 1), (-r + 1, height - 2, r - 1), along(beam, "z"))
    b.box((r - 1, height - 2, -r + 1), (r - 1, height - 2, r - 1), along(beam, "z"))
    frame(b, materials, ACCENT[kind][0], torch=soul_torch)
    return b.lines


def along(material, axis):
    return material + f"[axis={axis}]" if material.endswith("_log") else material


def panel(b, side, offset, height, base, beam, soul):
    for transpose in (False, True):
        def pos(along, y, inset):
            return (inset * side, y, along) if transpose else (along, y, inset * side)

        b.box(pos(offset - 1, 2, 13), pos(offset + 1, height - 3, 13), base)
        b.box(pos(offset - 1, height - 3, 12), pos(offset + 1, height - 3, 12), beam)
        b.set(*pos(offset, height - 4, 12), "chain[axis=y]")
        lamp = "soul_lantern" if soul else "lantern"
        b.set(*pos(offset, height - 5, 12), lamp + "[hanging=true]")


HALL = {"safe": "spruce_planks", "forge": "polished_andesite", "astrology": "polished_tuff",
        "gamble": "dark_oak_planks", "rental": "spruce_planks", "merchant": "polished_blackstone",
        "blackmarket": "deepslate_tiles", "item_room": "tuff_bricks"}

MEDALLION = {"safe": ("brown", "red", "brown"), "forge": ("black", "gray", "black"),
             "astrology": ("blue", "purple", "blue"), "gamble": ("black", "red", "black"),
             "rental": ("gray", "light_gray", "gray"), "merchant": ("gray", "black", "gray"),
             "blackmarket": ("gray", "black", "gray"), "item_room": ("black", "red", "black")}

RAIL = {"safe": ("spruce_slab[type=bottom]", ("potted_fern", "lantern", "decorated_pot")),
        "forge": ("polished_deepslate_slab[type=bottom]", ("lantern", "potted_dead_bush", "barrel[facing=up]")),
        "astrology": ("polished_tuff_slab[type=bottom]", ("lantern", "amethyst_block", "decorated_pot")),
        "gamble": ("dark_oak_slab[type=bottom]", ("lantern", "potted_crimson_fungus", "decorated_pot")),
        "rental": ("spruce_slab[type=bottom]", ("lantern", "potted_fern", "decorated_pot")),
        "merchant": ("spruce_slab[type=bottom]", ("lantern", "flower_pot", "decorated_pot")),
        "blackmarket": ("polished_blackstone_slab[type=bottom]", ("soul_lantern", "decorated_pot", "gilded_blackstone")),
        "item_room": ("polished_tuff_slab[type=bottom]", ("lantern", "amethyst_cluster[facing=up]", "decorated_pot"))}


def furnish(kind):
    b = Build(relative=True)
    builders = {"safe": hearth, "forge": chimney, "astrology": observatory, "gamble": gaming,
                "rental": racks, "merchant": aisle, "blackmarket": vault, "item_room": gallery}
    if kind != "merchant":          # 行商整间由 merchant_decor 自绘，不叠十字道与旧售货台座
        halls(b, HALL[kind])
        builders[kind](b)
    DECOR[kind](b, MATERIALS[kind][-1])
    if kind != "merchant":          # 行商整面墙被摊位占满，再贴一条齐眼木架会打架
        mat, items = RAIL[kind]
        for side in "nsew":
            wall_rail(b, side, 4, mat, items)
        medallion(b, *MEDALLION[kind])
    return b.lines


# ---------------------------------------------------------------- 陈设层
# 2026-11-30 v3：25x25、层高 8~11 的大房间只在外圈摆东西，中间必然是空地。
# 这一版改成「把房间切成四个 9x9 的使用区」：
#   ① 地面：四个象限各铺一种地面/地毯，中间十字走廊留通道，一眼能看出分区；
#   ② 墙面：只留 2 根壁柱 + 踢脚带 + 檐口，不再满墙乱贴，改成整面嵌入式壁龛；
#   ③ 每个象限一套完整组合（柜台 + 台面杂物 + 高柜 + 垂吊物），不再是孤零零一张桌子；
#   ④ 顶棚只留 ±8 两根主梁 + 吊灯，其余交给垂吊装饰。

ACCENT = {
    "safe": ("dark_oak_planks", "brown"),
    "forge": ("polished_blackstone", "black"),
    "astrology": ("polished_blackstone", "purple"),
    "gamble": ("stripped_dark_oak_log", "red"),
    "rental": ("spruce_log", "light_gray"),
    "merchant": ("stripped_dark_oak_log", "orange"),
    "blackmarket": ("polished_blackstone", "black"),
    "item_room": ("dark_prismarine", "red"),
}

TORCH_FACING = {"n": "south", "s": "north", "w": "east", "e": "west"}


def wp(side, along, y, inset=0):
    d = 13 - inset
    return {"n": (along, y, -d), "s": (along, y, d),
            "w": (-d, y, along), "e": (d, y, along)}[side]


def bay(sx, sz, inset=0):
    x0, x1 = (4 + inset, 12 - inset) if sx > 0 else (-12 + inset, -4 - inset)
    z0, z1 = (4 + inset, 12 - inset) if sz > 0 else (-12 + inset, -4 - inset)
    return x0, x1, z0, z1


def bay_center(sx, sz):
    return sx * 8, sz * 8


def zones(b, floor, border):
    """四个象限各铺一块地面（y=0 表层，不是加高台），中间十字留原地面。"""
    for sx in (-1, 1):
        for sz in (-1, 1):
            x0, x1, z0, z1 = bay(sx, sz)
            b.box((x0, 0, z0), (x1, 0, z1), floor)
            b.box((x0, 0, z0), (x1, 0, z0), border)
            b.box((x0, 0, z1), (x1, 0, z1), border)
            b.box((x0, 0, z0), (x0, 0, z1), border)
            b.box((x1, 0, z0), (x1, 0, z1), border)


def halls(b, mat):
    """十字走廊的地面单独铺一层，房间就有了「街 + 两侧隔间」的读法。"""
    b.box((-3, 0, -12), (3, 0, 12), mat)
    b.box((-12, 0, -3), (12, 0, 3), mat)


def zones_alt(b, first, second, border):
    for sx in (-1, 1):
        for sz in (-1, 1):
            x0, x1, z0, z1 = bay(sx, sz)
            mat = first if (sx * sz > 0) else second
            b.box((x0, 0, z0), (x1, 0, z1), mat)
            b.box((x0, 0, z0), (x1, 0, z0), border)
            b.box((x0, 0, z1), (x1, 0, z1), border)
            b.box((x0, 0, z0), (x0, 0, z1), border)
            b.box((x1, 0, z0), (x1, 0, z1), border)


def wall_rail(b, side, y, mat, items):
    """四面墙齐眼高的一条木架，隔三格放一件小物——把长墙从中间打断。"""
    for lo, hi in ((-12, -4), (4, 12)):
        b.box(wp(side, lo, y, 1), wp(side, hi, y, 1), mat)
    for a in (-12, -9, -6, 6, 9, 12):
        b.set(*wp(side, a, y + 1, 1), items[a % len(items)])


def rug(b, x0, z0, x1, z1, inner, border="gray"):
    b.box((x0, 1, z0), (x1, 1, z1), border + "_carpet")
    if x1 - x0 >= 3 and z1 - z0 >= 3:
        b.box((x0 + 1, 1, z0 + 1), (x1 - 1, 1, z1 - 1), inner + "_carpet")


def table(b, x0, z0, x1, z1, top="dark_oak_slab[type=top]", leg="dark_oak_fence"):
    for x in (x0, x1):
        for z in (z0, z1):
            b.set(x, 1, z, leg)
    b.box((x0, 2, z0), (x1, 2, z1), top)


def seat(b, x, z, face="north", mat="dark_oak_stairs"):
    b.set(x, 1, z, f"{mat}[facing={face}]")


def pile(b, x, z, layers=2, box="barrel[facing=up]", cap=None):
    for i in range(1, layers + 1):
        b.set(x, i, z, box)
    if cap:
        b.set(x, layers + 1, z, cap)


def crates(b, x0, x1, z0, z1, layers=2, cap="spruce_slab[type=bottom]"):
    for x in range(min(x0, x1), max(x0, x1) + 1):
        for z in range(min(z0, z1), max(z0, z1) + 1):
            pile(b, x, z, layers, cap=cap)


def plant(b, x, z, kind="potted_fern"):
    b.set(x, 1, z, kind)


def hung(b, x, y, z, lamp="lantern", drop=2):
    for i in range(1, drop):
        b.set(x, y - i, z, "chain[axis=y]")
    b.set(x, y - drop, z, lamp + "[hanging=true]")


def chandelier(b, h, lamp="lantern", arms="dark_oak_fence", reach=2):
    y = h - 3
    b.set(0, h - 1, 0, "chain[axis=y]")
    b.set(0, h - 2, 0, "chain[axis=y]")
    b.box((-reach, y, 0), (reach, y, 0), arms)
    b.box((0, y, -reach), (0, y, reach), arms)
    for x, z in ((0, 0), (reach, 0), (-reach, 0), (0, reach), (0, -reach)):
        b.set(x, y, z, lamp + "[hanging=true]")


def corner_lamp(b, sx, sz, h, lamp="lantern"):
    b.set(sx * 11, h - 3, sz * 11, lamp + "[hanging=true]")


def soffits(b, kind, h, skips=()):
    """四个象限各压一层夹层顶（y=h-2），把 8~11 格的挑高切成「大厅 + 四个矮龛」。
    夹层内沿加一圈收边梁，梁下挂灯。功能家具过高的象限用 skips 跳过。"""
    ceiling = MATERIALS[kind][4]
    beam = MATERIALS[kind][3]
    for sx in (-1, 1):
        for sz in (-1, 1):
            if (sx, sz) in skips:
                continue
            x0, x1, z0, z1 = bay(sx, sz)
            y = h - 2
            b.box((x0, y, z0), (x1, y, z1), ceiling)
            ez = z0 if sz > 0 else z1
            ex = x0 if sx > 0 else x1
            b.box((x0, y - 1, ez), (x1, y - 1, ez), along(beam, "x"))
            b.box((ex, y - 1, z0), (ex, y - 1, z1), along(beam, "z"))
            b.set(sx * 8, y - 1, sz * 8, "lantern[hanging=true]")


def inner_shop(b, mat="polished_blackstone", post="dark_oak_log", roof="dark_oak_planks"):
    """在 25x25 的大厅里再砌一间 19x21 的小店：四面墙到 y=6，四面开门对齐门洞，
    外面留一圈回廊。从门进来先过回廊再进店，视线被内墙截断，房间立刻不空。"""
    for plane in (-9, 9):
        for lo, hi in ((-11, -3), (3, 9)):
            b.box((plane, 1, lo), (plane, 6, hi), mat)
        b.box((plane, 5, -2), (plane, 6, 2), mat)
        for z in (-2, 2):
            b.box((plane, 1, z), (plane, 4, z), post)
    for plane in (-11, 9):
        for lo, hi in ((-9, -3), (3, 9)):
            b.box((lo, 1, plane), (hi, 6, plane), mat)
        b.box((-2, 5, plane), (2, 6, plane), mat)
        for x in (-2, 2):
            b.box((x, 1, plane), (x, 4, plane), post)
    for x in (-9, 9):
        for z in (-11, 9):
            b.box((x, 1, z), (x, 6, z), post)
    b.box((-9, 6, -11), (9, 6, 9), roof)
    for o in (-6, 0, 6):
        b.box((-9, 5, o), (9, 5, o), along(post, "x"))
        b.box((o, 5, -11), (o, 5, 9), along(post, "z"))


def low_ceiling(b, kind, y):
    """把整间压到 y 高：平顶 + 主梁 + 吊灯。25x25x9 的空场是最难看的根源，
    压到 6 格之后同样的家具会立刻显得满。"""
    beam = MATERIALS[kind][3]
    b.box((-12, y, -12), (12, y, 12), "dark_oak_planks")
    for o in (-8, -4, 4, 8):
        b.box((-12, y - 1, o), (12, y - 1, o), along(beam, "x"))
        b.box((o, y - 1, -12), (o, y - 1, 12), along(beam, "z"))
    for x, z in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
        b.set(x, y - 1, z, "chain[axis=y]")
        b.set(x, y - 2, z, "lantern[hanging=true]")


def medallion(b, outer, inner, core):
    """十字路口正中的地毯徽记——从门口看进来第一眼落在它上面。"""
    b.box((-3, 1, -3), (3, 1, 3), outer + "_carpet")
    b.box((-2, 1, -2), (2, 1, 2), inner + "_carpet")
    b.box((-1, 1, -1), (1, 1, 1), core + "_carpet")


def frame(b, mats, accent, torch="wall_torch"):
    """踢脚带 + 2 根壁柱/面 + 檐口 + 角柱 + 顶棚主梁。"""
    ground, base, wall, beam, ceiling, stairs, h = mats
    post = beam.split("[")[0]
    for side in "nsew":
        for offset in (-8, 8):
            b.box(wp(side, offset, 1, 1), wp(side, offset, h - 2, 1), accent)
            b.set(*wp(side, offset, h - 2, 1), base)
        for lo, hi in ((-13, -4), (4, 13)):
            b.box(wp(side, lo, 3, 0), wp(side, hi, 3, 0), base)
            b.box(wp(side, lo, h - 2, 0), wp(side, hi, h - 2, 0), post)
        for offset in (-11, 11):
            b.set(*wp(side, offset, h - 4, 1), f"{torch}[facing={TORCH_FACING[side]}]")
    for sx in (-1, 1):
        for sz in (-1, 1):
            b.box((sx * 12, 1, sz * 12), (sx * 12, h - 2, sz * 12), accent)
            b.set(sx * 12, h - 2, sz * 12, base)
    for offset in (-8, 8):
        b.box((-12, h - 1, offset), (12, h - 1, offset), along(beam, "x"))
        b.box((offset, h - 1, -12), (offset, h - 1, 12), along(beam, "z"))


# ------------------------------------------------------------------ 安全角落

def safe_decor(b, h):
    zones(b, "brown_carpet", "stripped_spruce_wood")
    soffits(b, "rental", h)
    soffits(b, "safe", h, skips=((-1, -1),))
    rug(b, -2, -3, 2, 11, "red", "brown")
    # +x+z 读书台：整墙书、长桌、凳、垂灯
    b.box((13, 1, 4), (13, 3, 11), "bookshelf")
    b.box((13, 4, 4), (13, 4, 11), "stripped_spruce_wood")
    b.box((12, 1, 4), (12, 1, 11), "spruce_slab[type=bottom]")
    table(b, 7, 5, 10, 6)
    b.set(8, 3, 5, "brown_candle[candles=3,lit=true]")
    b.set(9, 3, 6, "potted_fern")
    b.set(10, 3, 5, "decorated_pot")
    seat(b, 8, 4, "south")
    seat(b, 9, 7, "north")
    b.set(9, 5, 9, "chain[axis=y]")
    b.set(9, 4, 9, "lantern[hanging=true]")
    rug(b, 6, 4, 11, 7, "brown", "gray")
    # -x+z 会客：扶手椅围矮几、酒柜
    rug(b, -11, 4, -5, 10, "brown", "gray")
    seat(b, -10, 5, "south")
    seat(b, -7, 5, "south")
    seat(b, -10, 9, "north")
    seat(b, -7, 9, "north")
    table(b, -9, 7, -8, 7)
    b.set(-8, 3, 7, "lantern")
    b.set(-9, 3, 7, "potted_azalea_bush")
    b.box((-13, 1, -2), (-13, 3, 3), "bookshelf")
    b.box((-13, 1, 8), (-13, 3, 11), "barrel[facing=east]")
    b.box((-13, 4, 8), (-13, 4, 11), "spruce_slab[type=top]")
    b.set(-12, 1, 4, "potted_fern")
    b.set(-12, 1, 11, "barrel[facing=up]")
    b.set(-12, 1, 2, "lantern")
    # +x-z 储物：柴堆、箱塔、挂肉
    b.box((10, 1, -11), (11, 2, -10), "spruce_log[axis=x]")
    b.box((10, 3, -11), (11, 3, -10), "spruce_log[axis=z]")
    crates(b, 4, 6, -11, -10, 2)
    b.set(7, 1, -11, "barrel[facing=up]")
    b.set(7, 2, -11, "barrel[facing=up]")
    b.set(7, 3, -11, "spruce_slab[type=bottom]")
    b.set(8, 1, -11, "chest[facing=south]")
    b.set(9, 1, -11, "spruce_trapdoor[half=top,open=false,facing=south]")
    b.set(5, 4, -11, "chain[axis=y]")
    b.set(5, 3, -11, "lantern[hanging=true]")
    plant(b, 4, -9, "potted_dead_bush")
    # -x-z 壁炉侧：长凳、柴筐、地毯
    rug(b, -11, -11, -5, -6, "red", "brown")
    b.set(-12, 1, -7, "spruce_stairs[facing=east]")
    b.set(-12, 1, -6, "spruce_stairs[facing=east]")
    b.set(-12, 1, -5, "spruce_stairs[facing=east]")
    b.set(-11, 1, -2, "barrel[facing=up]")
    b.set(-10, 1, -2, "barrel[facing=up]")
    b.set(-10, 2, -2, "spruce_slab[type=bottom]")
    # 顶棚
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)
    chandelier(b, h, "lantern", "dark_oak_fence", 2)


# ------------------------------------------------------------------ 铸造坊

def forge_decor(b, h):
    zones(b, "deepslate_tiles", "polished_blackstone")
    soffits(b, "blackmarket", h)
    soffits(b, "forge", h, skips=((1, -1),))
    # +z 备料台（整条）
    b.box((-11, 1, 12), (11, 1, 12), "barrel[facing=north]")
    b.box((-11, 2, 12), (11, 2, 12), "polished_deepslate_slab[type=bottom]")
    for x, block in ((-11, "raw_iron_block"), (-9, "raw_copper_block"), (-7, "coal_block"),
                     (-5, "raw_gold_block"), (5, "iron_block"), (7, "copper_block"),
                     (9, "gold_block"), (11, "raw_iron_block")):
        b.set(x, 3, 12, block)
    b.set(-10, 3, 12, "grindstone[face=floor,facing=north]")
    b.set(-6, 3, 12, "smithing_table")
    b.set(6, 3, 12, "grindstone[face=floor,facing=north]")
    b.set(10, 3, 12, "smithing_table")
    b.box((-11, 4, 12), (11, 4, 12), "iron_bars")
    # +x+z 铁砧区：三只铁砧 + 淬火桶 + 料架
    rug(b, 5, 4, 11, 10, "gray", "black")
    for x, anvil in ((5, "anvil[facing=west]"), (7, "chipped_anvil[facing=west]"),
                     (9, "damaged_anvil[facing=west]")):
        b.set(x, 1, 7, "polished_deepslate")
        b.set(x, 2, 7, anvil)
    b.set(11, 1, 9, "cauldron")
    b.set(11, 1, 10, "water_cauldron[level=3]")
    b.box((13, 2, 4), (13, 5, 10), "polished_deepslate")
    for z in (4, 6, 8, 10):
        b.set(13, 3, z, "iron_bars")
        b.set(12, 4, z, "chain[axis=y]")
    b.set(6, 1, 10, "smithing_table")
    # -x+z 抛光间：长案、砂轮、皮围裙
    rug(b, -11, 5, -5, 10, "gray", "black")
    table(b, -11, 9, -7, 10, "polished_deepslate_slab[type=top]", "polished_deepslate_wall")
    b.set(-9, 3, 9, "cauldron")
    b.set(-7, 3, 10, "water_cauldron[level=3]")
    b.set(-11, 3, 9, "grindstone[face=floor,facing=south]")
    b.set(-12, 1, 6, "barrel[facing=east]")
    b.set(-12, 2, 6, "lantern")
    b.box((-13, 2, 3), (-13, 5, 3), "polished_deepslate")
    b.set(-13, 3, 3, "iron_bars")
    # +x-z 炉区：四座高炉 + 煤堆 + 料箱
    for z in (-11, -9, -7, -5):
        b.set(11, 1, z, "blast_furnace[facing=west,lit=true]")
        b.set(11, 2, z, "polished_deepslate_slab[type=bottom]")
    b.box((12, 1, -12), (12, 1, -4), "polished_deepslate")
    b.box((13, 1, -12), (13, 4, -12), "deepslate_tiles")
    b.box((5, 1, -11), (7, 1, -10), "coal_block")
    b.set(6, 2, -11, "coal_block")
    b.set(9, 1, -11, "blackstone")
    crates(b, 4, 6, -9, -8, 2, "polished_deepslate_slab[type=bottom]")
    b.set(9, 1, -9, "barrel[facing=up]")
    b.set(9, 2, -9, "barrel[facing=up]")
    # -x-z 锻炉侧（功能件区）：成品架 + 水桶 + 灯
    b.box((-13, 1, -12), (-13, 3, -6), "chiseled_tuff_bricks")
    b.box((-13, 4, -12), (-13, 4, -6), "polished_deepslate_slab[type=top]")
    b.set(-12, 1, -6, "anvil[facing=south]")
    b.box((-11, 1, -2), (-8, 1, -2), "polished_deepslate_slab[type=bottom]")
    # 顶棚：铁链吊灯
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)
    chandelier(b, h, "lantern", "chain", 2)


# ------------------------------------------------------------------ 占星室

def astrology_decor(b, h):
    zones(b, "polished_blackstone", "waxed_oxidized_cut_copper")
    soffits(b, "astrology", h, skips=((-1, -1),))
    # 中央星图（十字口 + 四个象限边沿之外的部分）
    b.box((-2, 0, 4), (2, 0, 11), "waxed_oxidized_cut_copper")
    b.box((-11, 0, -2), (11, 0, 2), "waxed_oxidized_cut_copper")
    for x, z in ((-2, 6), (2, 6), (0, 8), (-2, 10), (2, 10), (-6, 0), (6, 0), (-9, 0), (9, 0)):
        b.set(x, 0, z, "sea_lantern")
    # +x+z 浑天仪 + 星图墙
    rug(b, 5, 5, 11, 10, "purple", "blue")
    b.box((13, 2, 4), (13, 6, 10), "polished_blackstone")
    b.box((13, 3, 5), (13, 5, 9), "tinted_glass")
    for z in (5, 7, 9):
        b.set(12, 4, z, "amethyst_block")
    b.box((8, 1, 8), (9, 1, 9), "polished_blackstone")
    for x, y, z in ((8, 2, 8), (9, 2, 9), (8, 3, 9), (9, 3, 8), (8, 4, 8)):
        b.set(x, y, z, "waxed_oxidized_cut_copper")
    b.set(9, 5, 9, "pearlescent_froglight")
    b.set(5, 1, 10, "end_rod[facing=up]")
    # -x+z 占卜席：矮案、坐垫、水晶
    rug(b, -11, 4, -5, 10, "blue", "purple")
    table(b, -9, 6, -7, 8, "polished_tuff_slab[type=top]", "polished_tuff_wall")
    b.set(-8, 3, 7, "purple_candle[candles=3,lit=true]")
    b.set(-7, 3, 6, "amethyst_cluster[facing=up]")
    b.set(-9, 3, 8, "end_rod[facing=up]")
    for x, z, face in ((-10, 5, "south"), (-6, 5, "south"), (-10, 9, "north"), (-6, 9, "north")):
        seat(b, x, z, face, "polished_tuff_stairs")
    b.box((-13, 1, 4), (-13, 6, 5), "purple_wool")
    b.box((-13, 1, 9), (-13, 6, 10), "purple_wool")
    b.box((-13, 7, 3), (-13, 7, 11), "calcite")
    # +x-z 阅览：书墙 + 讲台 + 长凳
    b.box((13, 1, -11), (13, 3, -4), "bookshelf")
    b.box((13, 4, -11), (13, 4, -4), "polished_blackstone")
    b.set(12, 1, -6, "lectern[facing=west,has_book=true]")
    b.set(12, 1, -9, "lectern[facing=west,has_book=true]")
    b.box((7, 1, -11), (10, 1, -11), "polished_tuff_slab[type=top]")
    b.set(8, 2, -11, "polished_tuff_wall")
    b.set(6, 1, -11, "potted_azalea_bush")
    b.set(5, 1, -4, "amethyst_block")
    b.set(5, 2, -4, "amethyst_cluster[facing=up]")
    # -x-z 观星台（-5,-8 已有机能件）：补环形座与灯
    rug(b, -11, -11, -5, -5, "purple", "blue")
    b.box((-11, 1, -5), (-8, 1, -5), "polished_tuff_slab[type=top]")
    b.set(-9, 1, -4, "end_rod[facing=up]")
    b.set(-12, 1, -11, "potted_fern")
    # 顶棚：垂链星灯 + 紫晶
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h, "soul_lantern")
    for x, z in ((0, 8), (8, 0), (-8, 0), (0, -8)):
        hung(b, x, h - 1, z, "soul_lantern")
    b.set(0, h - 2, 0, "pearlescent_froglight")
    b.set(0, h - 1, 0, "chain[axis=y]")


# ------------------------------------------------------------------ 赌博房

def gamble_decor(b, h):
    zones_alt(b, "red_carpet", "black_carpet", "stripped_dark_oak_log")
    soffits(b, "gamble", h)
    rug(b, -2, -2, 2, 11, "red", "black")
    # +x+z 主牌桌
    rug(b, 4, 4, 11, 10, "red", "black")
    for cx in (5, 9):
        pass
    b.box((6, 1, 5), (9, 1, 9), "red_terracotta")
    for lx in (6, 9):
        for lz in (5, 9):
            b.set(lx, 1, lz, "dark_oak_fence")
    b.box((7, 2, 6), (8, 2, 8), "dark_oak_slab[type=top]")
    for x, z, face in ((5, 5, "east"), (10, 5, "west"), (5, 9, "east"), (10, 9, "west"),
                       (7, 4, "south"), (8, 10, "north")):
        b.set(x, 1, z, f"dark_oak_stairs[facing={face}]")
    b.set(7, 3, 7, "brown_candle[candles=3,lit=true]")
    b.set(8, 3, 8, "flower_pot")
    b.set(7, 3, 9, "white_carpet")
    # -x+z 轮盘桌 + 筹码
    b.box((-10, 1, 5), (-6, 1, 9), "black_terracotta")
    b.shell(-9, -7, 1, 1, 6, 8, "black_terracotta")
    b.box((-9, 2, 6), (-7, 2, 8), "dark_oak_slab[type=top]")
    b.set(-8, 3, 7, "red_candle[candles=4,lit=true]")
    for x, z, face in ((-11, 5, "east"), (-5, 5, "west"), (-11, 9, "east"), (-5, 9, "west")):
        b.set(x, 1, z, f"dark_oak_stairs[facing={face}]")
    for x, z in ((-11, 10), (-10, 10), (-10, 11)):
        b.set(x, 1, z, "gold_block")
    b.set(-11, 2, 10, "gold_block")
    # +x-z 吧台
    b.box((9, 1, -11), (12, 1, -4), "barrel[facing=west]")
    b.box((10, 2, -11), (12, 2, -4), "dark_oak_slab[type=bottom]")
    b.box((13, 1, -12), (13, 4, -4), "stripped_dark_oak_log[axis=y]")
    b.box((13, 3, -11), (13, 4, -5), "dark_oak_planks")
    b.box((13, 2, -10), (13, 2, -6), "dark_oak_slab[type=top]")
    for z in (-10, -8, -6):
        b.set(13, 3, z, "brewing_stand")
    b.set(10, 3, -5, "lantern")
    b.set(10, 3, -10, "potted_red_mushroom")
    for z in (-10, -7, -4):
        b.set(9, 1, z, "dark_oak_stairs[facing=east]")
    # -x-z 骰桌 + 酒桶
    b.box((-11, 1, -11), (-8, 1, -8), "dark_oak_planks")
    table(b, -10, -10, -9, -9, "dark_oak_slab[type=top]")
    b.set(-9, 3, -10, "white_candle[candles=1,lit=true]")
    for x, z, face in ((-12, -11, "east"), (-7, -11, "west"), (-12, -8, "east"), (-7, -8, "west")):
        b.set(x, 1, z, f"dark_oak_stairs[facing={face}]")
    crates(b, -12, -11, -6, -4, 2)
    b.set(-13, 1, -7, "barrel[facing=east]")
    b.set(-13, 2, -7, "barrel[facing=east]")
    # 顶棚
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)
    chandelier(b, h, "lantern", "dark_oak_fence", 3)


# ------------------------------------------------------------------ 租借商人

def rental_decor(b, h):
    zones(b, "spruce_planks", "stripped_spruce_wood")
    rug(b, -2, -2, 2, 11, "light_gray", "gray")
    # +x+z 试衣区：衣架、帘子、镜
    rug(b, 4, 4, 11, 10, "light_gray", "gray")
    for x, z in ((5, 5), (9, 5)):
        b.box((x, 1, z), (x, 2, z), "spruce_log[axis=y]")
        b.set(x, 3, z, "spruce_fence")
        b.box((x - 1, 4, z), (x + 1, 4, z), "spruce_slab[type=top]")
        b.set(x - 1, 3, z, "light_gray_wool")
        b.set(x + 1, 3, z, "white_wool")
    b.box((13, 1, 4), (13, 4, 6), "light_gray_wool")
    b.box((13, 1, 8), (13, 4, 10), "white_wool")
    b.box((12, 5, 4), (12, 5, 10), "spruce_slab[type=top]")
    b.box((7, 1, 9), (8, 1, 9), "quartz_block")
    b.box((7, 2, 10), (8, 5, 10), "light_gray_stained_glass")
    seat(b, 6, 9, "east")
    # -x+z 布匹区：成摞羊毛、裁剪台
    rug(b, -11, 4, -5, 10, "light_gray", "gray")
    b.box((-13, 1, 4), (-11, 1, 8), "white_wool")
    b.box((-13, 2, 4), (-12, 2, 6), "light_gray_wool")
    b.box((-13, 3, 4), (-12, 3, 5), "gray_wool")
    b.box((-13, 1, 9), (-11, 1, 11), "brown_wool")
    b.box((-13, 2, 9), (-12, 2, 10), "brown_wool")
    b.box((-10, 1, 6), (-7, 1, 7), "spruce_planks")
    b.box((-10, 2, 6), (-7, 2, 7), "spruce_slab[type=top]")
    b.set(-9, 3, 6, "loom[facing=south]")
    b.set(-8, 3, 7, "lantern")
    seat(b, -8, 9, "north")
    # +x-z 柜台与箱
    b.box((4, 1, -11), (8, 1, -11), "spruce_slab[type=top]")
    b.box((4, 0, -10), (8, 0, -10), "spruce_planks")
    b.set(5, 2, -11, "lantern")
    b.set(7, 2, -11, "decorated_pot")
    crates(b, 10, 11, -11, -9, 2)
    b.set(9, 1, -11, "barrel[facing=up]")
    b.set(9, 2, -11, "chiseled_bookshelf[facing=south]")
    # -x-z 缝纫间
    b.set(-12, 1, -11, "loom[facing=east]")
    b.set(-11, 1, -11, "fletching_table")
    b.set(-10, 1, -11, "spruce_trapdoor[half=top,open=false,facing=south]")
    b.box((-9, 1, -11), (-6, 1, -11), "spruce_slab[type=top]")
    b.box((-13, 1, -8), (-13, 2, -4), "barrel[facing=east]")
    b.set(-13, 3, -6, "lantern")
    b.set(-9, 1, -8, "spruce_stairs[facing=north]")
    # 顶棚
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)
    for x, z in ((0, 8), (8, 0), (-8, 0), (0, -8)):
        hung(b, x, h - 1, z)


# ------------------------------------------------------------------ 行商
# 2026-11-30 v4：拆掉「大厅里再砌一间小店」的双层墙，改成开放式市集街。
# 依据是 MC 市集摊位的通行做法：两格深柜台 + 后墙三层堆货 + 平棚带滴水檐 +
# 垂幡 + 棚下吊灯，四个摊位把 25x25 的房间填满，中央只留五格宽十字走道。
# 配色锁死三主色（灰凝灰地面 / 暖白砂岩台面 / 深橡木框架）+ 每摊一色布，不再出现紫蓝大块。

# 四个摊位同色：一个市集用一种货布，靠位置区分，不靠颜色
STALL = {(1, 1): ("orange", "red"), (1, -1): ("orange", "red"),
         (-1, 1): ("orange", "red"), (-1, -1): ("orange", "red")}

SHOP_GOODS = ("barrel[facing=up]", "chiseled_bookshelf[facing=south]", "decorated_pot",
              "hay_block", "chest[facing=south]", "barrel[facing=up]",
              "flower_pot", "pumpkin")


def shop_shelves(b):
    """四面墙：贴墙木桶柜 + 薄搁板 + 壁柱托架 + 搁板上的小物。

    门洞（|坐标| <= 4）整段留空，货架不挡任何一扇门。
    长墙每四格打断一次壁柱，避免整面同材质铺到底。
    """
    for side in (-1, 1):
        face = "north" if side < 0 else "south"
        side_face = "west" if side < 0 else "east"
        for o in range(-11, 12):
            if abs(o) <= 4:
                continue
            # ---- 南北墙：柜身、货、薄搁板、搁板上的小物
            z = side * 11
            b.set(o, 1, z, "barrel[facing=up]")
            b.set(o, 2, z, SHOP_GOODS[o % len(SHOP_GOODS)])
            b.set(o, 3, z, f"spruce_trapdoor[half=top,facing={face},open=false]")
            if o % 3:
                b.set(o, 4, z, "dark_oak_slab[type=top]")
            b.set(o, 5, z, "flower_pot" if o % 5 else "decorated_pot")
            # 中层：贴着高柜的半高台
            b.set(o, 1, side * 10, "barrel[facing=up]")
            b.set(o, 2, side * 10, SHOP_GOODS[(o + 3) % len(SHOP_GOODS)])
            b.set(o, 3, side * 10, f"spruce_trapdoor[half=top,facing={face},open=false]")
            # 矮台
            b.set(o, 1, side * 9, f"chest[facing={face}]")
            b.set(o, 1, side * 8, "barrel[facing=up]")
            # ---- 东西墙：同一套换轴
            x = side * 11
            b.set(x, 1, o, "barrel[facing=up]")
            b.set(x, 2, o, SHOP_GOODS[(o + 2) % len(SHOP_GOODS)])
            b.set(x, 3, o, f"spruce_trapdoor[half=top,facing={side_face},open=false]")
            if o % 3:
                b.set(x, 4, o, "dark_oak_slab[type=top]")
            b.set(x, 5, o, "flower_pot" if o % 5 else "decorated_pot")
            b.set(side * 10, 1, o, "barrel[facing=up]")
            b.set(side * 10, 2, o, SHOP_GOODS[(o + 5) % len(SHOP_GOODS)])
            b.set(side * 10, 3, o, f"spruce_trapdoor[half=top,facing={side_face},open=false]")
            b.set(side * 9, 1, o, f"chest[facing={side_face}]")
            b.set(side * 8, 1, o, "barrel[facing=up]")

    # 壁柱：每面墙两根，柱身到顶，柱头压一块石
    for side in (-1, 1):
        for o in (-8, 8):
            b.box((o, 1, side * 11), (o, 6, side * 11), "stripped_dark_oak_log[axis=y]")
            b.set(o, 6, side * 11, "polished_tuff")
            b.box((side * 11, 1, o), (side * 11, 6, o), "stripped_dark_oak_log[axis=y]")
            b.set(side * 11, 6, o, "polished_tuff")
    # 壁柱下的托架，让柱子和货架连起来
    for side in (-1, 1):
        for o in (-8, 8):
            b.set(o, 5, side * 10, f"dark_oak_stairs[facing={'north' if side < 0 else 'south'},half=top]")
            b.set(side * 10, 5, o, f"dark_oak_stairs[facing={'west' if side < 0 else 'east'},half=top]")


def shop_island(b):
    """中央柜台岛：5x5 柜身、7x7 出檐台面、四角细柱、独立顶棚、棚下吊灯。"""
    # 柜身：深木 + 四角包边
    b.box((-2, 1, -2), (2, 1, 2), "dark_oak_planks")
    for x in (-2, 2):
        for z in (-2, 2):
            b.set(x, 1, z, "stripped_dark_oak_log[axis=y]")
    # 台面比柜身宽一圈：形成悬挑阴影，柜台立刻不呆板
    b.box((-3, 2, -3), (3, 2, 3), "polished_tuff_slab[type=bottom]")
    b.box((-3, 2, -3), (3, 2, 3), "polished_tuff_slab[type=bottom]")
    # 台面货：只摆小物件，位置故意错开，不要等距网点（等距看起来像格子纸）
    wares = ((-3, -3, "flower_pot"), (-3, -1, "decorated_pot"), (-3, 2, "lantern"),
             (-1, -3, "decorated_pot"), (-1, 0, "cake"), (-1, 2, "flower_pot"),
             (1, -3, "lantern"), (1, -1, "decorated_pot"), (1, 2, "decorated_pot"),
             (3, -2, "flower_pot"), (3, 0, "lantern"), (3, 3, "decorated_pot"),
             (0, -1, "decorated_pot"), (2, 1, "flower_pot"), (-2, 1, "decorated_pot"))
    for x, z, item in wares:
        b.set(x, 3, z, item)
    # 四角细柱撑棚
    for x in (-2, 2):
        for z in (-2, 2):
            b.box((x, 3, z), (x, 5, z), "dark_oak_fence")
    # 顶棚 + 双层滴水檐
    b.box((-2, 6, -2), (2, 6, 2), "dark_oak_planks")
    for i in (-3, 3):
        b.box((i, 6, -3), (i, 6, 3), f"dark_oak_stairs[facing={'east' if i < 0 else 'west'},half=bottom]")
        b.box((-3, 6, i), (3, 6, i), f"dark_oak_stairs[facing={'south' if i < 0 else 'north'},half=bottom]")
        b.box((i, 5, -3), (i, 5, 3), "dark_oak_slab[type=top]")
        b.box((-3, 5, i), (3, 5, i), "dark_oak_slab[type=top]")
    for x in (-3, 3):
        for z in (-3, 3):
            b.set(x, 6, z, "dark_oak_planks")
    # 棚下吊灯：一圈 chain + 灯
    for x, z in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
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

    # 四角：地毯 + 成堆的货，把营业区外的空地占掉
    for sx in (-1, 1):
        for sz in (-1, 1):
            b.box((sx * 7, 1, sz * 7), (sx * 6, 1, sz * 6), "gray_carpet")
            for dx in (0, 1):
                for dz in (0, 1):
                    b.box((sx * (6 + dx), 1, sz * (6 + dz)),
                          (sx * (6 + dx), 2, sz * (6 + dz)), "barrel[facing=up]")
            b.set(sx * 6, 3, sz * 6, "spruce_slab[type=bottom]")
            b.set(sx * 7, 1, sz * 8, "hay_block")
            b.set(sx * 7, 2, sz * 8, "hay_block")
            b.set(sx * 8, 1, sz * 7, "flower_pot")
            b.set(sx * 5, 1, sz * 5, "chest[facing=%s]" % ("south" if sz > 0 else "north"))

    # 墙脚壁灯：每面墙两盏，照亮货架正面
    for side in (-1, 1):
        for o in (-8, 8):
            b.set(o, 3, side * 12, f"wall_torch[facing={'south' if side < 0 else 'north'}]")
            b.set(side * 12, 3, o, f"wall_torch[facing={'east' if side < 0 else 'west'}]")

    # 天花天花椽子：每四格一根，椽间垂一盏链灯，把平顶打碎
    for o in range(-10, 11, 4):
        b.box((-11, 8, o), (11, 8, o), "dark_oak_log[axis=x]")
        b.box((o, 8, -11), (o, 8, 11), "dark_oak_log[axis=z]")
        if abs(o) > 4:
            b.set(o, 7, o, "lantern[hanging=true]")
    # 四角檐下垂挂
    for sx in (-1, 1):
        for sz in (-1, 1):
            b.set(sx * 9, 7, sz * 9, "chain[axis=y]")
            b.set(sx * 9, 6, sz * 9, "lantern[hanging=true]")


def blackmarket_decor(b, h):
    zones(b, "polished_blackstone", "deepslate_tiles")
    rug(b, -2, -2, 2, 11, "black", "gray")
    # +x+z 铁笼与火盆
    rug(b, 4, 4, 11, 10, "black", "gray")
    b.box((9, 1, 5), (11, 1, 7), "polished_blackstone")
    b.shell(9, 11, 2, 4, 5, 7, "iron_bars")
    b.box((9, 5, 5), (11, 5, 7), "polished_blackstone_slab[type=top]")
    b.set(10, 2, 6, "soul_lantern")
    b.set(10, 1, 6, "polished_blackstone")
    b.set(5, 1, 9, "polished_blackstone")
    b.set(5, 2, 9, "soul_campfire[lit=true,facing=north]")
    b.set(7, 1, 5, "ancient_debris")
    b.set(8, 1, 5, "gilded_blackstone")
    # -x+z 铁栅隔间
    rug(b, -11, 4, -5, 10, "black", "gray")
    b.shell(-11, -8, 2, 4, 5, 9, "iron_bars")
    b.set(-10, 1, 7, "ancient_debris")
    b.set(-9, 1, 8, "ancient_debris")
    b.set(-10, 1, 8, "gilded_blackstone")
    b.set(-12, 1, 10, "polished_blackstone")
    b.set(-12, 2, 10, "chain[axis=y]")
    b.set(-12, 3, 10, "soul_lantern[hanging=true]")
    # +x-z 赃物台
    b.box((9, 1, -11), (11, 1, -8), "polished_blackstone")
    b.box((10, 2, -10), (11, 2, -9), "gilded_blackstone")
    b.set(10, 3, -10, "gold_block")
    b.set(9, 2, -11, "ender_chest[facing=west]")
    b.set(9, 2, -8, "decorated_pot")
    crates(b, 4, 6, -11, -9, 2, "polished_blackstone_slab[type=bottom]")
    # -x-z 柜台
    b.box((-11, 1, -11), (-5, 1, -11), "polished_blackstone")
    b.box((-11, 2, -11), (-5, 2, -11), "gilded_blackstone")
    b.set(-9, 3, -11, "gold_block")
    b.set(-7, 3, -11, "ender_chest[facing=south]")
    b.set(-5, 3, -11, "amethyst_block")
    b.set(-12, 1, -8, "barrel[facing=east]")
    b.set(-12, 2, -8, "soul_lantern")
    # 吊链
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h, "soul_lantern")
    for x, z in ((0, 8), (8, 0), (-8, 0), (0, -8)):
        b.set(x, h - 1, z, "chain[axis=y]")
        b.set(x, h - 2, z, "soul_lantern[hanging=true]")
    b.set(0, h - 1, 0, "chain[axis=y]")
    b.set(0, h - 2, 0, "chain[axis=y]")
    b.set(0, h - 3, 0, "soul_lantern[hanging=true]")


# ------------------------------------------------------------------ 道具房

def item_room_decor(b, h):
    zones(b, "polished_tuff", "cut_copper")
    soffits(b, "item_room", h)
    b.box((-1, 1, -2), (1, 1, 10), "red_carpet")
    b.box((-3, 1, 4), (3, 1, 4), "black_carpet")
    # 四象限展柜 + 围栏
    for x, z in ((-10, 5), (9, 5), (-10, 10), (9, 10)):
        b.box((x, 1, z), (x + 1, 1, z + 1), "polished_tuff")
        b.box((x, 2, z), (x + 1, 2, z + 1), "glass")
        b.box((x, 3, z), (x + 1, 3, z + 1), "polished_tuff_slab[type=top]")
        b.set(x, 4, z, "end_rod[facing=up]")
    for x in (-3, 3):
        b.set(x, 1, 3, "dark_oak_fence")
        b.set(x, 2, 3, "gold_block")
    # 墙上展板（-x / +x）
    for x in (-13, 13):
        b.box((x, 2, -6), (x, 6, -2), "cut_copper")
        b.box((x, 3, -5), (x, 5, -3), "tinted_glass")
        b.box((x, 1, 6), (x, 6, 7), "red_wool")
        b.box((x, 7, 5), (x, 7, 8), "gold_block")
    b.set(-12, 4, -4, "amethyst_cluster[facing=east]")
    b.set(12, 4, -4, "amethyst_cluster[facing=west]")
    # +z 长凳与铜柱
    for x0 in (-10, 6):
        b.box((x0, 1, 11), (x0 + 3, 1, 11), "polished_tuff_slab[type=top]")
        b.set(x0, 2, 11, "polished_tuff_wall")
    b.box((-13, 1, 11), (-13, 6, 11), "waxed_weathered_cut_copper")
    b.box((13, 1, 11), (13, 6, 11), "waxed_weathered_cut_copper")
    # -z 侧
    crates(b, 5, 6, -11, -10, 2)
    plant(b, -11, -11, "potted_azalea_bush")
    plant(b, 11, -11, "potted_fern")
    b.set(-13, 1, -11, "polished_tuff")
    b.set(-13, 2, -11, "end_rod[facing=up]")
    chandelier(b, h, "lantern", "gold_block", 2)
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)

DECOR = {"safe": safe_decor, "forge": forge_decor, "astrology": astrology_decor,
         "gamble": gamble_decor, "rental": rental_decor, "merchant": merchant_decor,
         "blackmarket": blackmarket_decor, "item_room": item_room_decor}


def hearth(b):
    b.box((-11, 0, -11), (-3, 0, -3), "dark_oak_planks")
    b.shell(-10, -4, 0, 0, -10, -4, "stripped_spruce_log[axis=x]")
    b.box((-10, 0, -9), (-4, 0, -5), "polished_tuff")
    b.box((-9, 1, -8), (-5, 1, -8), "stone_bricks")
    b.box((-9, 1, -9), (-5, 4, -9), "mossy_stone_bricks")
    for x in (-9, -5):
        b.box((x, 2, -8), (x, 3, -8), "chiseled_stone_bricks")
    b.box((-8, 2, -8), (-6, 2, -8), "campfire[lit=true]")
    b.box((-8, 3, -8), (-6, 3, -8), "iron_bars")
    b.box((-9, 4, -8), (-5, 4, -8), "stone_brick_stairs[facing=south,half=top]")
    b.box((-8, 5, -9), (-6, 6, -8), "stone_bricks")
    b.box((-7, 7, -9), (-7, 7, -8), "mossy_stone_bricks")
    b.set(-8, 5, -8, "potted_fern")
    b.set(-6, 5, -8, "candle[candles=3,lit=true]")
    b.box((-10, 1, -7), (-10, 1, -4), "spruce_stairs[facing=east]")
    b.box((-8, 1, -4), (-5, 1, -4), "spruce_stairs[facing=north]")
    b.box((-9, 1, -7), (-6, 1, -5), "red_carpet")
    b.box((-8, 1, -6), (-7, 1, -6), "dark_oak_slab[type=top]")
    b.set(-7, 2, -6, "brown_candle[candles=2,lit=true]")
    b.box((-11, 1, -11), (-11, 3, -8), "bookshelf")
    b.box((-11, 4, -11), (-11, 4, -8), "spruce_slab[type=bottom]")
    b.set(-4, 1, -10, "red_bed[facing=north,part=head]")
    b.set(-4, 1, -9, "red_bed[facing=north,part=foot]")
    b.set(-4, 1, -8, "barrel[facing=up]")
    b.set(-4, 2, -8, "lantern")
    b.box((-11, 5, -5), (-4, 5, -5), "dark_oak_log[axis=x]")
    for x in (-10, -4):
        b.set(x, 4, -5, "chain")
        b.set(x, 3, -5, "lantern[hanging=true]")
    b.box((-2, 0, -6), (2, 0, -4), "polished_andesite")
    b.box((3, 0, 4), (10, 0, 10), "stripped_spruce_log[axis=z]")
    b.box((5, 1, 8), (9, 1, 8), "spruce_stairs[facing=north]")
    b.box((5, 1, 5), (5, 1, 7), "spruce_stairs[facing=east]")
    b.set(8, 1, 5, "barrel[facing=up]")
    b.set(8, 2, 5, "lantern")
    b.set(9, 1, 6, "potted_azalea_bush")


def chimney(b):
    b.box((3, 0, -9), (9, 0, -3), "polished_deepslate")
    b.box((4, 0, -8), (8, 0, -4), "tuff_bricks")
    for x in (3, 9):
        b.box((x, 1, -10), (x, 4, -8), "chiseled_tuff_bricks")
        b.box((x, 5, -10), (x, 5, -7), "polished_deepslate_slab[type=top]")
        b.set(x, 4, -7, "chain")
        b.set(x, 3, -7, "lantern[hanging=true]")
    b.box((3, 5, -9), (9, 5, -8), "deepslate_brick_stairs[facing=south,half=top]")
    b.box((4, 6, -10), (8, 6, -8), "deepslate_tiles")
    b.box((5, 0, -3), (7, 0, 5), "andesite")
    for z in (-2, 0, 2, 4):
        b.set(6, 0, z, "chiseled_tuff")
    b.box((5, 7, -11), (7, 8, -9), "deepslate_bricks")
    b.box((6, 9, -11), (6, 10, -9), "chiseled_deepslate")
    for x in (-11, -7, 7, 11):
        b.set(x, 0, 7, "polished_blackstone")
        b.set(x, 1, 9, "blast_furnace[facing=north]")
        b.set(x, 2, 9, "iron_bars")
        b.set(x, 3, 9, "chain[axis=y]")
    for x in (-10, -8, 8, 10):
        b.set(x, 1, 9, "barrel[facing=north]")
        b.set(x, 2, 9, "polished_blackstone_slab[type=bottom]")


def observatory(b):
    # The interaction is at (-4.5, -7.5); its approach is from the south.
    for r, y, mat in ((4, 6, "waxed_oxidized_cut_copper"), (3, 7, "waxed_exposed_cut_copper"),
                      (2, 8, "waxed_cut_copper")):
        b.shell(-5 - r, -5 + r, y, y, -8 - r, -8 + r, mat)
    b.set(-5, 9, -8, "pearlescent_froglight")
    b.set(-5, 8, -8, "tinted_glass")
    for x, z in ((5, 5), (8, 6), (10, 8), (7, 10), (5, 8)):
        b.set(x, 0, z, "amethyst_block")
        b.set(x, 1, z, "amethyst_cluster[facing=up]")
    for x in (4, 11):
        b.box((x, 1, 11), (x, 3, 11), "polished_tuff")
        b.set(x, 4, 11, "soul_lantern")


def gaming(b):
    b.box((2, 0, -10), (9, 0, -3), "black_terracotta")
    b.shell(2, 9, 0, 0, -10, -3, "waxed_exposed_cut_copper")
    b.box((3, 1, -6), (8, 1, -4), "red_carpet")
    for x in (2, 9):
        b.box((x, 1, -10), (x, 5, -10), "stripped_dark_oak_log")
        b.box((x, 5, -10), (x, 5, -7), "dark_oak_log[axis=z]")
        b.set(x, 4, -7, "lantern[hanging=true]")
    b.box((2, 5, -8), (9, 5, -8), "waxed_exposed_cut_copper_stairs[facing=south,half=top]")
    b.box((3, 6, -9), (8, 6, -8), "dark_oak_log[axis=x]")
    for x in (3, 5, 7):
        b.set(x, 5, -9, "ochre_froglight")
    for x in (-8, 8):
        b.disk(x, 0, 7, 3, 3, "red_terracotta")
        b.set(x, 1, 7, "dark_oak_fence")
        b.set(x, 2, 7, "red_carpet")
        for z, face in ((5, "south"), (9, "north")):
            b.set(x, 1, z, f"dark_oak_stairs[facing={face}]")


def racks(b):
    b.shell(2, 11, 0, 0, 3, 11, "polished_tuff")
    b.box((4, 1, 8), (9, 1, 8), "spruce_slab[type=top]")
    for x in (4, 6, 8):
        b.set(x, 2, 8, "spruce_fence")
    b.box((3, 5, 5), (10, 5, 5), "dark_oak_log[axis=x]")
    for x in (4, 8):
        b.set(x, 4, 5, "chain")
        b.set(x, 3, 5, "lantern[hanging=true]")
    for x in (-11, 11):
        direction = "east" if x < 0 else "west"
        for z in (-10, -8, -6):
            b.set(x, 1, z, f"barrel[facing={direction}]")
            b.set(x, 3, z, "chiseled_bookshelf[facing=" + direction + "]")
        b.box((x, 2, -11), (x, 2, -5), "spruce_slab[type=bottom]")
        b.box((x, 4, -11), (x, 4, -5), "spruce_slab[type=top]")
    b.set(-10, 1, 8, "loom[facing=north]")
    b.set(-9, 1, 8, "fletching_table")


def aisle(b):
    """2026-11-30：摊位改由 forest_new_interiors.merchant() 负责，这里只补两处货桶。"""
    for x in (-9, 9):
        for z in (7, 9):
            b.set(x, 1, z, "barrel[facing=up]")
            b.set(x, 2, z, "birch_slab[type=bottom]")


def vault(b):
    b.box((-8, 0, -10), (8, 0, -3), "deepslate_tiles")
    b.shell(-8, 8, 0, 0, -10, -3, "chiseled_polished_blackstone")
    for x in (-8, 8):
        b.box((x, 1, -9), (x, 6, -9), "polished_blackstone_bricks")
        b.box((x, 3, -10), (x, 4, -10), "purple_stained_glass")
        b.set(x, 3, -11, "pearlescent_froglight")
    for x in (-6, -4, 4, 6):
        b.box((x, 2, -10), (x, 4, -10), "purple_stained_glass_pane")
    b.box((-8, 6, -9), (-2, 6, -9), "polished_blackstone_brick_stairs[facing=south,half=top]")
    b.box((2, 6, -9), (8, 6, -9), "polished_blackstone_brick_stairs[facing=south,half=top]")
    for lo, hi in ((-7, -2), (2, 7)):
        b.box((lo, 1, -7), (hi, 1, -7), "polished_blackstone")
        b.box((lo, 5, -8), (hi, 5, -8), "deepslate_tile_slab[type=top]")
        for x in (lo, hi):
            b.set(x, 4, -8, "soul_lantern[hanging=true]")
    for x in (-10, 10):
        b.box((x, 2, 6), (x, 5, 10), "iron_bars")
        b.box((x, 1, 6), (x, 1, 10), "polished_blackstone_bricks")
        b.set(x + (1 if x < 0 else -1), 2, 8, "amethyst_block")


def gallery(b):
    b.box((-8, 0, -8), (8, 0, 4), "polished_tuff")
    b.shell(-8, 8, 0, 0, -8, 4, "waxed_weathered_cut_copper")
    for x in (-4, 4):
        b.box((x - 1, 0, -6), (x + 1, 0, -1), "dark_prismarine")
        for side in (-1, 1):
            b.box((x + side, 1, -7), (x + side, 5, -7), "chiseled_tuff_bricks")
        b.box((x - 1, 5, -8), (x + 1, 5, -7), "waxed_oxidized_cut_copper_slab[type=top]")
        b.set(x, 4, -7, "lantern[hanging=true]")
    for x in (-7, 7):
        for z in (-5, 4):
            b.box((x, 1, z), (x, 5, z), "polished_tuff")
            b.set(x, 1, z, "chiseled_tuff")
        b.box((x, 6, -6), (x, 6, 5), "waxed_oxidized_cut_copper")
        b.set(x, 5, 0, "chain[axis=y]")
        b.set(x, 4, 0, "lantern[hanging=true]")
    b.shell(-6, 6, 0, 0, -4, 4, "waxed_weathered_cut_copper")
