"""A visible astral altar, room messages, and temporary-life readout."""
from architecture import Build
from dream_feedback_draw import piece, text
from dream_items import j
from dream_route_recovery import F, N, RUN


ASTRAL = "fallenrooms:astral/"
ROGUE = "fallendream:rogue/"
HUD = "zx:look"


def stage(p):
    astro(p)
    health(p)
    gap = 'tellraw @s {text:"\\n\\n\\n"}'
    for room in ("combat","elite","event","boss","safe","forge","gamble","rental"):
        name = F+"room/info/"+room
        p.mc(name,gap,*p.read(name))


def astro(p):
    p.mc(ROGUE+"detail/service/astrology",*observatory())
    p.mc(ASTRAL+"build",
         'execute positioned ~.5 ~.55 ~-7.5 if entity @e[type=minecraft:interaction,tag=fnv.astrolabe,distance=..0.2] run return 0',
         'execute positioned ~-4.5 ~ ~-7.5 run kill @e[type=minecraft:interaction,tag=fr.astrolabe,distance=..0.2]',
         '$execute positioned ~.5 ~ ~-7.5 run function fallennav:astral/piece {cell:$(cell)}')
    p.mc(N+"astral/piece",
         'summon minecraft:interaction ~ ~.55 ~ {Tags:["fr.astrolabe","fnv.astrolabe","sd.floor_junction"],width:1.8f,height:1.8f,response:1b}',
         '$scoreboard players set @e[type=minecraft:interaction,tag=fnv.astrolabe,distance=..0.7,limit=1] fr.astro_room $(cell)',
         *(row.replace('"dl.set"','"sd.floor_junction","fnv.astral_decor"') for row in (
              piece(-.70,.66,-.70,1.40,.15,1.40,"polished_blackstone"),
              piece(-.58,.81,-.58,1.16,.07,1.16,"waxed_oxidized_cut_copper"),
              piece(-.40,.88,-.40,.8,.042,.8,"polished_blackstone"),
              piece(-.24,.923,-.24,.48,.035,.48,"waxed_cut_copper"))),
         'summon minecraft:item_display ~ ~1.24 ~ {Tags:["sd.floor_junction","fnv.astral_decor"],item:{id:"minecraft:amethyst_shard",count:1},billboard:"center",brightness:{block:15,sky:15},item_display:"fixed",transformation:{translation:[0f,0f,0f],scale:[0.72f,0.72f,0.72f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
         text(0,1.98,0,j([{"text":"星盘","color":"#e8ccff","bold":True},{"text":"\n右击领取天赋","color":"#e6d7be"}]),"fnv.astral_decor",.72).replace('Tags:["fnv.astral_decor"]','Tags:["fnv.astral_decor","sd.floor_junction"]'))
    p.mc(N+"astral/install", f'$execute positioned $(x) 81 $(z) align xyz run function {ASTRAL}build {{cell:$(cell)}}')
    p.mc(F+"astrology/show",
         f'execute if data storage {RUN} inspected{{kind:"astrology"}} run function {N}astral/install with storage {RUN} inspected',
         f'execute store result score #astro_floor sd.floor run data get storage {RUN} floor',
         'execute unless score @s sd.astro_floor = #astro_floor sd.floor run title @s actionbar {text:"右击星盘领取天赋",color:"#d9bcff"}')


def observatory():
    b=Build(relative=True)
    # Three nested rings point the four entrances toward the same instrument.
    b.disk(0,0,-3,9,9,"polished_tuff")
    b.disk(0,0,-3,8,8,"waxed_oxidized_cut_copper")
    b.disk(0,0,-3,7,7,"polished_blackstone")
    b.disk(0,0,-3,6,6,"tuff_bricks")
    b.box((-1,0,-10),(1,0,-4),"chiseled_tuff")
    b.box((-1,0,-3),(1,0,6),"chiseled_polished_blackstone")
    b.set(0,1,-8,"chiseled_tuff")
    b.shell(-4, 4, 0, 0, -10, -4, "waxed_weathered_cut_copper")
    for x in (-4, 4):
        b.box((x, 1, -10), (x, 4, -10), "polished_blackstone_bricks")
        b.set(x, 1, -10, "chiseled_polished_blackstone")
        b.set(x, 5, -10, "waxed_oxidized_cut_copper")
        b.box((x, 5, -10), (x, 5, -7), "waxed_oxidized_cut_copper_slab[type=top]")
        b.set(x, 4, -7, "chain[axis=y]")
        b.set(x, 3, -7, "soul_lantern[hanging=true]")
    b.box((-3, 5, -10), (-2, 5, -10), "waxed_weathered_cut_copper_stairs[facing=east,half=top]")
    b.box((2, 5, -10), (3, 5, -10), "waxed_weathered_cut_copper_stairs[facing=west,half=top]")
    b.box((-1, 6, -10), (1, 6, -10), "waxed_cut_copper_slab[type=top]")
    for x in (-3,3):
        b.box((x,1,-9),(x,6,-9),"polished_tuff")
        b.set(x,1,-9,"chiseled_tuff_bricks")
        b.set(x,6,-9,"waxed_exposed_cut_copper")
        facing="east" if x<0 else "west"
        b.set(x//abs(x)*2,6,-9,f"polished_tuff_stairs[facing={facing},half=top]")
        b.set(x,4,-8,"soul_lantern[hanging=true]")
        b.set(x,5,-8,"polished_tuff_slab[type=top]")
    b.box((-2,7,-9),(2,7,-9),"waxed_oxidized_cut_copper")
    b.box((-1,8,-9),(1,8,-9),"waxed_cut_copper")
    b.set(0,7,-9,"pearlescent_froglight")
    b.set(0,6,-9,"tinted_glass")
    for sign in (-1,1):
        x=sign*9
        b.box((x,1,-10),(x,3,-5),"chiseled_bookshelf[facing="+("east" if sign<0 else "west")+"]")
        b.box((x,4,-10),(x,4,-5),"polished_tuff_slab[type=bottom]")
        b.box((x-sign,1,-8),(x-sign,1,-6),"polished_tuff_slab[type=top]")
        b.set(x-sign,2,-7,"potted_fern")
        for z in (-6,1,7):
            b.set(sign*6,0,z,"pearlescent_froglight")
            b.set(sign*6,1,z,"light_gray_stained_glass")
    return b.lines


def health(p):
    # The shared temporary-life pool has a 60-second default. Use its existing clock.
    prefix="fallendream:lib/thp/"
    for name in ("clear","clear_soft"):
        p.mc(prefix+name,*p.read(prefix+name),"scoreboard players set @s fnv.math 0")
    p.mc(prefix+"set",*p.read(prefix+"set"), "scoreboard players operation @s fnv.math = @s zx.thp")
    p.around(prefix+"tick", "if score #thp_real zx.meta matches ..0",
             "scoreboard players operation @s fnv.math = #thp_real zx.meta",
             "scoreboard players set #round fnv.math 100", "scoreboard players add @s fnv.math 99",
             "scoreboard players operation @s fnv.math /= #round fnv.math")
    p.mc(F+"run/mirror_text", *p.read(F+"run/mirror_text"),
         f"execute if entity @s[tag=zx.thp_on] if score @s zx.thp_end > #now manacore.meta run function {N}hud/thp")
    p.mc(N+"hud/thp",
         f'data modify storage {HUD} xline append value {{text:"  临生 ",color:"gold",extra:[{{score:{{name:"@s",objective:"fnv.math"}}}}]}}')

    # Equipment timings live in the base pack. The floor only supplies the legacy Foresight note.
    for kind,key in (("sword","oath_victory"),("axe","no_return"),("armor","intent"),("armor","overflow"),("staff","foresight")):
        file=f"fallendream:equipment/{kind}/{key}/give"
        old=p.read(file)
        if key == "foresight":
            label = "临时生命持续 15 秒。"
            new=j({"text":label,"color":"gray","italic":False})
            old = [row.replace("],custom_data=",f",{new}],custom_data=",1)
                   if row.startswith("give @s ") and label not in row else row for row in old]
        p.mc(file,*old)

    # The ordered lore source is also used when upgrade text is rebuilt on old equipment.
    lore="fallendream:lore/base_dispatch"
    lines=[]
    for row in p.read(lore):
        if 'src{id:"foresight"}' in row and " lore set value " in row and row.endswith("]"):
            row=row[:-1]+',{text:"临时生命持续 15 秒。",color:"gray",italic:0b}]'
        lines.append(row)
    p.mc(lore,*lines)
    for name,ticks in (("axe/detach/thp5",100),("armor/cross_dream/ol_thp",300)):
        path="fallendream:equipment/"+name
        p.mc(path,*(row.replace("fallendream:lib/thp/add",f"fallennav:hud/grant_timed {{ticks:{ticks}}}")
                    if "function fallendream:lib/thp/add" in row and not row.startswith("#") else row for row in p.read(path)))
    p.mc(N+"hud/grant_timed",
         "scoreboard players set #previous fnv.math 0",
         "execute if entity @s[tag=zx.thp_on] run scoreboard players operation #previous fnv.math = @s zx.thp_end",
         "function fallendream:lib/thp/add",
         "execute unless entity @s[tag=zx.thp_on] run return 0",
         "scoreboard players operation @s zx.thp_end = #now manacore.meta",
         "$scoreboard players add @s zx.thp_end $(ticks)",
         "scoreboard players operation @s zx.thp_end > #previous fnv.math")
