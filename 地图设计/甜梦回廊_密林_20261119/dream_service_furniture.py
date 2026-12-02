"""Furniture groups that replace the fittings inside individual alcoves."""

from dream_feedback_draw import piece


# Each group sits wholly inside its room's existing bay. The astronomy
# alcoves already have built-in fixtures and keep their original layout.
SEATS = {
    "safe": ((6, 8, "bench_back_long_0"), (5, 6, "chair_arm_1")),
    "gamble": ((-9, 9, "bench_back_long_0"), (7, 9, "bench_back_long_2")),
    "rental": ((9, 7, "bench_back_long_2"),),
    "item_room": ((-8, 11, "bench_back_long_2"),),
}

COUNTERS = {
    "merchant": ((-4, -7, 3), (2, -7, 1)),
    "blackmarket": ((-6, -7, 5), (2, -7, 3)),
}


def lowered(bearing, x, y, z, width, height, depth, material):
    return piece(x,y,z,width,height,depth,material).replace('"dl.set"', f'"furn.room_fit","fsrv.{bearing}"')


def foundation(x, z, length):
    end = x + length - 1
    return [f"fill ~{x} ~ ~{z} ~{end} ~1 ~{z} minecraft:air",
            f"fill ~{x} ~ ~{z} ~{end} ~ ~{z} minecraft:barrier",
            *(f'summon minecraft:marker ~{i+.5:g} ~ ~{z+.5:g} '
              '{Tags:["furn.room_fit","fsrv.fixture_base"]}' for i in range(x,end+1))]


def stock_counter(kind, x, z, length):
    """One continuous case per booth, directly under the old stock slots."""
    body, inset, rim, surface = (
        ("dark_oak_planks", "stripped_dark_oak_wood", "waxed_exposed_cut_copper", "spruce_planks")
        if kind == "merchant" else
        ("polished_blackstone", "polished_deepslate", "waxed_oxidized_cut_copper", "crying_obsidian")
    )
    rows = foundation(x,z,length)
    solid = lambda a,b,c,d,e,f,m: lowered("counter",a,b,c,d,e,f,m)
    rows += [solid(x+.06,0,z+.11,length-.12,.12,.76,body),
             solid(x+.10,.12,z+.15,length-.2,.68,.68,body),
             solid(x+.02,.8,z+.05,length-.04,.06,.9,rim),
             solid(x+.02,.86,z+.05,length-.04,.12,.9,surface)]
    for cell in range(length):
        rows += [solid(x+cell+.16,.24,z+.83,.68,.47,.055,inset),
                 solid(x+cell+.45,.49,z+.885,.10,.09,.06,rim)]
    return rows


def workstation(kind, start, z, length, frame, wood, mat):
    """Open-legged fitted worktop with room-specific finish and contents."""
    rows = foundation(start,z,length)
    def put(x,y,zz,w,h,d,material):
        rows.append(lowered(kind,x,y,zz,w,h,d,material))

    for leg in (start+.14, start+length-.32):
        for depth in (z+.13, z+.72):
            put(leg,0,depth,.18,.79,.16,frame)
    put(start+.14,.27,z+.15,length-.28,.1,.67,frame)
    put(start+.05,.74,z+.08,length-.1,.18,.84,wood)
    put(start+.33,.92,z+.22,length-.66,.025,.49,mat)
    if kind == "forge":
        put(start+.15,.92,z+.25,.43,.10,.55,"iron_block")
        put(start+.61,.92,z+.31,.31,.14,.27,"raw_iron_block")
        put(start+1.92,.93,z+.28,.55,.16,.4,"deepslate_tiles")
    elif kind == "gamble":
        for ox,oz,chip in ((.55,.30,"gold_block"),(.78,.53,"waxed_cut_copper"),(1.59,.41,"quartz_block")):
            put(start+ox,.945,z+oz,.16,.07,.16,chip)
    elif kind == "rental":
        put(start+.46,.92,z+.27,.33,.15,.37,"brown_wool")
        put(start+.51,1.07,z+.31,.22,.11,.26,"orange_terracotta")
        put(start+1.67,.92,z+.19,.62,.06,.47,"polished_andesite")
    elif kind == "item_room":
        put(start+.36,.945,z+.31,.35,.29,.39,"amethyst_block")
        put(start+1.57,.945,z+.29,.51,.23,.41,"oxidized_cut_copper")
    return rows


def custom_fixtures(kind):
    if kind in COUNTERS:
        return [line for x,z,length in COUNTERS[kind] for line in stock_counter(kind,x,z,length)]
    designs = {
        "safe": (6,6,3,"stripped_spruce_wood","spruce_planks","brown_wool"),
        "forge": (-10,7,3,"deepslate_tiles","polished_deepslate","smooth_stone"),
        "gamble": (-9,7,3,"stripped_dark_oak_wood","dark_oak_planks","red_wool"),
        "rental": (7,9,3,"stripped_spruce_wood","spruce_planks","green_wool"),
        "item_room": (-10,9,3,"polished_tuff","waxed_weathered_cut_copper","black_wool"),
    }
    return workstation(kind,*designs[kind]) if kind in designs else []
