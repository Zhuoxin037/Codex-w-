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
    x, z = sx * 11, sz * 11
    b.set(x, h - 2, z, lamp + "[hanging=true]")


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
    zones(b, "spruce_planks", "stripped_spruce_wood")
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
    zones(b, "polished_blackstone", "deepslate_tiles")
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
    b.set(4, 1, 4, "potted_dead_bush")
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
    b.set(-12, 1, -12, "potted_dead_bush")
    b.box((-11, 1, -2), (-8, 1, -2), "polished_deepslate_slab[type=bottom]")
    # 顶棚：铁链吊灯
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)
    chandelier(b, h, "lantern", "chain", 2)


# ------------------------------------------------------------------ 占星室

def astrology_decor(b, h):
    zones(b, "polished_blackstone", "waxed_oxidized_cut_copper")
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
    zones(b, "dark_oak_planks", "stripped_dark_oak_log")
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

def merchant_decor(b, h):
    zones(b, "packed_mud", "smooth_sandstone")
    b.box((-1, 1, -2), (1, 1, 11), "orange_carpet")
    b.box((-2, 1, -2), (-2, 1, 11), "yellow_carpet")
    b.box((2, 1, -2), (2, 1, 11), "yellow_carpet")
    # +x+z 果摊
    rug(b, 4, 4, 11, 10, "yellow", "orange")
    b.box((5, 1, 6), (8, 1, 9), "stripped_spruce_wood")
    for x, z in ((5, 6), (8, 6), (5, 9), (8, 9)):
        b.box((x, 2, z), (x, 4, z), "stripped_spruce_log")
    b.box((5, 5, 6), (8, 5, 9), "orange_wool")
    b.box((5, 4, 5), (8, 4, 5), "yellow_wool")
    b.set(6, 2, 7, "hay_block[axis=y]")
    b.set(7, 2, 8, "composter")
    b.set(6, 2, 9, "decorated_pot")
    b.set(9, 1, 5, "barrel[facing=up]")
    b.set(9, 2, 5, "decorated_pot")
    # -x+z 杂货摊
    rug(b, -11, 4, -5, 10, "orange", "yellow")
    b.box((-10, 1, 6), (-7, 1, 9), "stripped_spruce_wood")
    for x, z in ((-10, 6), (-7, 6), (-10, 9), (-7, 9)):
        b.box((x, 2, z), (x, 4, z), "stripped_spruce_log")
    b.box((-10, 5, 6), (-7, 5, 9), "yellow_wool")
    b.box((-10, 4, 5), (-7, 4, 5), "orange_wool")
    b.set(-9, 2, 7, "barrel[facing=up]")
    b.set(-8, 2, 8, "flower_pot")
    b.set(-9, 2, 9, "decorated_pot")
    b.set(-11, 1, 5, "barrel[facing=up]")
    # +x-z 货箱与天平
    crates(b, 5, 7, -11, -9, 2, "hay_block[axis=y]")
    b.box((9, 1, -11), (11, 1, -9), "spruce_planks")
    b.set(10, 2, -10, "gold_block")
    b.set(10, 3, -10, "lantern")
    b.set(9, 2, -11, "decorated_pot")
    b.set(11, 2, -9, "chest[facing=west]")
    b.set(4, 1, -11, "bell[attachment=floor,facing=north]")
    # -x-z 储藏
    crates(b, -12, -10, -11, -9, 2)
    b.set(-9, 1, -11, "barrel[facing=up]")
    b.set(-9, 2, -11, "barrel[facing=up]")
    b.set(-8, 1, -11, "decorated_pot")
    b.box((-13, 1, -8), (-13, 3, -4), "bookshelf")
    b.box((-13, 4, -8), (-13, 4, -4), "spruce_slab[type=bottom]")
    # 摊棚下灯串
    for x in (-8, 0, 8):
        b.set(x, h - 2, 10, "lantern[hanging=true]")
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        corner_lamp(b, sx, sz, h)
    chandelier(b, h, "lantern", "chain", 2)


# ------------------------------------------------------------------ 黑市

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
