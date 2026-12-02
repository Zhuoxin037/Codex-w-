"""Pandora and Cognition use the normal item serials and room events."""
from dream_items import N, F, j
from dream_talent_revision import ACTIVE

NS = "fallenrev:approved/"
S = "fallenrev:approved"
ITEMS = "fallenitem:items"
ACTORS = f"@a[{ACTIVE},distance=0..]"
MARKS = ("liuhuo", "yehuo", "shixin", "yuanhai", "dream")
BAD = ("slowness", "mining_fatigue", "nausea", "blindness", "hunger", "weakness", "poison", "wither",
       "levitation", "unluck", "darkness", "bad_omen", "wind_charged", "weaving", "oozing", "infested")


def stage(p):
    p.around(F+"combat/begin", F+"combat/arena", f"execute as {ACTORS} run function {NS}pandora/begin",
             f"data modify storage {S} watched set value []")
    p.mc(NS+"load", "scoreboard objectives add frc.age dummy", "scoreboard objectives add frc.env dummy",
         *(f"scoreboard objectives add frc.{mark} dummy" for mark in MARKS))
    path=p.root/"data/minecraft/tags/function/load.json"
    import json
    obj=json.loads(path.read_text(encoding="utf8"))
    obj["values"].append(NS+"load")
    p.asset("data/minecraft/tags/function/load.json",j(obj))
    pandora(p)
    cognition(p)


def pandora(p):
    p.advancement("pandora", "effects_changed", {"player":[{"condition":"minecraft:entity_properties","entity":"this",
                  "predicate":{"nbt":'{Tags:["sd.floor_run"]}'}}]}, "effect/pandora/changed")
    p.item("effect/pandora/changed", "advancement revoke @s only fallenitem:pandora",
           "execute unless score #phase sd.floor matches 2 run return 0",
           f"execute if entity @s[{ACTIVE}] run function {NS}pandora/event")
    p.mc(NS+"pandora/begin", "tag @s remove frc.pandora_used",
         f"function {NS}pandora/snapshot", f"function {NS}pandora/save with storage {S} actor")
    p.mc(NS+"pandora/event", f"function {NS}pandora/snapshot",
         f'execute if entity @s[tag=!frc.pandora_used] if items entity @s hotbar.* minecraft:paper[minecraft:custom_data~{{fi_type:"pandora"}}] if function fallenrev:item/has_pandora run function {NS}pandora/try with storage {S} actor',
         f"function {NS}pandora/save with storage {S} actor")
    p.mc(NS+"pandora/snapshot", f"data modify storage {S} current set value []",
         f"data modify storage {S} current set from entity @s active_effects",
         f"execute store result storage {S} actor.slot int 1 run scoreboard players get @s manacore.slot")
    p.mc(NS+"pandora/save", f'$data modify storage {S} players.p$(slot) set from storage {S} current')
    p.mc(NS+"pandora/try",
         *(f'$execute if data storage {S} current[{{id:"minecraft:{effect}"}}] unless data storage {S} players.p$(slot)[{{id:"minecraft:{effect}"}}] run return run function {NS}pandora/found {{effect:"minecraft:{effect}"}}'
           for effect in BAD))
    p.mc(NS+"pandora/found", "tag @s add frc.pandora_used",
         f'$data modify storage {S} entry set from storage {S} current[{{id:"$(effect)"}}]',
         f"function {NS}pandora/store with storage fallenrev:items matched")
    p.mc(NS+"pandora/store",
         f'$execute unless data storage {ITEMS} i$(id).saved run data modify storage {ITEMS} i$(id).saved set value []',
         f'$data modify storage {S} inbox set from storage {ITEMS} i$(id).saved',
         f"function {NS}pandora/upsert with storage {S} entry",
         f'$data modify storage {ITEMS} i$(id).saved set from storage {S} inbox')
    p.mc(NS+"pandora/upsert",
         f'$execute if data storage {S} inbox[{{id:"$(id)"}}] run return run data modify storage {S} inbox[{{id:"$(id)"}}] set from storage {S} entry',
         f'execute unless data storage {S} inbox[2] run data modify storage {S} inbox append from storage {S} entry')
    p.item("effect/pandora/active",
           "execute unless entity @e[tag=sd.floor_enemy,distance=..5,nbt=!{Health:0.0f}] run return 0",
           f"return run function {NS}pandora/open with storage fallenitem:work work_item")
    p.mc(NS+"pandora/open", f'$execute unless data storage {ITEMS} i$(id).saved[0] run return 0',
         *(f'$execute if data storage {ITEMS} i$(id).saved[{i}] run function {NS}pandora/release with storage {ITEMS} i$(id).saved[{i}]' for i in range(3)),
         f'$data modify storage {ITEMS} i$(id).saved set value []', "return 1")
    p.mc(NS+"pandora/release", f'$data modify storage {S} burst set value {{id:"$(id)",amplifier:$(amplifier),duration:$(duration)}}',
         f'execute as @e[tag=sd.floor_enemy,distance=..5,nbt=!{{Health:0.0f}}] run function {NS}pandora/apply with storage {S} burst')
    p.mc(NS+"pandora/apply",
         '$scoreboard players set #amp frc.env $(amplifier)', '$scoreboard players set #duration frc.env $(duration)',
         '$execute store result score #old_amp frc.env run data get entity @s active_effects[{id:"$(id)"}].amplifier',
         '$execute store result score #old_duration frc.env run data get entity @s active_effects[{id:"$(id)"}].duration',
         f'$execute unless data entity @s active_effects[{{id:"$(id)"}}] run return run data modify entity @s active_effects append from storage {S} burst',
         f'$execute if score #amp frc.env > #old_amp frc.env run return run data modify entity @s active_effects[{{id:"$(id)"}}] set from storage {S} burst',
         'execute unless score #amp frc.env = #old_amp frc.env run return 0',
         f'$execute unless score #old_duration frc.env matches -1 if score #duration frc.env matches -1 run return run data modify entity @s active_effects[{{id:"$(id)"}}].duration set value -1',
         '$execute unless score #old_duration frc.env matches -1 if score #duration frc.env > #old_duration frc.env run data modify entity @s active_effects[{id:"$(id)"}].duration set value $(duration)')


def cognition(p):
    # Remember the player slot for each current application. A negative slot records a propagated copy.
    p.around("fallendream:tag/mark", "sources[-1].u3 int 1", 
             'execute if entity @s[type=minecraft:player,tag=sd.floor_run] store result storage zx:tag sources[-1].slot int 1 run scoreboard players get @s manacore.slot',after=True)
    p.mc("fallendream:tag/mark_one", *p.read("fallendream:tag/mark_one"),
         '$execute if entity @s[tag=sd.floor_enemy] run scoreboard players set @s frc.$(mark) -1',
         f'$execute if entity @s[tag=sd.floor_enemy] if data storage zx:tag sources[-1].slot run function {NS}mind/normal_owner {{mark:"$(mark)"}}')
    p.mc("fallendream:tag/mark_one_owned", *p.read("fallendream:tag/mark_one_owned")[:1],
         f'$execute if entity @s[tag=sd.floor_enemy] run function {NS}mind/explicit_owner {{mark:"$(mark)",u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}}',
         *p.read("fallendream:tag/mark_one_owned")[1:])
    p.mc(NS+"mind/normal_owner", '$execute store result score @s frc.$(mark) run data get storage zx:tag sources[-1].slot', f'function {NS}mind/watch')
    p.mc(NS+"mind/explicit_owner",
         *(f'$scoreboard players set #u{i} frc.env $(u{i})' for i in range(4)),
         f'execute as @a[{ACTIVE}] ' + ' '.join(f'if score @s manacore.u{i} = #u{i} frc.env' for i in range(4)) + ' run scoreboard players operation #owner frc.env = @s manacore.slot',
         'scoreboard players set #seen frc.env 0',
         f'execute as @a[{ACTIVE}] ' + ' '.join(f'if score @s manacore.u{i} = #u{i} frc.env' for i in range(4)) + ' run scoreboard players set #seen frc.env 1',
         '$execute if score #seen frc.env matches 1 run scoreboard players operation @s frc.$(mark) = #owner frc.env',
         f'execute if score #seen frc.env matches 1 run function {NS}mind/watch')
    p.item("effect/cognition/active", "execute unless score #phase sd.floor matches 2 run return 0",
           f"function {N}aim",
           'execute unless entity @e[tag=fi.aim,tag=sd.floor_enemy,tag=!sd.stag.body,tag=!sd.kn.body,tag=!sd.floor_boss,distance=..11,limit=1] run return 0',
           'scoreboard players set @e[tag=fi.aim,tag=sd.floor_enemy,distance=..11,limit=1] frc.age 120',
           'tag @e[tag=fi.aim,tag=sd.floor_enemy,distance=..11,limit=1] add frc.bait',
           f'execute as @e[tag=fi.aim,tag=sd.floor_enemy,distance=..11,limit=1] at @s run function {NS}mind/lure', "return 1")
    p.mc(F+"combat/tick",
         f'execute if data storage {S} watched[0] run function {NS}mind/tick',
         *p.read(F+"combat/tick"))
    p.mc(NS+"mind/lure",f'function {NS}mind/watch',f'function {NS}mind/pull')
    p.mc(NS+"mind/watch", 'execute if entity @s[tag=frc.watched] run return 0',
         'tag @s add frc.watched',
         f'data modify storage {S} old set value {{}}',
         f'data modify storage {S} old.snapshot set from storage zx:work nh_snapshot',
         f'data modify storage {S} old.uuid set from storage zx:work native_uuid',
         'data modify storage zx:work nh_snapshot set value {}',
         'data modify storage zx:work nh_snapshot.UUID set from entity @s UUID',
         'function fallendream:lib/entity_uuid/build',
         f'execute unless data storage {S} watched run data modify storage {S} watched set value []',
         f'data modify storage {S} watched append from storage zx:work native_uuid',
         'data remove storage zx:work nh_snapshot', 'data remove storage zx:work native_uuid',
         f'data modify storage zx:work nh_snapshot set from storage {S} old.snapshot',
         f'data modify storage zx:work native_uuid set from storage {S} old.uuid')
    p.mc(NS+"mind/tick",f'data modify storage {S} scan set from storage {S} watched',f'function {NS}mind/loop')
    p.mc(NS+"mind/loop", f'function {NS}mind/one with storage {S} scan[0]',
         f'data remove storage {S} scan[0]', f'execute if data storage {S} scan[0] run function {NS}mind/loop')
    p.mc(NS+"mind/one",f'$execute unless entity $(uuid) run return run data remove storage {S} watched[{{uuid:"$(uuid)"}}]',
         f'$execute as $(uuid) at @s if data entity @s {{Health:0.0f}} unless entity @s[tag=frc.dead] run function {NS}mind/dead',
         f'$execute as $(uuid) if entity @s[tag=frc.dead] run return run data remove storage {S} watched[{{uuid:"$(uuid)"}}]',
         f'$execute as $(uuid) at @s if entity @s[tag=frc.bait] run function {NS}mind/bait')
    p.mc(NS+"mind/bait",
         f'execute if data entity @s {{Health:0.0f}} run return run function {NS}mind/dead',
         'scoreboard players remove @s frc.age 1',
         f'execute if score @s frc.age matches ..0 run return run function {NS}mind/release',
         'scoreboard players set #period frc.env 20', 'scoreboard players operation #pulse frc.env = @s frc.age',
         'scoreboard players operation #pulse frc.env %= #period frc.env',
         f'execute if score #pulse frc.env matches 0 run function {NS}mind/pull')
    p.mc(NS+"mind/pull", 'tag @s add frc.bait_now',
         f'execute as @e[tag=sd.floor_enemy,tag=!frc.bait,tag=!sd.stag.body,tag=!sd.kn.body,tag=!sd.floor_boss,distance=..8,nbt=!{{Health:0.0f}}] at @s run function {NS}mind/draw',
         'tag @s remove frc.bait_now')
    p.mc(NS+"mind/draw", 'damage @s 0 fallendream:parallel_skill by @e[tag=frc.bait_now,limit=1,distance=..8]', 'tag @s add frc.diverted')
    p.mc(NS+"mind/release", 'tag @s remove frc.bait',
         'execute as @e[tag=sd.floor_enemy,tag=frc.diverted,distance=..20,nbt=!{Health:0.0f}] at @s unless entity @e[tag=frc.bait,distance=..8] if entity @p[tag=sd.floor_run,distance=..40] run damage @s 0 fallendream:parallel_skill by @p[tag=sd.floor_run,distance=..40]',
         'tag @e[tag=sd.floor_enemy,tag=frc.diverted,distance=..20] remove frc.diverted')
    p.mc(NS+"mind/dead", 'tag @s add frc.dead',
         *(f'execute if entity @s[tag=zx.status.{mark}] if score @s zx.tt.{mark} matches 1.. run function {NS}mind/spread_{mark}' for mark in MARKS),
         f'execute if entity @s[tag=frc.bait] run function {NS}mind/release')
    for mark in MARKS:
        p.mc(NS+f"mind/spread_{mark}", f'scoreboard players operation #ttl frc.env = @s zx.tt.{mark}',
             f'execute if entity @s[tag=frc.bait] as @e[tag=sd.floor_enemy,distance=..6,nbt=!{{Health:0.0f}}] at @s run function {NS}mind/copy_{mark}',
             'execute if entity @s[tag=frc.bait] run return 1',
             f'execute unless score @s frc.{mark} matches 0.. run return 0',
             f'scoreboard players operation #owner frc.env = @s frc.{mark}',
             f'execute as {ACTORS} if score @s manacore.slot = #owner frc.env if items entity @s hotbar.* minecraft:paper[minecraft:custom_data~{{fi_type:"cognition"}}] if function fallenrev:item/has_cognition as @e[tag=sd.floor_enemy,distance=..4,nbt=!{{Health:0.0f}},limit=1,sort=nearest] at @s run function {NS}mind/copy_{mark}')
        prepare=[f'execute if entity @s[tag=zx.status.{mark}] if score @s zx.tt.{mark} >= #ttl frc.env run return 0']
        prepare.extend(f'scoreboard players operation #{other} frc.env = @s zx.tt.{other}' for other in MARKS if other!=mark)
        prepare.append(f'execute unless entity @s[tag=zx.status.{mark}] run function fallendream:tag/mark_one {{mark:"{mark}"}}')
        prepare.extend(f'execute if entity @s[tag=zx.status.{other}] run scoreboard players operation @s zx.tt.{other} = #{other} frc.env' for other in MARKS if other!=mark)
        p.mc(NS+f"mind/copy_{mark}", *prepare, f'scoreboard players operation @s zx.tt.{mark} = #ttl frc.env',
             f'scoreboard players set @s frc.{mark} -1', 'particle minecraft:sculk_soul ~ ~0.7 ~ .18 .2 .18 .02 3 normal')
