"""Item effects tied to room starts, monster targeting and player stats."""
from dream_items import ACTIVE, M, N, PARTY

ENEMY = "tag=sd.floor_enemy,type=!#fallendream:no_damage"


def stage_more(p, action, second, stat, damage):
    action("bone_growth",
           "scoreboard players operation @s fi.bone_until = #now manacore.meta",
           "scoreboard players add @s fi.bone_until 600",
           f"function {N}gear/stats")
    second("bone_growth")
    p.item("baseline", "execute if score @s fi.atk_base matches 0.. run return 0",
           *stat("base_attack"),
           f"execute store result score @s fi.atk_base run data get storage manacore:out r.value 100")

    action("spender",
           "execute unless score @s fi.spender_on matches 1 run return 0",
           "execute unless score #lumen sd.floor matches 3.. run return 0",
           "scoreboard players remove #lumen sd.floor 3",
           "scoreboard players operation @s fi.spender_dmg = #lumen sd.floor")
    second("spender")
    p.item("effect/spender/enter",
           "execute unless score #lumen sd.floor matches 2.. run return 0",
           "scoreboard players remove #lumen sd.floor 2",
           "scoreboard players set @s fi.spender_on 1",
           "scoreboard players set @s fi.spender_until 0")
    p.item("effect/spender/hit",
           "execute if score @s fi.spender_until > #now manacore.meta run return 0",
           "scoreboard players operation @s fi.spender_until = #now manacore.meta",
           "scoreboard players add @s fi.spender_until 60",
           "tag @s add fi.coin_owner",
           '$execute at $(target) run particle minecraft:item{item:{id:"minecraft:gold_nugget"}} ~ ~1 ~ 0.18 0.16 0.18 0.08 4 normal',
           '$execute as $(target) at @s facing entity @a[tag=fi.coin_owner,limit=1,distance=..12] feet rotated ~ 0 positioned ^ ^ ^-1 if block ~ ~ ~ air if block ~ ~1 ~ air run tp @s ~ ~ ~',
           "tag @s remove fi.coin_owner",
           f'$execute if score @s fi.spender_dmg matches 1.. run function {N}effect/spender/damage {{target:"$(target)"}}')
    p.item("effect/spender/damage", *stat("base_attack"),
           f"execute store result score #coin_dmg {M} run data get storage manacore:out r.value 100",
           f"scoreboard players operation #coin_dmg {M} *= @s fi.spender_dmg",
           '$data modify storage zx:in arg set value {target:"$(target)",damage:0.0,type:"fallendream:skill",uncapped:1b}',
           f"execute store result storage zx:in arg.damage double 0.01 run scoreboard players get #coin_dmg {M}",
           "tag @s add fi.extra", "function fallendream:api/damage", "tag @s remove fi.extra")

    action("abyss", f"execute unless entity @e[{ENEMY},distance=0..] run return 0",
           "scoreboard players add @s fi.locusts 0",
           "scoreboard players operation @s fi.locusts += #charge fi.math")
    second("abyss")
    p.item("effect/abyss/send",
           "scoreboard players remove @s fi.locusts 1",
           f"execute unless entity @e[{ENEMY},distance=0..] run return 0",
           f"scoreboard players set #highest {M} -1",
           "tag @e[tag=fi.locust_target,distance=0..] remove fi.locust_target",
           f"execute as @e[{ENEMY},distance=0..] run function {N}effect/abyss/compare",
           *stat("base_attack"),
           'data modify storage zx:in arg set value {target:"@e[tag=fi.locust_target,distance=0..,limit=1]",damage:0.0,type:"fallendream:skill",uncapped:1b}',
           f"execute store result score #locust {M} run data get storage manacore:out r.value 200",
           f"execute store result storage zx:in arg.damage double 0.01 run scoreboard players get #locust {M}",
           "execute at @e[tag=fi.locust_target,distance=0..,limit=1] run particle minecraft:crit ~ ~0.75 ~ .35 .3 .35 .2 6 normal",
           "function fallendream:api/damage", "tag @e[tag=fi.locust_target,distance=0..] remove fi.locust_target")
    p.item("effect/abyss/compare",
           f"execute store result score #mob_hp {M} run data get entity @s Health 1000",
           f"execute if score #mob_hp {M} <= #highest {M} run return 0",
           f"scoreboard players operation #highest {M} = #mob_hp {M}",
           "tag @e[tag=fi.locust_target,distance=0..] remove fi.locust_target",
           "tag @s add fi.locust_target")

    action("cat", "execute unless score #phase sd.floor matches 2 run return 0",
           f"function {N}effect/cat/ensure",
           "scoreboard players set @s fi.cat_hold 5",
           f"function {N}effect/cat/pulse")
    second("cat", f"execute if score #phase sd.floor matches 2 run function {N}effect/cat/second")
    p.item("effect/cat/id",
           "scoreboard players add #cat_id fi.math 1",
           "scoreboard players operation @s fi.cat_id = #cat_id fi.math")
    p.item("effect/cat/ensure",
           f"execute unless score @s fi.cat_id matches 1.. run function {N}effect/cat/id",
           "scoreboard players operation #cat_owner fi.math = @s fi.cat_id",
           "tag @e[tag=fi.my_cat,distance=0..] remove fi.my_cat",
           "execute as @e[type=minecraft:cat,tag=fi.cat,distance=0..] if score @s fi.cat_id = #cat_owner fi.math run tag @s add fi.my_cat",
           f"execute unless entity @e[tag=fi.my_cat,distance=0..] positioned ~0.8 ~ ~0.4 summon minecraft:cat run function {N}effect/cat/bind")
    p.item("effect/cat/bind",
           'data merge entity @s {NoAI:1b,Invulnerable:1b,PersistenceRequired:1b,Silent:1b}',
           "tag @s add fi.cat", "tag @s add fi.my_cat", "tag @s add sd.mob.prop",
           "scoreboard players operation @s fi.cat_id = #cat_owner fi.math")
    p.item("effect/cat/second",
           f"function {N}effect/cat/ensure",
           f"execute if score @s fi.cat_hold matches 1.. run return run function {N}effect/cat/hold",
           "execute unless entity @e[tag=fi.my_cat,distance=..2] positioned ~0.8 ~ ~0.4 run teleport @e[tag=fi.my_cat,distance=0..,limit=1] ~ ~ ~",
           "scoreboard players add @s fi.cat_wait 1",
           f"execute if score @s fi.cat_wait matches 6.. run function {N}effect/cat/pulse")
    p.item("effect/cat/hold",
           "scoreboard players remove @s fi.cat_hold 1",
           f"function {N}effect/cat/pulse")
    p.item("effect/cat/pulse",
           "scoreboard players set @s fi.cat_wait 0",
           f"scoreboard players operation #cat_hold {M} = @s fi.cat_hold",
           "tag @s add fi.cat_actor",
           f"execute as @e[{ENEMY},distance=..16] at @s run function {N}effect/cat/check",
           "tag @s remove fi.cat_actor")
    p.item("effect/cat/check",
           f"scoreboard players set #taunt {M} 0",
           f"execute on target if entity @s[tag=fi.cat_actor] run scoreboard players set #taunt {M} 1",
           f"execute if score #cat_hold {M} matches 1.. on target if entity @s[tag=fi.my_cat] run scoreboard players set #taunt {M} 1",
           f"execute if score #taunt {M} matches 1 run function {N}effect/cat/distract")
    p.item("effect/cat/distract",
           "scoreboard players operation @s fi.cat_id = #cat_owner fi.math",
           "scoreboard players set @s fi.taunt_time 21",
           "function fallenitem:effect/cat/nudge",
           "damage @s 0 fallendream:sleep_provocation by @e[type=minecraft:cat,tag=fi.my_cat,distance=..24,limit=1]")
    p.item("effect/cat/nudge",
           "attribute @s minecraft:follow_range modifier remove fallenitem:cat_target",
           "attribute @s minecraft:follow_range modifier add fallenitem:cat_target -1 add_multiplied_total",
           "scoreboard players set @s fi.taunt_reset 2")
    p.item("effect/cat/enemy_tick",
           "execute if score @s fi.taunt_reset matches 1.. run scoreboard players remove @s fi.taunt_reset 1",
           "execute if score @s fi.taunt_reset matches 0 run attribute @s minecraft:follow_range modifier remove fallenitem:cat_target",
           "execute if score @s fi.taunt_reset matches 0 run scoreboard players reset @s fi.taunt_reset",
           "execute if score @s fi.taunt_time matches 1.. run scoreboard players remove @s fi.taunt_time 1",
           "execute if score @s fi.taunt_time matches 0 run function fallenitem:effect/cat/release")
    p.item("effect/cat/release",
           "scoreboard players reset @s fi.taunt_time",
           f"scoreboard players operation #released {M} = @s fi.cat_id",
           "tag @s add fi.cat_victim",
           f"execute as @a[{ACTIVE},distance=..24] if score @s fi.cat_id = #released {M} run tag @s add fi.cat_return",
           "execute if entity @a[tag=fi.cat_return,distance=..24] run function fallenitem:effect/cat/nudge",
           "execute if entity @a[tag=fi.cat_return,distance=..24] run damage @s 0 fallendream:sleep_provocation by @p[tag=fi.cat_return,distance=..24]",
           "tag @a[tag=fi.cat_return,distance=..24] remove fi.cat_return",
           "tag @s remove fi.cat_victim")

    p.item("combat/start_player",
           f"function {N}room/reset",
           "scoreboard players set @s fi.locusts 0",
           "scoreboard players set @s fi.cat_hold 0",
           f'execute if items entity @s hotbar.* minecraft:paper[minecraft:custom_data~{{fi_type:"abyss"}}] run scoreboard players set @s fi.locusts 1',
           f'execute if items entity @s hotbar.* minecraft:paper[minecraft:custom_data~{{fi_type:"spender"}}] run function {N}effect/spender/enter')
    p.item("owed",
           f"execute if score @s fi.locusts matches 1.. run function {N}effect/abyss/send")
