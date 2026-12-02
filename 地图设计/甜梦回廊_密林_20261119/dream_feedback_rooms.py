"""Room construction and readable combat boundaries."""
from math import cos, sin, tau

from architecture import Build, LEAVES, room_parts
from dream_feedback import F, G, N
from dream_item_room import STANDS
from floor_route_map import DIMS
from forest_new_interiors import blade_clear_arena


def rooms(p):
    for variant in range(3):
        boss = G + f"shell/boss_{variant}"
        p.mc(boss, f"execute if dimension {DIMS[0]} run return run function {N}rooms/stag",
             *p.read(boss))
        shell, _ = room_parts("item_room", variant)
        p.mc(G + f"shell/item_room_{variant}", *shell, *item_room())
    p.fix("rooms/stag", *stag_room())
    plinths(p)
    for kind, rows in native_services().items():
        for variant in range(3):
            p.mc(G + f"detail/{kind}_{variant}", *rows)
    telegraphs(p)
    weapon_cues(p)


def plinths(p):
    from dream_feedback_draw import piece
    body=[]
    for row in p.read("fallenitem:room/exhibit_stock"):
        body.append(row)
        if "add fi.fixed" in row:
            pos=row.partition(" run ")[0]
            body.append(pos+f" run function {N}rooms/plinth")
    p.mc("fallenitem:room/exhibit_stock",*body)
    p.fix("rooms/plinth",
          "kill @e[type=minecraft:block_display,tag=fi.stand,distance=..0.51]",
          *(row.replace('"dl.set"','"fi.stand"') for row in (
              piece(-.38,0,-.38,.76,.13,.76,"tuff_bricks"),
              piece(-.25,.13,-.25,.50,.34,.50,"chiseled_tuff"),
              piece(-.35,.47,-.35,.70,.115,.70,"polished_tuff"),
              piece(-.27,.585,-.27,.54,.019,.54,"green_wool"))))


def stag_room():
    b = Build(relative=True)
    b.box((-17,12,-17),(17,12,17),"dark_oak_wood")
    b.box((-16,11,-16),(16,11,16),LEAVES)
    b.box((-12,11,-12),(12,11,12),"spruce_planks")
    b.shell(-13,13,10,11,-13,13,"dark_oak_wood")
    for offset in (-11,-6,0,6,11):
        b.box((-12,10,offset),(12,10,offset),"dark_oak_log[axis=x]")
        b.box((offset,10,-12),(offset,10,12),"dark_oak_log[axis=z]")
    for x in (-8,0,8):
        for z in (-8,0,8):
            b.set(x,10,z,"ochre_froglight")
            b.set(x,9,z,"dark_oak_trapdoor[half=top]")
    b.disk(0,0,0,11,11,"mossy_stone_bricks")
    b.disk(0,0,0,10,10,"packed_mud")
    b.disk(0,0,0,7,7,"coarse_dirt")
    for x,z in ((0,-8),(8,0),(0,8),(-8,0)):
        b.set(x,0,z,"chiseled_tuff")
    return blade_clear_arena()+b.lines


def item_room():
    b=Build(relative=True)
    b.disk(0,0,-2,7,5,"mossy_stone_bricks")
    b.disk(0,0,-2,6,4,"tuff_bricks")
    b.disk(0,0,-2,5,3,"polished_tuff")
    for x,z in STANDS:
        b.set(int(x//1),0,int(z//1),"chiseled_tuff")
    for x in (-7,7):
        b.box((x,1,-8),(x,6,-8),"stripped_dark_oak_log")
        b.box((x,1,-5),(x,5,-5),"dark_oak_log")
        b.box((x,6,-9),(x,6,-5),"dark_oak_log[axis=z]")
        b.set(x,5,-6,"chain")
        b.set(x,4,-6,"lantern[hanging=true]")
        b.set(x,1,-10,"decorated_pot")
        b.set(x,2,-10,"potted_fern")
    b.box((-7,6,-8),(7,6,-8),"dark_oak_log[axis=x]")
    for x in (-6,-4,-2,2,4,6):
        b.box((x,5,-9),(x+1,5,-9),"spruce_slab[type=top]")
    for x in (-4,4):
        b.box((x-1,1,-9),(x+1,1,-9),"barrel[facing=south]")
        b.box((x-1,2,-9),(x+1,2,-9),"dark_oak_slab[type=bottom]")
        b.set(x,3,-9,"potted_azalea_bush")
    return b.lines


def native_services():
    # Structural framing sits outside the service interaction line and the four exits.
    palettes = {
        "safe": ("spruce_planks","stripped_spruce_log","spruce_slab","brown_carpet", "lantern"),
        "forge": ("polished_deepslate","deepslate_bricks","polished_blackstone_slab","tuff_bricks","lantern"),
        "astrology": ("polished_tuff","tuff_bricks","waxed_oxidized_cut_copper_slab","blue_carpet","soul_lantern"),
        "gamble": ("dark_oak_planks","stripped_dark_oak_log","dark_oak_slab","red_carpet","lantern"),
        "rental": ("spruce_planks","dark_oak_log","spruce_slab","green_carpet","lantern"),
        "merchant": ("smooth_sandstone","stripped_spruce_log","spruce_slab","orange_carpet","lantern"),
        "blackmarket": ("polished_blackstone","deepslate_tiles","polished_blackstone_slab","purple_carpet","soul_lantern"),
    }
    from forest_new_interiors import interiors
    for_kind = dict(interiors())
    built = {}
    for kind,(floor,pier,roof,runner,lamp) in palettes.items():
        b=Build(relative=True)
        for sign in (-1,1):
            lo,hi=sorted((sign*10,sign*2))
            b.box((lo,0,-11),(hi,0,-4),floor)
            for x in (lo,hi):
                b.box((x,1,-11),(x,5,-11),pier)
                if abs(x)>3:
                    b.box((x,1,-5),(x,5,-5),pier)
                    b.box((x,6,-11),(x,6,-5),roof+"[type=top]")
            b.box((lo,6,-11),(hi,6,-11),pier)
            b.box((lo,6,-9),(hi,6,-9),roof+"[type=top]")
            b.box((lo,6,-7),(hi,6,-7),roof+"[type=top]")
            b.set(sign*8,5,-7,"chain[axis=y]")
            b.set(sign*8,4,-7,lamp+"[hanging=true]")
            if runner.endswith("_carpet"):
                for x in range(lo+1,hi):
                    b.set(x,1,-4,runner)
        built[kind] = b.lines + for_kind[kind]
    return built


def circle(radius, color, points=28, force=True):
    return tuple(
        f"particle minecraft:dust{{color:[{color}],scale:1.25}} "
        f"~{radius*cos(i*tau/points):.3f} ~.14 ~{radius*sin(i*tau/points):.3f} 0 0 0 0 1 "
        + ("force" if force else "normal")+" @a[distance=..40]"
        for i in range(points))


def telegraphs(p):
    for sub,color in (("root","1.0,.24,.13"),("buff",".34,.86,.73"),("star",".90,.66,1.0")):
        p.fix("cue/"+sub, *circle({"root":2,"buff":5,"star":2.7}[sub],color))
    for key in ("ring_show","sweep_show","resin_lines"):
        name=F+"combat/mobs/"+key
        original=p.read(name)
        rows=[row.replace(" normal @a", " force @a") for row in original]
        if key=="ring_show":
            rows.append(f"function {N}cue/root")
        p.mc(name,*rows)
    for key in ("rush_cue","rush_rail/left","rush_rail/right"):
        name=F+"stag/geometry/"+key
        p.mc(name,*(row.replace("0.69,0.79,0.35","1.0,0.30,0.10")
                    .replace("scale:0.84","scale:1.25").replace(" normal @a"," force @a")
                    for row in p.read(name)))
    for card in ("empress","emperor","hanged","devil","moon","sun"):
        name="fallentarot:arc/field/ring_"+card
        p.mc(name, *circle(2.7, "1.0,.43,.21" if card in ("sun","devil") else ".58,.83,.81"))
    banner="fallenitem:effect/banner/second"
    p.mc(banner, f"execute if score #phase sd.floor matches 2 run function {N}cue/buff", *p.read(banner))


def weapon_cues(p):
    p.asset("data/manacore/tags/function/event/cooldown_start.json",
            '{"values":["fallenfix:cue/cast"]}')
    p.fix("cue/cast",
          "execute unless entity @s[tag=sd.floor_hud,tag=zx.rg_active] run return 0",
          "execute unless score #phase sd.floor matches 2 run return 0",
          f"execute if data storage manacore:ctx skill run function {N}cue/weapon with storage manacore:ctx")
    kinds = (
        ("lightning","electric_spark"), ("freeze","snowflake"), ("liuhuo","flame"),
        ("yehuo","soul_fire_flame"), ("yuanhai","splash"), ("dream","enchant"),
        ("shixin","damage_indicator"),
    )
    p.fix("cue/weapon",
          '$execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{skill:"$(skill)"}] run return 0',
          *(f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{tags:["{tag}"]}}] at @s anchored eyes positioned ^ ^-.5 ^1 run return run function {N}cue/weapon_{tag}' for tag,_ in kinds),
          "execute at @s anchored eyes positioned ^ ^-.4 ^.8 run particle minecraft:crit ~ ~ ~ .25 .2 .25 .03 7 force @a[distance=..24]")
    for label,particle in kinds:
        p.fix("cue/weapon_"+label,
              f"particle minecraft:{particle} ~ ~ ~ .35 .24 .35 .06 12 force @a[distance=..24]",
              f"particle minecraft:{particle} ^ ^-.12 ^.72 .24 .15 .24 .04 7 force @a[distance=..24]")
