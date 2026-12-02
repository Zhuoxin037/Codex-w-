# ---------------------------------------------------------------- 陈设层
# 2026-11-30 v2：房间 25x25、层高 8~11。上一版只填了 -z 半区，四个象限与整条 +z
# 半区基本是空地。这一版按「墙面 → 顶棚 → 地面 → 四角 → 四象限」逐层铺满，
# 只保留 |x|<=3 或 |z|<=3 的十字走廊（门洞净宽 7 格）与 -z 侧的功能家具。

def wp(side, along, y, inset=0):
    d = 13 - inset
    return {"n": (along, y, -d), "s": (along, y, d),
            "w": (-d, y, along), "e": (d, y, along)}[side]


TORCH_FACING = {"n": "south", "s": "north", "w": "east", "e": "west"}
SHELF_ITEMS = ("flower_pot", "decorated_pot", "potted_fern", "candle[candles=1,lit=true]")


def frame(b, mats, torch="wall_torch", shelf="spruce_planks"):
    """壁柱、腰带、壁架、壁灯、四角立柱、顶棚井格——把 25 格长的平墙切成段。"""
    ground, base, wall, beam, ceiling, stairs, h = mats
    post = beam.split("[")[0]
    for side in "nsew":
        for along in (-9, -5, 5, 9):
            for y in range(1, h - 1):
                b.set(*wp(side, along, y, 1), base if y <= 2 else post)
            b.set(*wp(side, along, h - 2, 1), base)
        for lo, hi in ((-12, -4), (4, 12)):
            b.box(wp(side, lo, 3, 0), wp(side, hi, 3, 0), base)
            b.box(wp(side, lo, h - 2, 0), wp(side, hi, h - 2, 0), post)
        for along in (-11, 11):
            b.set(*wp(side, along, h - 3, 1), f"{torch}[facing={TORCH_FACING[side]}]")
        for index, along in enumerate((-7, 7)):
            b.box(wp(side, along - 1, 3, 1), wp(side, along + 1, 3, 1), shelf)
            b.set(*wp(side, along - 1, 4, 1), SHELF_ITEMS[index])
            b.set(*wp(side, along + 1, 4, 1), SHELF_ITEMS[index + 2])
    for sx in (-1, 1):
        for sz in (-1, 1):
            b.box((sx * 12, 1, sz * 12), (sx * 12, h - 2, sz * 12), post)
    for offset in (-8, -4, 4, 8):
        b.box((-12, h - 1, offset), (12, h - 1, offset), along(beam, "x"))
        b.box((offset, h - 1, -12), (offset, h - 1, 12), along(beam, "z"))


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


def crates(b, x0, x1, z0, z1, layers=2, top="spruce_slab[type=bottom]"):
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            pile(b, x, z, layers, cap=top)


def plant(b, x, y, z, kind="potted_fern"):
    b.set(x, y, z, kind)


def wall_shelf(b, side, along, y, items):
    """墙内嵌的壁龛层板：整块在墙平面里，不占走道。"""
    b.box(wp(side, along - len(items) // 2, y, 0),
          wp(side, along + len(items) // 2, y, 0), "stripped_spruce_wood")
    for index, item in enumerate(items):
        b.set(*wp(side, along - len(items) // 2 + index, y + 1, 0), item)


# ------------------------------------------------------------------ 安全角落

def safe_decor(b, h):
    rug(b, -2, -2, 2, 11, "red", "brown")
    # +x+z 抬高木台：长桌、蜡烛、软垫
    b.box((4, 1, 4), (10, 1, 10), "brown_carpet")
    table(b, 6, 4, 8, 5)
    b.set(7, 3, 4, "brown_candle[candles=3,lit=true]")
    plant(b, 6, 3, 5, "potted_fern")
    b.set(9, 1, 9, "barrel[facing=up]")
    b.set(9, 2, 9, "spruce_slab[type=bottom]")
    b.set(10, 1, 4, "spruce_stairs[facing=west]")
    seat(b, 4, 6, "east")
    seat(b, 4, 7, "east")
    b.set(10, 6, 7, "chain[axis=y]")
    b.set(10, 5, 7, "lantern[hanging=true]")
    # 读书角（-x+z）：两张扶手椅、矮几、整墙书
    rug(b, -11, 4, -5, 10, "brown", "gray")
    seat(b, -9, 5, "south")
    seat(b, -8, 5, "south")
    seat(b, -9, 9, "north")
    seat(b, -8, 9, "north")
    table(b, -9, 7, -8, 7)
    b.set(-8, 3, 7, "lantern")
    b.box((-13, 1, 3), (-13, 3, 11), "bookshelf")
    b.box((-13, 4, 3), (-13, 4, 11), "stripped_spruce_wood")
    b.box((-13, 5, 5), (-13, 6, 5), "bookshelf")
    b.set(-12, 1, 3, "barrel[facing=east]")
    plant(b, -12, 1, 10, "potted_azalea_bush")
    b.set(-12, 1, 11, "barrel[facing=up]")
    # +x-z：柴堆与储物塔
    b.box((10, 1, -11), (11, 2, -10), "spruce_log[axis=x]")
    b.box((10, 3, -11), (11, 3, -10), "spruce_log[axis=z]")
    crates(b, 5, 7, -11, -10, 2)
    b.set(8, 1, -11, "barrel[facing=up]")
    b.set(8, 2, -11, "barrel[facing=up]")
    b.set(8, 3, -11, "spruce_slab[type=bottom]")
    plant(b, 4, 1, -11, "potted_dead_bush")
    # -x-z：壁炉侧的长凳与柴筐
    b.set(-12, 1, -7, "spruce_stairs[facing=east]")
    b.set(-12, 1, -6, "spruce_stairs[facing=east]")
    b.set(-12, 1, -5, "spruce_stairs[facing=east]")
    b.box((-12, 1, -3), (-12, 1, -1), "spruce_trapdoor[half=bottom,facing=east]")
    b.set(-12, 2, -2, "lantern")
    # 顶棚
    for x, z in ((-8, 8), (8, 8), (-8, -8), (8, -8)):
        hung(b, x, h - 1, z)


# ------------------------------------------------------------------ 铸造坊

def forge_decor(b, h):
    # +z 整条备料台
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
    # 铁砧阵（+x+z）
    for x, anvil in ((5, "anvil[facing=west]"), (7, "chipped_anvil[facing=west]"),
                     (9, "damaged_anvil[facing=west]")):
        b.set(x, 1, 7, "polished_deepslate")
        b.set(x, 2, 7, anvil)
        b.set(x, 1, 8, "polished_deepslate_slab[type=bottom]")
    # 煤堆
    b.box((5, 1, 4), (8, 1, 5), "coal_block")
    b.set(6, 2, 4, "coal_block")
    b.set(7, 1, 6, "blackstone")
    b.set(5, 2, 5, "coal_block")
    # 熔炉排（+x 墙角）
    for z in (-11, -9, -7):
        b.set(11, 1, z, "blast_furnace[facing=west,lit=true]")
        b.set(11, 2, z, "polished_deepslate_slab[type=bottom]")
    b.box((12, 1, -12), (12, 1, -6), "polished_deepslate")
    # 抛光台（-x+z）：砂轮、坩埚、水桶
    table(b, -11, 9, -7, 10, "polished_deepslate_slab[type=top]", "polished_deepslate_wall")
    b.set(-9, 3, 9, "cauldron")
    b.set(-7, 3, 10, "water_cauldron[level=3]")
    b.set(-10, 3, 10, "lantern")
    b.set(-11, 3, 9, "potted_dead_bush")
    # 工具墙（-x 嵌入墙体）
    b.box((-13, 2, 3), (-13, 5, 11), "polished_deepslate")
    for z in (4, 6, 8, 10):
        b.set(-13, 3, z, "iron_bars")
        b.set(-13, 4, z, "chain[axis=y]")
    # +x-z：料箱与废料
    crates(b, 4, 6, -11, -9, 2, "polished_deepslate_slab[type=bottom]")
    b.set(8, 1, -10, "barrel[facing=up]")
    b.set(8, 2, -10, "barrel[facing=up]")
    plant(b, 4, 1, -12, "potted_dead_bush")
    chandelier(b, h, "lantern", "chain")


# ------------------------------------------------------------------ 占星室

def astrology_decor(b, h):
    # 地面星图：外环 + 八向辐条 + 星点（铺在 y=0 地面层）
    b.shell(-9, 9, 0, 0, -11, 11, "waxed_oxidized_cut_copper")
    for x, z in ((-9, -3), (-9, 3), (9, -3), (9, 3), (-5, 9), (5, 9), (-5, -11), (5, -11)):
        b.set(x, 0, z, "sea_lantern")
    b.box((-1, 0, 5), (1, 0, 9), "waxed_oxidized_cut_copper")
    b.box((-3, 0, 7), (3, 0, 7), "waxed_oxidized_cut_copper")
    b.set(0, 0, 7, "sea_lantern")
    # 观星台（原有功能件在 -5,-8），补望远镜与座席
    b.box((7, 1, 6), (8, 1, 7), "polished_tuff")
    b.set(7, 2, 6, "polished_tuff_wall")
    b.set(7, 3, 6, "end_rod[facing=up]")
    b.set(8, 2, 6, "chiseled_tuff")
    b.set(8, 1, 7, "spruce_leaves[persistent=true]")
    # 星图墙（+x 嵌入）
    b.box((13, 2, -3), (13, 6, 3), "polished_blackstone")
    b.box((13, 3, -2), (13, 5, 2), "tinted_glass")
    for z in (-2, 0, 2):
        b.set(12, 4, z, "amethyst_block")
    # 书墙（+z 嵌入，两段）
    b.box((-11, 1, 13), (-5, 3, 13), "bookshelf")
    b.box((5, 1, 13), (11, 3, 13), "bookshelf")
    b.box((-11, 4, 13), (11, 4, 13), "polished_blackstone")
    b.set(-8, 5, 12, "lantern")
    b.set(8, 5, 12, "lantern")
    # 阅览席（+x+z）
    rug(b, -3, 5, 3, 10, "purple", "blue")
    table(b, -1, 6, 1, 6, "polished_tuff_slab[type=top]", "polished_tuff_wall")
    for z in (5, 7):
        seat(b, -4, z, "east", "polished_tuff_stairs")
        seat(b, 4, z, "west", "polished_tuff_stairs")
    b.set(0, 3, 6, "purple_candle[candles=3,lit=true]")
    b.set(0, 3, 8, "end_rod[facing=up]")
    # 紫帷幕（-x+z）
    b.box((-13, 1, 4), (-13, 6, 5), "purple_wool")
    b.box((-13, 1, 9), (-13, 6, 10), "purple_wool")
    b.box((-13, 7, 4), (-13, 7, 10), "calcite")
    for z in (6, 7, 8):
        b.set(-12, 1, z, "amethyst_cluster[facing=up]")
        b.set(-12, 1, z, "amethyst_block")
    # 浑天仪（+x+z 角）：铜环 + 紫晶
    b.box((9, 1, 9), (10, 1, 10), "polished_blackstone")
    b.set(9, 2, 9, "waxed_oxidized_cut_copper")
    b.set(10, 2, 10, "waxed_oxidized_cut_copper")
    b.set(9, 3, 10, "waxed_oxidized_cut_copper")
    b.set(10, 3, 9, "waxed_oxidized_cut_copper")
    b.set(9, 4, 9, "waxed_oxidized_cut_copper")
    b.set(9, 5, 10, "pearlescent_froglight")
    # 顶棚：垂链星灯
    for x, z in ((-8, 8), (8, 8), (-8, -8), (8, -8), (0, 8)):
        b.set(x, h - 1, z, "chain[axis=y]")
        b.set(x, h - 2, z, "chain[axis=y]")
        b.set(x, h - 3, z, "soul_lantern[hanging=true]")
    b.set(0, h - 1, 0, "chain[axis=y]")
    b.set(0, h - 2, 0, "chain[axis=y]")
    b.set(0, h - 3, 0, "pearlescent_froglight")


# ------------------------------------------------------------------ 赌博房

def gamble_decor(b, h):
    # 两张牌桌（+z 侧）
    for cx in (-7, 5):
        b.box((cx, 0, 5), (cx + 4, 0, 9), "red_terracotta")
        for lx in (cx + 1, cx + 3):
            for lz in (6, 8):
                b.set(lx, 1, lz, "dark_oak_fence")
        b.box((cx + 1, 2, 6), (cx + 3, 2, 8), "dark_oak_slab[type=top]")
        for dx, dz, face in ((0, 6, "east"), (4, 6, "west"), (0, 8, "east"), (4, 8, "west")):
            b.set(cx + dx, 1, dz, f"dark_oak_stairs[facing={face}]")
        b.set(cx + 2, 3, 7, "brown_candle[candles=2,lit=true]")
        b.set(cx + 1, 3, 7, "flower_pot")
    rug(b, -2, 3, 2, 11, "red", "black")
    # 吧台（+x 墙）
    b.box((9, 0, 3), (11, 0, 9), "dark_oak_planks")
    b.box((10, 1, 3), (11, 1, 9), "barrel[facing=west]")
    b.box((10, 2, 3), (11, 2, 9), "dark_oak_slab[type=bottom]")
    b.set(10, 3, 4, "brewing_stand")
    b.set(10, 3, 6, "lantern")
    b.set(10, 3, 8, "potted_red_mushroom")
    for z in (4, 6, 8):
        b.set(9, 1, z, "dark_oak_stairs[facing=east]")
    # 命运轮盘（+x 墙面）
    b.box((13, 2, 4), (13, 7, 10), "stripped_dark_oak_log[axis=y]")
    wheel = {(3, 7): "red_terracotta", (3, 8): "black_terracotta", (3, 9): "red_terracotta",
             (4, 6): "black_terracotta", (4, 10): "black_terracotta",
             (5, 5): "red_terracotta", (5, 11): "red_terracotta",
             (6, 6): "black_terracotta", (6, 10): "black_terracotta",
             (7, 7): "red_terracotta", (7, 8): "gold_block", (7, 9): "black_terracotta"}
    for (y, z), block in wheel.items():
        b.set(12, y, z, block)
    # -x+z：第三张桌 + 筹码堆
    b.box((-11, 0, 4), (-7, 0, 8), "black_terracotta")
    for lx in (-10, -8):
        for lz in (5, 7):
            b.set(lx, 1, lz, "dark_oak_fence")
    b.box((-10, 2, 5), (-8, 2, 7), "dark_oak_slab[type=top]")
    b.set(-9, 3, 6, "red_candle[candles=4,lit=true]")
    for dx, dz, face in ((-11, 4, "east"), (-7, 4, "west"), (-11, 8, "east"), (-7, 8, "west")):
        b.set(dx, 1, dz, f"dark_oak_stairs[facing={face}]")
    b.set(-12, 1, 9, "gold_block")
    b.set(-11, 1, 10, "gold_block")
    b.set(-11, 2, 10, "gold_block")
    b.set(-12, 1, 10, "dark_oak_slab[type=bottom]")
    # +x-z：酒桶堆与骰桌
    crates(b, 5, 7, -11, -9, 2)
    table(b, 9, -8, 10, -6, "dark_oak_slab[type=top]")
    b.set(9, 3, -7, "white_candle[candles=1,lit=true]")
    b.set(10, 1, -11, "dark_oak_stairs[facing=south]")
    # 顶棚
    for x, z in ((-8, 8), (8, 8), (-8, -8), (8, -8)):
        hung(b, x, h - 1, z, "lantern")
    chandelier(b, h, "lantern", "dark_oak_fence", 3)


# ------------------------------------------------------------------ 租借商人

def rental_decor(b, h):
    rug(b, -6, 4, 0, 9, "light_gray", "gray")
    # 装备挂架（+x+z 平台）
    for x in (-9, -8, 8, 9):
        b.set(x, 1, 4, "stripped_spruce_log")
        b.set(x, 2, 4, "spruce_fence")
        b.set(x, 3, 4, "spruce_trapdoor[half=top,open=true,facing=south]")
    b.box((-9, 4, 4), (-8, 4, 4), "spruce_slab[type=top]")
    b.box((8, 4, 4), (9, 4, 4), "spruce_slab[type=top]")
    # 挂起来的斗篷（+x 墙）
    b.box((12, 2, 4), (12, 4, 6), "light_gray_wool")
    b.box((12, 2, 7), (12, 4, 9), "white_wool")
    b.box((12, 5, 4), (12, 5, 9), "spruce_slab[type=top]")
    # 叠好的布匹（-x+z）
    b.box((-12, 1, 4), (-11, 1, 8), "white_wool")
    b.box((-12, 2, 4), (-11, 2, 6), "light_gray_wool")
    b.box((-12, 3, 4), (-11, 3, 5), "gray_wool")
    b.set(-12, 4, 4, "spruce_slab[type=top]")
    # 试衣间（-x+z 角）：衣架 + 帘子 + 全身镜
    b.box((-4, 1, 9), (-4, 5, 9), "spruce_log[axis=y]")
    b.set(-4, 6, 9, "spruce_trapdoor[half=top,open=true,facing=north]")
    b.box((-3, 1, 11), (-2, 4, 11), "gray_wool")
    b.box((-3, 1, 12), (-2, 5, 12), "light_gray_stained_glass")
    b.box((-3, 6, 12), (-2, 6, 12), "quartz_block")
    # 柜台（-z 侧）
    b.box((-2, 1, -11), (2, 1, -11), "spruce_slab[type=top]")
    b.box((-2, 0, -10), (2, 0, -10), "spruce_planks")
    b.set(-1, 2, -11, "lantern")
    b.set(1, 2, -11, "decorated_pot")
    b.set(0, 2, -11, "chest[facing=south]")
    # +x-z：成排木箱与卷轴
    crates(b, 5, 7, -11, -9, 2)
    b.set(8, 1, -11, "barrel[facing=up]")
    b.set(8, 2, -11, "chiseled_bookshelf[facing=south]")
    plant(b, 4, 1, -11, "potted_fern")
    b.set(11, 1, -11, "loom[facing=west]")
    b.set(10, 1, -11, "fletching_table")
    # 顶棚
    for x, z in ((-8, 8), (8, 8), (-8, -8), (8, -8)):
        hung(b, x, h - 1, z)


# ------------------------------------------------------------------ 行商

def merchant_decor(b, h):
    # 中央地毯跑道
    b.box((-1, 1, 3), (1, 1, 11), "orange_carpet")
    b.box((-2, 1, 3), (-2, 1, 11), "yellow_carpet")
    b.box((2, 1, 3), (2, 1, 11), "yellow_carpet")
    # +z 货架墙
    b.box((-9, 1, 12), (-3, 1, 12), "barrel[facing=north]")
    b.box((-9, 2, 12), (-3, 2, 12), "stripped_spruce_wood")
    b.box((-9, 3, 12), (-3, 3, 12), "spruce_slab[type=top]")
    for x in (-9, -7, -5, -3):
        b.set(x, 4, 12, "flower_pot" if x % 4 else "potted_fern")
    b.box((3, 1, 12), (9, 1, 12), "barrel[facing=north]")
    b.box((3, 2, 12), (9, 2, 12), "stripped_spruce_wood")
    b.box((3, 3, 12), (9, 3, 12), "spruce_slab[type=top]")
    for x in (3, 5, 7, 9):
        b.set(x, 4, 12, "decorated_pot" if x % 2 else "flower_pot")
    # +x+z / -x+z：两座带遮阳棚的摊位
    for cx, awning in ((5, "orange_wool"), (-9, "yellow_wool")):
        b.box((cx, 1, 6), (cx + 3, 1, 9), "spruce_planks")
        for x in (cx, cx + 3):
            b.box((x, 2, 9), (x, 4, 9), "stripped_spruce_log")
        b.box((cx, 5, 5), (cx + 3, 5, 9), awning)
        b.box((cx, 4, 5), (cx + 3, 4, 5), awning)
        b.set(cx + 1, 2, 6, "barrel[facing=up]")
        b.set(cx + 2, 2, 6, "decorated_pot")
        b.set(cx + 1, 2, 8, "hay_block[axis=y]")
        b.set(cx + 2, 2, 8, "composter")
    # 天平与钱箱（-x-z）
    b.box((-11, 1, -11), (-9, 1, -9), "spruce_planks")
    b.set(-10, 2, -10, "gold_block")
    b.set(-10, 3, -10, "lantern")
    b.set(-11, 2, -9, "decorated_pot")
    b.set(-9, 2, -11, "chest[facing=east]")
    b.set(-10, 4, -10, "chain[axis=y]")
    # +x-z：杂货与拎筐
    crates(b, 5, 7, -11, -9, 2, "hay_block[axis=y]")
    b.set(9, 1, -11, "barrel[facing=up]")
    b.set(9, 2, -11, "barrel[facing=up]")
    b.set(8, 1, -12, "bell[attachment=floor,facing=north]")
    # 灯串
    for x in (-6, 0, 6):
        b.set(x, h - 2, 10, "lantern[hanging=true]")
        b.set(x, h - 1, 10, "chain[axis=y]")
    for x, z in ((-8, 8), (8, 8), (-8, -8), (8, -8)):
        hung(b, x, h - 1, z)


# ------------------------------------------------------------------ 黑市

def blackmarket_decor(b, h):
    rug(b, -2, 3, 2, 11, "black", "gray")
    # 两只铁笼（角位）
    for x0 in (-11, 9):
        b.box((x0, 1, 4), (x0 + 2, 1, 6), "polished_blackstone")
        b.shell(x0, x0 + 2, 2, 4, 4, 6, "iron_bars")
        b.box((x0, 5, 4), (x0 + 2, 5, 6), "polished_blackstone_slab[type=top]")
        b.set(x0 + 1, 2, 5, "soul_lantern")
    # 铁栅隔断（-x+z）
    b.box((-13, 1, 8), (-13, 5, 11), "iron_bars")
    b.box((-11, 2, 8), (-11, 5, 8), "iron_bars")
    b.set(-12, 1, 9, "ancient_debris")
    b.set(-12, 2, 9, "ancient_debris")
    b.set(-12, 1, 10, "gilded_blackstone")
    # 灵魂火盆（+x+z）
    b.set(9, 1, 9, "polished_blackstone")
    b.set(9, 2, 9, "soul_campfire[lit=true,facing=north]")
    b.set(10, 1, 10, "polished_blackstone")
    b.set(10, 2, 10, "soul_lantern")
    b.set(11, 1, 9, "chain[axis=y]")
    b.set(11, 2, 9, "chain[axis=y]")
    b.set(11, 3, 9, "chain[axis=y]")
    # 柜台与赃物（+z 墙）
    b.box((-7, 1, 12), (-1, 1, 12), "polished_blackstone")
    b.box((-7, 2, 12), (-1, 2, 12), "gilded_blackstone")
    b.set(-5, 3, 12, "gold_block")
    b.set(-3, 3, 12, "ender_chest[facing=north]")
    b.box((1, 1, 12), (7, 1, 12), "polished_blackstone")
    b.box((1, 2, 12), (1, 2, 12), "chiseled_polished_blackstone")
    b.set(3, 2, 12, "ender_chest[facing=north]")
    b.set(5, 2, 12, "amethyst_block")
    b.set(7, 2, 12, "decorated_pot")
    # -z 侧：赌桌、金堆
    b.box((-11, 1, -11), (-9, 1, -9), "polished_blackstone")
    b.set(-10, 2, -10, "gold_block")
    b.set(-10, 3, -10, "brown_candle[candles=3,lit=true]")
    crates(b, 4, 6, -11, -10, 2, "polished_blackstone_slab[type=bottom]")
    b.set(9, 1, -11, "barrel[facing=up]")
    b.set(9, 2, -11, "decorated_pot")
    # 吊链
    for x, z in ((-8, 8), (8, 8), (-8, -8), (8, -8), (0, 8)):
        b.set(x, h - 1, z, "chain[axis=y]")
        b.set(x, h - 2, z, "chain[axis=y]")
        b.set(x, h - 3, z, "soul_lantern[hanging=true]")
    b.set(0, h - 1, 0, "chain[axis=y]")
    b.set(0, h - 2, 0, "chain[axis=y]")
    b.set(0, h - 3, 0, "soul_lantern[hanging=true]")


# ------------------------------------------------------------------ 道具房

def item_room_decor(b, h):
    b.box((-1, 1, 4), (1, 1, 10), "red_carpet")
    b.box((-3, 1, 4), (3, 1, 4), "black_carpet")
    # 展柜（四象限各一座）
    for x, z in ((-10, 4), (9, 4), (-10, 9), (9, 9)):
        b.box((x, 1, z), (x + 1, 1, z + 1), "polished_tuff")
        b.box((x, 2, z), (x + 1, 2, z + 1), "glass")
        b.box((x, 3, z), (x + 1, 3, z + 1), "polished_tuff_slab[type=top]")
        b.set(x, 4, z, "end_rod[facing=up]")
    # 天鹅绒围栏
    for x in (-3, 3):
        b.set(x, 1, 3, "dark_oak_fence")
        b.set(x, 2, 3, "gold_block")
    b.box((-2, 1, 3), (2, 1, 3), "red_carpet")
    # 帷幕（-x / +x 墙）
    for x in (-13, 13):
        b.box((x, 1, 7), (x, 6, 8), "red_wool")
        b.box((x, 7, 6), (x, 7, 9), "gold_block")
    # 墙上展板（-x 嵌入）
    b.box((-13, 2, -6), (-13, 6, -2), "cut_copper")
    b.box((-12, 3, -5), (-12, 5, -3), "tinted_glass")
    b.set(-12, 4, -4, "amethyst_cluster[facing=west]")
    # 长凳（+z 两侧）
    for x0 in (-9, 5):
        b.box((x0, 1, 11), (x0 + 3, 1, 11), "polished_tuff_slab[type=top]")
        b.set(x0, 2, 11, "polished_tuff_wall")
    # 角落盆栽与箱
    crates(b, 5, 6, -11, -10, 2)
    plant(b, -11, 1, -11, "potted_azalea_bush")
    plant(b, 11, 1, -11, "potted_fern")
    chandelier(b, h, "lantern", "gold_block", 2)
