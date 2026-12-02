"""Extend the live mine roster with three player-approved creatures."""

from argparse import ArgumentParser
from pathlib import Path

from dream_items import j
from migrate_world_resources import WORLD
from mine_combat import ACTIVE, AIR, ANCHORS, AUDIENCE, CREATURES, DIM, F, N, MineOverlay, TEAMS, entity_nbt, near
from mine_attacks import block_dust, ring


PACK = "zzzzzzzzzzzzzzzzzzzzzzzz_fallendream_mine_encounters"
ROOT = N+"added/"
RUN = F+"run"
HURT = "fallendream:internal/hurt/enemy_hit"
ALIVE = "nbt=!{Health:0.0f}"
NEW = {
    "chain": (2, "skeleton", "牵索工", 30, 3, .22, 1, "waxed_exposed_cut_copper", None, None, None),
    "beetle": (1, "silverfish", "石铃虫", 12, 2, .29, 1, None, None, None, None),
    "anvil": (3, "husk", "砧背", 42, 6, .18, 1.02, None, None, None, None),
}
ROSTERS = {
    "normal": (("chain","wall","bog","beetle","stone"),("anvil","wall","beetle","bog")),
    "hard": (("chain","anvil","bog","thrower","beetle"),("chain","wall","beetle","lava")),
    "elite": (("anvil","chain","caged","thrower","beetle"),("anvil","lava","thrower","beetle")),
}
MATH = "fm.roll"
GATE = "fm.pose"
FACE = "fm.front_probe"
FACE_MARKER = f"@e[type=marker,tag={FACE},distance=..2,limit=1]"
ROCK = "fm.chain_rock"
BOARD = "fm.anvil_board"
WATCH = f"@e[type=marker,tag=fm.observing,distance=0..,limit=1]"
AMBER = "minecraft:dust{color:[.95,.61,.24],scale:.82}"
WHITE = "minecraft:dust{color:[.98,.96,.89],scale:.84}"


def fn(p, name, *rows):
    p.mc(ROOT+name,*rows)


def append(p, path, *extra):
    p.mc(path,*p.read(path),*extra)


def hurt(target, amount, tail=""):
    return f"function {HURT} " + j({"target":target,"amount":str(amount),"type":"minecraft:mob_attack","tail":tail,"dedup":"0"})


def block_model(name, block, scale, offset):
    return (
        '{Tags:["fm.effect","'+name+'"],block_state:{Name:"minecraft:'+block+'"},'
        f'transformation:{{translation:{offset},scale:{scale},left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}},'
        'teleport_duration:1,shadow_radius:0f,width:1.8f,height:1.8f}'
    )


def spawn(p):
    catalog={**CREATURES,**NEW}
    for tier, added in ROSTERS.items():
        first=len(TEAMS[tier])+1
        last=first+len(added)-1
        p.mob("encounter/"+tier,
              f"execute store result score #team fm.roll run random value 1..{last}",
              *(f"execute if score #team fm.roll matches {i} run function {N}encounter/{tier}_{i}"
                for i in range(1,last+1)))
        for i, team in enumerate(added,first):
            ground=iter((*ANCHORS,(0,-5)))
            rows=[]
            for kind in team:
                if kind in ("wall","lava"):
                    rows.append(f"function {N}spawn/{kind}")
                else:
                    x,z=next(ground)
                    rows.append(f'execute positioned ~{x} ~ ~{z} run function {N}spawn/ground {{kind:"{kind}"}}')
            points=sum(catalog[kind][0] for kind in team)
            p.mob(f"encounter/{tier}_{i}",
                  f"scoreboard players set #mob_budget sd.floor {points}",
                  f"data modify storage {RUN} encounter_team set value {j(team)}",*rows)
    for kind in NEW:
        nbt=entity_nbt(kind,catalog)
        nbt=nbt[:-1]+",NoAI:1b,drop_chances:{head:0f,chest:0f}}"
        if kind=="beetle":
            crystals=[]
            for sx,y,sz,height in ((-.19,-.11,-.21,.15),(-.07,-.08,-.04,.17),(.04,-.115,.11,.12)):
                model=block_model("fm.beetle_calcite","calcite",f"[.14f,{height}f,.17f]",f"[{sx}f,{y}f,{sz}f]")
                crystals.append('{id:"minecraft:block_display",'+model[1:])
            nbt=nbt[:-1]+",Passengers:["+','.join(crystals)+"]}"
        rows=[f"summon {NEW[kind][1]} ~ ~ ~ {nbt}"]
        if kind!="beetle":
            rows.append(f"execute as @e[tag=fm.{kind},distance=..0.12] unless score @s fm.id matches 1.. at @s run function {ROOT}{kind}/init")
        p.mob("spawn/"+kind,*rows)
    for kind,model,block,scale,offset in (
        ("chain",ROCK,"cobbled_deepslate","[.48f,.45f,.48f]","[-.24f,-.06f,-.24f]"),
        ("anvil",BOARD,"polished_deepslate","[1.05f,.82f,.15f]","[-.525f,-.41f,-.075f]"),
    ):
        fn(p,kind+"/init",
           "scoreboard players add #id fm.id 1",
           "scoreboard players operation @s fm.id = #id fm.id",
           f"execute summon minecraft:block_display run function {ROOT}{kind}/model",
           *(("execute summon minecraft:marker run function "+N+'watch/register {kind:"chain"}',) if kind=="chain" else ()))
        fn(p,kind+"/model",
           f"data merge entity @s {block_model(model,block,scale,offset)}",
           "scoreboard players operation @s fm.id = #id fm.id")
    watch=N+"watch/tick"
    p.around(watch,"watch/scatter",
             f"execute if entity @s[tag=fm.watch_chain] run return run function {ROOT}chain/death",after=True)
    watch=N+"watch/save"
    p.mc(watch,
         f"execute if entity @s[tag=fm.chain] run tp {WATCH} ~ ~ ~ ~ 0",
         *p.read(watch))
    # A slab can be repositioned each tick from the owner. Link by score
    # because multiple chain workers can occupy the same few blocks.
    def pose(kind, tag, variants):
        for label, where in variants:
            fn(p,f"{kind}/pose/{label}",
               "scoreboard players operation #model fm.id = @s fm.id",
               f"execute rotated ~ 0 positioned {where} as @e[type=minecraft:block_display,tag={tag},distance=..24] "
               "if score @s fm.id = #model fm.id run tp @s ~ ~ ~ ~ 0")
    pose("chain",ROCK,(("drag","^ ^.10 ^-1.35"),("wind","^ ^.42 ^1.85"),("bomb","^ ^.14 ^")))
    pose("anvil",BOARD,(("carry","^ ^.70 ^.52"),("brace","^ ^1.08 ^.67"),("drag","^ ^.34 ^.74")))
    fn(p,"model/orphan",
       "scoreboard players operation #model fm.id = @s fm.id",
       "scoreboard players set #found fm.roll 0",
       "execute as @e[tag=fm.actor,scores={fm.id=1..},distance=0..] if score @s fm.id = #model fm.id run scoreboard players set #found fm.roll 1",
       "execute as @e[type=marker,tag=fm.chain_death,distance=0..] if score @s fm.id = #model fm.id run scoreboard players set #found fm.roll 1",
       "execute as @e[type=marker,tag=fm.bomb_chain,distance=0..] if score @s fm.id = #model fm.id run scoreboard players set #found fm.roll 1",
       "execute if score #found fm.roll matches 0 run kill @s")


def walking(p):
    fn(p,"face",
       f"execute facing entity {near(24)} feet rotated ~ 0 run tp @s ~ ~ ~ ~ 0")
    # Half-step clearance with a one-block rise/drop for uneven caves.
    fn(p,"walk",
       f"$execute rotated ~ 0 positioned ^ ^ ^$(pace) if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} "
       f"unless block ~ ~-.1 ~ {AIR} run return run tp @s ~ ~ ~",
       f"$execute rotated ~ 0 positioned ^ ^.49 ^$(pace) if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} "
       f"unless block ~ ~-.5 ~ {AIR} run return run tp @s ~ ~ ~",
       f"$execute rotated ~ 0 positioned ^ ^1 ^$(pace) if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} "
       f"if block ~ ~2 ~ {AIR} unless block ~ ~-.1 ~ {AIR} run return run tp @s ~ ~ ~",
       f"$execute rotated ~ 0 positioned ^ ^-.49 ^$(pace) if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} "
       f"unless block ~ ~-.51 ~ {AIR} run tp @s ~ ~ ~")
    for name, radius, hurt_fn in (("chain",4,"chain/hit"),("anvil",3,"anvil/hit")):
        fn(p,name+"/arc",
           "tag @s add fm.arc_source",
           f"execute rotated ~ 0 positioned ^ ^ ^1 summon marker run tag @s add {FACE}",
           f"execute rotated ~ 0 as {near(radius,True)} facing entity @s feet rotated ~ 0 "
           f"positioned ^ ^ ^1 if entity @e[type=marker,tag={FACE},distance=..1.001] at @s run function {ROOT}{hurt_fn}",
           f"kill {FACE_MARKER}",
           "tag @s remove fm.arc_source")
        poses=[]
        for angle in range(-60,61,10):
            poses.append(f"execute rotated ~{angle} 0 positioned ^ ^.08 ^{radius} run particle {AMBER} ~ ~ ~ 0 .015 0 0 1 normal")
        for angle in (-60,60):
            for reach in range(1,radius):
                poses.append(f"execute rotated ~{angle} 0 positioned ^ ^.08 ^{reach} run particle {AMBER} ~ ~ ~ 0 .015 0 0 1 normal")
        fn(p,name+"/warn",*poses)


def chain(p):
    fn(p,"chain/tick",
       "execute if score @s fm.cool matches 1.. run scoreboard players remove @s fm.cool 1",
       "execute if score @s fm.hit matches 1.. run scoreboard players remove @s fm.hit 1",
       f"execute if entity @s[tag=fm.chain_wind] run return run function {ROOT}chain/wind",
       f"execute if entity {near(24)} run function {ROOT}face",
       f"execute if entity {near(24)} unless entity {near(1.65)} at @s run function {ROOT}walk {{pace:.17}}",
       f"execute at @s run function {ROOT}chain/drag",
       f"execute if score @s fm.hit matches 1.. run return 0",
       f"execute at @s if entity {near(1.9)} run function {ROOT}chain/swing_roll")
    fn(p,"chain/drag",
       f"function {ROOT}chain/pose/drag",
       *(f"execute rotated ~ 0 positioned ^ ^{y} ^{dist} run particle minecraft:dust{{color:[.47,.44,.40],scale:.52}} "
         "~ ~ ~ 0 0 0 0 1 normal" for y,dist in ((.52,-.25),(.41,-.55),(.27,-.85),(.17,-1.1))))
    fn(p,"chain/swing_roll",
       "scoreboard players set @s fm.hit 23",
       "scoreboard players set #special fm.roll 100",
       "execute unless score @s fm.cool matches 1.. store result score #special fm.roll run random value 1..100",
       f"execute if score #special fm.roll matches ..30 run return run function {ROOT}chain/start",
       f"function {ROOT}chain/basic")
    fn(p,"chain/basic", f'function {N}direct/regular {{reach:1.9}}',
       "scoreboard players set @s fm.hit 23")
    fn(p,"chain/start",
       f"function {ROOT}face",
       "tag @s add fm.chain_wind",
       "scoreboard players set @s fm.age 0",
       "scoreboard players set @s fm.cool 100",
       f"execute at @s run function {ROOT}chain/warn",
       f"playsound minecraft:block.chain.break hostile {AUDIENCE} ~ ~ ~ .85 1.05")
    fn(p,"chain/wind",
       "scoreboard players add @s fm.age 1",
       f"function {ROOT}chain/wind_pose",
       f"execute if score @s fm.age matches 5 run function {ROOT}chain/warn",
       f"execute if score @s fm.age matches 11 run function {ROOT}chain/warn",
       f"execute if score @s fm.age matches 16.. run function {ROOT}chain/live_end")
    fn(p,"chain/wind_pose",
       *(f"execute if score @s fm.age matches {start}..{end} rotated ~{angle} 0 run function {ROOT}chain/pose/wind"
         for start,end,angle in ((0,3,-56),(4,7,-41),(8,11,-23),(12,13,-7),(14,16,18))))
    fn(p,"chain/live_end",
       "tag @s remove fm.chain_wind",
       "scoreboard players set @s fm.hit 12",
       f"function {ROOT}chain/impact")
    fn(p,"chain/impact",
       f"playsound minecraft:block.stone.break hostile {AUDIENCE} ~ ~ ~ .95 .77",
       f"function {ROOT}chain/arc",
       f"execute rotated ~ 0 positioned ^ ^.46 ^2.7 run particle {block_dust('cobbled_deepslate')} ~ ~ ~ .64 .23 .61 .07 22 normal")
    source="@e[tag=fm.arc_source,distance=..4.5,limit=1]"
    fn(p,"chain/hit",
       f"execute store success score #chain_hit fm.roll run {hurt('@s',7,' by '+source)}",
       f"execute if score #chain_hit fm.roll matches 1 at @s run function {ROOT}chain/pull")
    fn(p,"chain/pull",
       *(f"execute at @s if entity {source} unless entity @e[tag=fm.arc_source,distance=..0.7] "
         f"facing entity {source} feet rotated ~ 0 positioned ^ ^ ^.5 "
         f"if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} if block ~ ~1.65 ~ {AIR} "
         f"unless block ~ ~-.35 ~ {AIR} run tp @s ~ ~ ~"
         for _ in range(4)))
    fn(p,"chain/death",
       "tag @s remove fm.watch",
       "tag @s add fm.chain_death",
       "scoreboard players set @s fm.age 0",
       f"execute if entity {near(16)} facing entity {near(16)} feet rotated ~ 0 run tp @s ~ ~ ~ ~ 0",
       f"execute at @s run function {ROOT}chain/warn",
       f"playsound minecraft:block.chain.hit hostile {AUDIENCE} ~ ~ ~ .9 .62")
    fn(p,"chain/death_tick",
       "scoreboard players add @s fm.age 1",
       f"function {ROOT}chain/wind_pose",
       f"execute if score @s fm.age matches 5 run function {ROOT}chain/warn",
       f"execute if score @s fm.age matches 11 run function {ROOT}chain/warn",
       f"execute if score @s fm.age matches 16.. run function {ROOT}chain/throw")
    fn(p,"chain/throw",
       f"function {ROOT}chain/impact",
       "scoreboard players set #attack fm.damage 6000",
       "scoreboard players operation #chain_bomb fm.id = @s fm.id",
       f"function {N}bomb/scatter_origin",
       f'execute rotated ~ 0 positioned ^ ^.16 ^5 summon marker run function {N}bomb/register {{kind:"chain"}}',
       "kill @s")
    patch_bomb(p)


def patch_bomb(p):
    p.around(N+"bomb/register","CustomName",
             "execute if entity @s[tag=fm.bomb_chain] run scoreboard players operation @s fm.id = #chain_bomb fm.id",
             'execute if entity @s[tag=fm.bomb_chain] run data merge entity @s {CustomName:{text:"牵索工"}}',
             after=True)
    p.around(N+"bomb/land","fm.cool 10",
             "execute if entity @s[tag=fm.bomb_chain] run scoreboard players set @s fm.cool 16",
             after=True)
    path=N+"bomb/ring"
    p.mc(path,f"execute if entity @s[tag=fm.bomb_chain] run return run function {ROOT}chain/ring",*p.read(path))
    fn(p,"chain/ring", *ring(2.5,.08,AMBER,20))
    path=N+"bomb/damage"
    p.mc(path,f"execute if entity @s[tag=fm.bomb_chain] run return run function {ROOT}chain/blast",*p.read(path))
    fn(p,"chain/blast",
       "tag @s add fm.chain_burst",
       f"execute as {near(2.5,True)} positioned ~ ~ ~ run {hurt('@s',6,' by @e[tag=fm.chain_burst,distance=..0.01,limit=1]')}",
       "execute as @e[tag=sd.floor_enemy,distance=..2.5] run damage @s 6 minecraft:mob_attack",
       "tag @s remove fm.chain_burst")


def beetle(p):
    for name in ("cooldown_start","skill_cast"):
        p.asset(f"data/manacore/tags/function/event/{name}.json",j({"values":[ROOT+"beetle/cast"]}))
    # Crossbows report a successful paid cast through this path even without
    # a weapon cooldown. The beetle's own cooldown de-duplicates both paths.
    path="fallendream:equipment/staff/apocalypse/spend"
    p.mc(path, f"execute if dimension {DIM} run function {ROOT}beetle/cast",*p.read(path))
    fn(p,"beetle/cast",
       f"execute unless dimension {DIM} run return 0",
       "execute unless score #phase sd.floor matches 2 run return 0",
       f"execute unless entity @s[type=minecraft:player,{ACTIVE}] run return 0",
       f"execute at @s as @e[type=minecraft:silverfish,tag=fm.beetle,tag=!zx.freeze,tag=!zx.stop,distance=..6,{ALIVE}] "
       f"unless score @s fm.cool matches 1.. run function {ROOT}beetle/react")
    fn(p,"beetle/react",
       "scoreboard players set @s fm.cool 120",
       f"execute at @s run playsound minecraft:block.amethyst_block.chime hostile {AUDIENCE} ~ ~ ~ .72 1.55",
       f"execute summon marker run function {ROOT}beetle/mark")
    fn(p,"beetle/mark",
       "tag @s add fm.effect",
       "tag @s add fm.chalk",
       'data merge entity @s {CustomName:{text:"石铃虫"}}',
       "scoreboard players set @s fm.age 0",
       f"function {ROOT}beetle/ring")
    fn(p,"beetle/ring",*ring(1.5,.075,WHITE,18))
    fn(p,"beetle/mark_tick",
       "scoreboard players add @s fm.age 1",
       f"execute if score @s fm.age matches 6 run function {ROOT}beetle/ring",
       f"execute if score @s fm.age matches 12 run function {ROOT}beetle/ring",
       f"execute if score @s fm.age matches 18.. run function {ROOT}beetle/burst")
    fn(p,"beetle/burst",
       f"playsound minecraft:block.calcite.break hostile {AUDIENCE} ~ ~ ~ .90 1.2",
       f"particle {block_dust('calcite')} ~ ~.35 ~ .47 .33 .47 .055 28 normal",
       "tag @s add fm.chalk_burst",
       f"execute as {near(1.5,True)} run {hurt('@s',3,' by @e[tag=fm.chalk_burst,distance=..0.01,limit=1]')}",
       "kill @s")
    fn(p,"beetle/tick",
       "execute if score @s fm.cool matches 1.. run scoreboard players remove @s fm.cool 1",
       "execute if score @s fm.age matches 1.. run scoreboard players remove @s fm.age 1",
       f"execute if entity {near(24)} run function {ROOT}face",
       f"execute if entity {near(24)} unless entity {near(1.17)} at @s run function {ROOT}walk {{pace:.20}}",
       f"execute unless score @s fm.age matches 1.. at @s if entity {near(1.3)} run function {ROOT}beetle/bite")
    fn(p,"beetle/bite",
       "scoreboard players set @s fm.age 24",f"function {N}direct/regular {{reach:1.3}}")


GUARDS=range(1,5)


def anvil(p):
    def mark_slot(slot):
        return f"fm.front.{slot}"

    fn(p,"anvil/reserve",
       *(f"execute unless entity @e[tag=fm.anvil,distance=0..,scores={{{GATE}={slot}}}] run return run "
         f"scoreboard players set @s {GATE} {slot}" for slot in GUARDS))
    path=ROOT+"anvil/init"
    generated=(p.root/p.path(path)).read_text(encoding="utf8").splitlines()
    p.mc(path,*generated,"scoreboard players set @s fm.cool 140",f"function {ROOT}anvil/reserve")
    fn(p,"anvil/tick",
       "execute if score @s fm.cool matches 1.. run scoreboard players remove @s fm.cool 1",
       f"execute if entity @s[tag=fm.anvil_guard] run return run function {ROOT}anvil/guard_tick",
       f"execute if entity @s[tag=fm.anvil_drag] run return run function {ROOT}anvil/drag_tick",
       f"execute unless entity {near(24)} run return run function {ROOT}anvil/pose/carry",
       f"execute unless score @s fm.cool matches 1.. run return run function {ROOT}anvil/begin",
       f"function {ROOT}face",
       f"execute unless entity {near(2.15)} at @s run function {ROOT}walk {{pace:.112}}",
       f"execute at @s run function {ROOT}anvil/pose/carry")
    fn(p,"anvil/begin",
       "scoreboard players set @s fm.cool 140",
       "scoreboard players set @s fm.age 0",
       "tag @s add fm.anvil_guard",
       f"function {ROOT}face",
       *(f'execute if score @s {GATE} matches {slot} run item replace entity @s armor.chest with '
         f'minecraft:paper[minecraft:equippable={{slot:"chest"}},minecraft:enchantments={{"fallenmine_mob:slab_{slot}":1}},minecraft:enchantment_glint_override=false]'
         for slot in GUARDS),
       f"execute at @s run function {ROOT}anvil/present",
       f"playsound minecraft:block.deepslate.place hostile {AUDIENCE} ~ ~ ~ .96 .67")
    fn(p,"anvil/guard_tick",
       "scoreboard players add @s fm.age 1",
       f"execute if score @s fm.age matches 32.. run return run function {ROOT}anvil/sweep",
       f"function {ROOT}anvil/pose/brace",
       f"execute if score @s fm.age matches 8 run function {ROOT}anvil/warn",
       f"execute if score @s fm.age matches 16 run function {ROOT}anvil/warn",
       f"execute if score @s fm.age matches 25 run function {ROOT}anvil/warn")
    fn(p,"anvil/present",
       f"function {ROOT}anvil/pose/brace",f"function {ROOT}anvil/warn")
    fn(p,"anvil/sweep",
       "tag @s remove fm.anvil_guard",
       "item replace entity @s armor.chest with minecraft:air",
       "tag @s add fm.anvil_drag",
       "scoreboard players set @s fm.age 0",
       f"function {ROOT}anvil/pose/drag",
       f"playsound minecraft:entity.player.attack.sweep hostile {AUDIENCE} ~ ~ ~ 1 .53",
       f"function {ROOT}anvil/arc")
    fn(p,"anvil/drag_tick",
       "scoreboard players add @s fm.age 1",
       f"function {ROOT}anvil/pose/drag",
       "execute if score @s fm.age matches 20.. run tag @s remove fm.anvil_drag")
    fn(p,"anvil/hit", hurt("@s",6," by @e[tag=fm.arc_source,distance=..3.5,limit=1]"))
    # Native Protection handles the actual damage, including vanilla melee and
    # scripted hits with an attacker. The four slots keep simultaneous guards
    # independent if future encounter tables field more than one.
    fn(p,"anvil/coverage",
       f"execute rotated ~ 0 positioned ^ ^ ^1 summon marker run tag @s add {FACE}",
       *(f"execute if score @s {GATE} matches {slot} rotated ~ 0 as @a[{ACTIVE},distance=..48] "
         f"facing entity @s feet rotated ~ 0 positioned ^ ^ ^1 "
         f"if entity @e[type=marker,tag={FACE},distance=..1.001] run tag @s add {mark_slot(slot)}"
         for slot in GUARDS),
       f"kill {FACE_MARKER}")
    for slot in GUARDS:
        p.asset(f"data/fallenmine_mob/enchantment/slab_{slot}.json",j({
            "description":{"text":"砧背的石板"},
            "supported_items":["minecraft:paper"],"weight":1,"max_level":1,
            "min_cost":{"base":1,"per_level_above_first":0},"max_cost":{"base":1,"per_level_above_first":0},
            "anvil_cost":0,"slots":["chest"],
            "effects":{"minecraft:damage_protection":[{
                "effect":{"type":"minecraft:add","value":20},
                "requirements":{"condition":"minecraft:damage_source_properties",
                                "predicate":{"source_entity":{"nbt":'{Tags:["'+mark_slot(slot)+'"]}'}}}
            }]}
        }))
    fn(p,"anvil/reset_front",*(f"tag @a[tag={mark_slot(slot)}] remove {mark_slot(slot)}" for slot in GUARDS))
    fn(p,"anvil/front_tick",
       f"function {ROOT}anvil/reset_front",
       f"execute as @e[tag=fm.anvil,tag=fm.anvil_guard,distance=0..,{ALIVE}] at @s run function {ROOT}anvil/coverage")


def runtime(p):
    p.asset("data/minecraft/tags/function/load.json",j({"values":[ROOT+"load"]}))
    fn(p,"load","scoreboard objectives add fm.pose dummy")
    append(p,N+"tick",f"function {ROOT}tick")
    append(p,N+"cleanup",f"function {ROOT}anvil/reset_front")
    fn(p,"tick",
       f"execute as @e[type=marker,tag=fm.chain_death,distance=0..] at @s run function {ROOT}chain/death_tick",
       f"execute as @e[type=marker,tag=fm.bomb_chain,distance=0..] at @s run function {ROOT}chain/pose/bomb",
       f"execute as @e[type=marker,tag=fm.chalk,distance=0..] at @s run function {ROOT}beetle/mark_tick",
       *(f"execute as @e[tag=fm.{kind},tag=!zx.freeze,tag=!zx.stop,distance=0..,{ALIVE}] at @s run function {ROOT}{kind}/tick"
         for kind in NEW),
       f"execute as @e[type=minecraft:block_display,tag={ROCK},distance=0..] run function {ROOT}model/orphan",
       f"execute as @e[type=minecraft:block_display,tag={BOARD},distance=0..] run function {ROOT}model/orphan",
       f"execute as @e[type=minecraft:block_display,tag=fm.beetle_calcite,distance=0..] unless function {ROOT}beetle/host_alive run kill @s",
       f"function {ROOT}anvil/front_tick")
    fn(p,"beetle/host_alive",
       f"execute on vehicle if entity @s[tag=fm.beetle,{ALIVE}] run return 1","return 0")
    path=F+"combat/tick"
    old=p.read(path)
    key=f"run function {F}combat/win"
    p.mc(path,*(r.replace(key,f"unless entity @e[tag=fm.chain_death,distance=0..] "
                           f"unless entity @e[tag=fm.chalk,distance=0..] {key}") if key in r else r for r in old))


def stage(source,output,ordered_packs=None):
    p=MineOverlay(output,source)
    p.packs=[pack for pack in (ordered_packs or p.packs) if pack.name!=PACK]
    p.asset("pack.mcmeta",j({"pack":{"pack_format":71,"description":"坠梦 · 矿洞新增生物"}}))
    spawn(p)
    walking(p)
    chain(p)
    beetle(p)
    anvil(p)
    runtime(p)


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=WORLD/"datapacks")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    stage(args.source,args.output)
