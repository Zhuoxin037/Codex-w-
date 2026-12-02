"""Room effects for the hotbar item pack."""
from dream_items import ACTIVE, F, KEY, M, N, PARTY, RUN, j

ENEMY = "tag=sd.floor_enemy,type=!#fallendream:no_damage"
FIGHT = "if score #phase sd.floor matches 2"


def stage(p):
    active = set()
    passive = set()

    def action(key, *commands):
        active.add(key)
        p.item(f"effect/{key}/active", *commands, "return 1")

    def second(key, *commands):
        passive.add(key)
        p.item(f"effect/{key}/second", f"tag @s add fi.carry.{key}", *commands)

    def damage(selector, value, damage_type="fallendream:skill"):
        return (
            f'data modify storage zx:in arg set value {{target:"{selector}",damage:{value},type:"{damage_type}",uncapped:1b}}',
            "function fallendream:api/damage",
        )

    def heal(points):
        return (f"scoreboard players set #heal_pt zx.meta {points}", "function fallendream:lib/heal")

    def mana(amount):
        return (
            "function fallendream:lib/uuid",
            'data modify storage manacore:in arg set value {uuid:"",value:0.0}',
            "data modify storage manacore:in arg.uuid set from storage zx:data self.uuid",
            f"execute store result storage manacore:in arg.value double 0.01 run scoreboard players get {amount} {M}",
            "function manacore:api/mana/add",
        )

    def stat(key):
        return ("function fallendream:lib/uuid",
                f'data modify storage manacore:in arg set value {{uuid:"",key:"{key}"}}',
                "data modify storage manacore:in arg.uuid set from storage zx:data self.uuid",
                "function manacore:api/stats/get")

    def timed(target, effect, ticks):
        return f'function fallendream:lib/{effect} {{target:"{target}",ticks:{ticks}}}'

    range4 = f"@e[{ENEMY},distance=..4]"
    range3 = f"@e[{ENEMY},distance=..3]"
    action("mire", f"effect give {range3} minecraft:slowness 8 1 true")
    action("chime", "scoreboard players set @s fi.haste 1", "effect give @s minecraft:speed 2 2 true")
    second("chime", "execute if score @s fi.haste matches 1 run effect give @s minecraft:speed 2 2 true")
    action("plated", "scoreboard players set @s fi.armor 1", f"function {N}gear/refresh")
    second("plated")
    negatives = ("slowness", "mining_fatigue", "instant_damage", "nausea", "blindness", "hunger",
                 "weakness", "poison", "wither", "levitation", "unluck", "bad_omen", "darkness",
                 "wind_charged", "weaving", "oozing", "infested", "raid_omen", "trial_omen")
    action("shield", *(f"effect clear @s minecraft:{key}" for key in negatives),
           "function fallendream:lib/max_health_score",
           "scoreboard players operation #heal_pt zx.meta = #max_hp zx.meta",
           f"scoreboard players operation #heal_pt zx.meta /= #five_milli {M}", "function fallendream:lib/heal")
    second("shield")
    action("bread", f"execute unless {FIGHT[3:]} run return 0", "scoreboard players set @s fi.bread 3",
           "scoreboard players set @s fi.wait 0")
    second("bread", f"execute {FIGHT} run function {N}effect/bread/pulse")
    p.item("effect/bread/pulse",
           "scoreboard players add @s fi.wait 1",
           "execute if score @s fi.bread matches 1.. if score @s fi.wait matches 10.. run return run function fallenitem:effect/bread/fast",
           "execute if score @s fi.wait matches 20.. run function fallenitem:effect/bread/heal")
    p.item("effect/bread/fast", "scoreboard players remove @s fi.bread 1", f"function {N}effect/bread/heal")
    p.item("effect/bread/heal", *heal(2), "scoreboard players set @s fi.wait 0")
    action("piggy_bank", "scoreboard players add #lumen sd.floor 1")
    second("piggy_bank")

    controlled = ("tag=zx.freeze", "tag=zx.stop", 'nbt={active_effects:[{id:"minecraft:levitation"}]}',
                  'nbt={active_effects:[{id:"minecraft:slowness",amplifier:4b}]}')
    clear = "tag @e[tag=fi.controlled,distance=0..] remove fi.controlled"
    p.item("control/near",
           clear, *(f"tag @e[{ENEMY},distance=..4,{case}] add fi.controlled" for case in controlled))
    second("free_heart",
           f"execute {FIGHT} run function {N}effect/free_heart/pulse")
    p.item("effect/free_heart/pulse", f"function {N}control/near",
           *damage(f"@e[{ENEMY},distance=..4,tag=fi.controlled]", 5.0, "fallendream:true_damage"), clear)
    action("free_heart", f"execute unless entity {range4} run return 0",
           f"execute store result score #control {M} run random value 1..4 fallenitem:control",
           f"execute if score #control {M} matches 1 run {timed(range4, 'freeze', 40)}",
           f"execute if score #control {M} matches 2 run {timed(range4, 'timestop', 40)}",
           f"execute if score #control {M} matches 3 run effect give {range4} minecraft:levitation 2 0 true",
           f"execute if score #control {M} matches 4 run effect give {range4} minecraft:slowness 2 4 true")
    p.item("aim",
           "tag @e[tag=fi.aim,distance=0..] remove fi.aim",
           "scoreboard players set #range fi.math 0",
           f"execute anchored eyes positioned ^ ^ ^0.4 anchored feet run function {N}aim/step")
    p.item("aim/step",
           f"execute unless block ~ ~ ~ air unless block ~ ~ ~ cave_air unless block ~ ~ ~ void_air run return 0",
           f"execute if entity @e[{ENEMY},distance=..1.1] run return run tag @e[{ENEMY},distance=..1.1,sort=nearest,limit=1] add fi.aim",
           "scoreboard players add #range fi.math 1",
           f"execute if score #range {M} matches ..24 positioned ^ ^ ^0.4 run function {N}aim/step")
    aimed = "@e[tag=fi.aim,distance=..11,limit=1]"
    action("binding_doll", f"function {N}aim", f"execute unless entity {aimed} run return 0",
           f"effect give {aimed} minecraft:levitation 1 0 true")
    second("binding_doll")
    p.item("control/tick",
           clear, *(f"tag @e[{ENEMY},distance=0..,{case}] add fi.controlled" for case in controlled),
           "tag @e[tag=fi.control_seen,tag=!fi.controlled,distance=0..] remove fi.control_seen",
           f"execute as @e[{ENEMY},tag=fi.controlled,tag=!fi.control_seen,distance=0..] at @s run function {N}control/first",
           clear)
    p.item("control/first",
           "tag @s add fi.control_seen", "tag @s add fi.doll_target",
           f"execute as @a[{ACTIVE},tag=fi.carry.binding_doll,distance=..28] at @s run function {N}control/doll_hit",
           "tag @s remove fi.doll_target")
    p.item("control/doll_hit", *stat("base_attack"),
           'data modify storage zx:in arg set value {target:"@e[tag=fi.doll_target,distance=..28,limit=1]",type:"fallendream:skill",damage:0.0,uncapped:1b}',
           "data modify storage zx:in arg.damage set from storage manacore:out r.value",
           "function fallendream:api/damage")
    action("paper_man", "scoreboard players set @s fi.paper 1")
    second("paper_man")
    action("leech_blood", f"execute unless entity {range4} run return 0",
           f"tag @s add fi.blood_cast", *stat("base_attack"),
           f'data modify storage zx:in arg set value {{target:"{range4}",type:"fallendream:skill",damage:0.0,uncapped:1b}}',
           "data modify storage zx:in arg.damage set from storage manacore:out r.value",
           "function fallendream:api/damage", "tag @s remove fi.blood_cast")
    second("leech_blood")
    action("amber_tear", "scoreboard players set @s fi.wall 1", "scoreboard players set @s fi.wall_tick 0")
    second("amber_tear",
           "execute unless score @s fi.wall matches 1 run scoreboard players add @s fi.wall_tick 1",
           "execute if score @s fi.wall_tick matches 5.. run scoreboard players set @s fi.wall 1",
           "execute if score @s fi.wall matches 1 run scoreboard players set @s fi.wall_tick 0")
    p.item("effect/amber_tear/hurt",
           "scoreboard players set @s fi.wall 0",
           "scoreboard players set @s fi.wall_tick 0", timed(range3, "freeze", 40),
           *stat("max_mana"),
           f"execute store result score #restore {M} run data get storage manacore:out r.value 2",
           *mana("#restore"))
    action("mana_case", f"return run function {N}mana_case/use with storage fallenitem:work work_item")
    p.item("mana_case/use",
           "$scoreboard players operation @s fi.mana = #i$(id) fi.mana",
           "execute unless score @s fi.mana matches 1.. run return 0",
           f"scoreboard players operation #restore {M} = @s fi.mana",
           f"scoreboard players operation #restore {M} *= #hundred {M}",
           "$scoreboard players set #i$(id) fi.mana 0", *mana("#restore"), "return 1")
    second("mana_case", "$scoreboard players set @s fi.mana_serial $(id)")
    action("roller", "execute if score @s fi.roll matches 1.. run return 0",
           "scoreboard players set @s fi.roll 5", "scoreboard players set @s fi.roll_gap 0")
    second("roller")
    p.item("effect/roller/tick",
           "execute if score @s fi.roll_gap matches 1.. run scoreboard players remove @s fi.roll_gap 1",
           "execute if score @s fi.roll_gap matches 1.. run return 0",
           "scoreboard players remove @s fi.roll 1", "scoreboard players set @s fi.roll_gap 10",
           "damage @s 1 fallendream:parallel_true_damage")
    p.item("effect/roller/hurt", *stat("max_mana"),
           f"execute store result score #restore {M} run data get storage manacore:out r.value 0.5",
           *mana("#restore"))
    action("royal_assets", f"execute unless {FIGHT[3:]} run return 0",
           "execute unless score @s fi.kills matches 5 run return 0", "tag @s add fi.royal_reward")
    p.advancement("kill", "player_killed_entity", {"entity": {"nbt": '{Tags:["sd.floor_enemy"]}'}}, "kill")
    p.item("kill", "advancement revoke @s only fallenitem:kill",
           f"execute if entity @s[{ACTIVE}] {FIGHT} run scoreboard players add @s fi.kills 1")
    action("assassinate", f"function {N}aim", f"execute unless entity {aimed} run return 0",
           f"execute at {aimed} rotated as {aimed} rotated ~ 0 positioned ^ ^ ^-1.1 if block ~ ~ ~ air if block ~ ~1 ~ air run return run tp @s ~ ~ ~",
           "return 0")
    second("assassinate")
    second("pure")
    action("pure", f"execute unless {FIGHT[3:]} run return 0",
           *stat("max_mana"),
           f"execute store result score #pure {M} run data get storage manacore:out r.value 200",
           *stat("base_attack"),
           f"execute store result score #attack {M} run data get storage manacore:out r.value 10000",
           "function fallendream:lib/max_health_score",
           f"scoreboard players operation #pure {M} += #attack {M}",
           f"scoreboard players operation #pure {M} += #max_hp zx.meta",
           f'data modify storage zx:in arg set value {{target:"@e[{ENEMY},distance=0..]",type:"fallendream:skill",damage:0.0,uncapped:1b}}',
           f"execute store result storage zx:in arg.damage double 0.001 run scoreboard players get #pure {M}",
           "function fallendream:api/damage")

    gear(p, stat)
    damage_hooks(p)
    tarot(p, action, second)
    field_items(p, action, second, stat)
    from dream_item_more import stage_more
    from dream_item_skills import stage_skills
    from dream_item_void import stage_void
    from dream_item_rewards import stage_rewards
    stage_more(p, action, second, stat, damage)
    stage_skills(p, action, second)
    stage_void(p, action, second)
    stage_rewards(p, action, second)
    from dream_item_reroll import stage_d4
    from dream_item_shovel import stage_shovel
    from dream_item_moon import stage_moon
    stage_d4(p, action)
    stage_shovel(p, action, second)
    stage_moon(p, action, second)
    room(p, passive)
    return {"active": active, "passive": passive}


def gear(p, stat):
    mods = [
        ("chime", "chime", "movement_speed", .05, "add_multiplied_total"),
        ("shield", "shield", "knockback_resistance", 99, "add_value"),
        ("pure", "pure", "movement_speed", .30, "add_multiplied_total"),
        ("pure", "pure", "attack_speed", .30, "add_multiplied_total"),
        ("broom", "broom", "movement_speed", .12, "add_multiplied_total"),
        ("plated", "plated", "armor", 1, "add_value"),
        ("plated", "plated", "armor_toughness", 1, "add_value"),
    ]
    items = tuple(dict.fromkeys(k for k, *_ in mods))
    p.item("gear/refresh",
           *(line for key in items for line in (
               f"execute if entity @s[tag=fi.carry.{key},tag=!fi.applied.{key}] run function {N}gear/add_{key}",
               f"execute if entity @s[tag=fi.applied.{key},tag=!fi.carry.{key}] run function {N}gear/remove_{key}")),
           "execute if entity @s[tag=fi.carry.plated] if score @s fi.armor matches 1 unless entity @s[tag=fi.plated_boost] run function fallenitem:gear/plated_boost",
           "execute if entity @s[tag=fi.plated_boost] unless score @s fi.armor matches 1 run function fallenitem:gear/plated_clear",
           "execute if entity @s[tag=fi.plated_boost,tag=!fi.carry.plated] run function fallenitem:gear/plated_clear",
           f"function {N}gear/stats")
    for key in items:
        changes = [(label, attr, value, op) for kind, label, attr, value, op in mods if kind == key]
        p.item(f"gear/add_{key}", f"tag @s add fi.applied.{key}",
               *(f"attribute @s minecraft:{attr} modifier add fallenitem:{label} {value} {op}"
                 for label, attr, value, op in changes))
        p.item(f"gear/remove_{key}", f"tag @s remove fi.applied.{key}",
               *(f"attribute @s minecraft:{attr} modifier remove fallenitem:{label}" for label, attr, *_ in changes))
    p.item("gear/plated_boost", "tag @s add fi.plated_boost",
           *(f"attribute @s minecraft:{attr} modifier add fallenitem:plated_boost 1 add_value"
             for attr in ("armor", "armor_toughness")))
    p.item("gear/plated_clear", "tag @s remove fi.plated_boost",
           *(f"attribute @s minecraft:{attr} modifier remove fallenitem:plated_boost" for attr in ("armor", "armor_toughness")))
    p.item("gear/stats",
           "scoreboard players set #pig fi.math 0",
           "execute if entity @s[tag=fi.carry.piggy_bank] run scoreboard players operation #pig fi.math = #lumen sd.floor",
           "scoreboard players operation #pig fi.math /= #three fi.math",
           "scoreboard players operation #mp fi.math = #pig fi.math",
           "execute if entity @s[tag=fi.carry.pure] run scoreboard players add #mp fi.math 30",
           "execute if entity @s[tag=fi.carry.broom] run scoreboard players add #mp fi.math 8",
           "scoreboard players operation #atk fi.math = #pig fi.math",
           "execute if entity @s[tag=fi.carry.pure] run scoreboard players add #atk fi.math 30",
           "execute if entity @s[tag=fi.carry.shovel] run scoreboard players add #atk fi.math 5",
           "scoreboard players operation #hp fi.math = #pig fi.math",
           "execute if entity @s[tag=fi.carry.pure] run scoreboard players add #hp fi.math 30",
           f"execute if score #atk {M} matches 1.. run function {N}gear/stat_base_attack",
           f"execute if score #hp {M} matches 1.. run function {N}gear/stat_max_health",
           *(f"execute if score @s {obj} matches 1.. unless score #{pct} {M} matches 1.. run function {N}gear/stat_{name}"
             for name, pct, obj in (("base_attack", "atk", "fi.atk_bonus"), ("max_health", "hp", "fi.hp_bonus"))),
           f"scoreboard players set #bone {M} 0",
           f"execute if entity @s[tag=fi.carry.bone_growth] run function {N}gear/bone",
           f"execute if score #mp {M} matches 1.. run return run function {N}gear/stat_max_mana",
           f"execute if score #bone {M} matches 1.. run return run function {N}gear/stat_max_mana",
           f"execute if score @s fi.mp_bonus matches 1.. run function {N}gear/stat_max_mana")
    p.item("gear/bone", *stat("base_attack"),
           f"execute store result score #bone {M} run data get storage manacore:out r.value 100",
           f"scoreboard players operation #bone {M} -= @s fi.atk_base",
           f"execute if score #bone {M} matches ..0 run return run scoreboard players set #bone {M} 0",
           f"execute if score @s fi.bone_until > #now manacore.meta run scoreboard players operation #bone {M} *= #five {M}")
    for name, pct, obj in (("max_mana", "mp", "fi.mp_bonus"), ("base_attack", "atk", "fi.atk_bonus"),
                           ("max_health", "hp", "fi.hp_bonus")):
        p.item(f"gear/stat_{name}",
               *(("function fallendream:lib/uuid", f"execute store result score #value {M} run attribute @s minecraft:max_health get 100",)
                 if name == "max_health" else (*stat(name), f"execute store result score #value {M} run data get storage manacore:out r.value 100")),
               f"scoreboard players add @s {obj} 0",
               f"scoreboard players operation #value {M} -= @s {obj}",
               f"scoreboard players operation #value {M} *= #{pct} {M}",
               f"scoreboard players operation #value {M} /= #hundred {M}",
               *((f"scoreboard players operation #value {M} += #bone {M}",) if name == "max_mana" else ()),
               f"execute if score #value {M} = @s {obj} run return 0",
               f"scoreboard players operation #delta {M} = #value {M}",
               f"scoreboard players operation #delta {M} -= @s {obj}",
               f"scoreboard players operation @s {obj} = #value {M}",
               f'data modify storage manacore:in arg set value {{uuid:"",key:"{name}",value:0.0}}',
               "data modify storage manacore:in arg.uuid set from storage zx:data self.uuid",
               f"execute store result storage manacore:in arg.value double 0.01 run scoreboard players get #delta {M}",
               f"function manacore:api/{'mana/max/add' if name == 'max_mana' else 'stats/add'}",
               *((f"execute store result storage fallenitem:work attr.hp double 0.01 run scoreboard players get @s {obj}",
                  "attribute @s minecraft:max_health modifier remove fallenitem:health",
                  f"execute if score @s {obj} matches 1.. run function {N}gear/health with storage fallenitem:work attr",)
                 if name == "max_health" else ()))
    p.item("gear/health", "$attribute @s minecraft:max_health modifier add fallenitem:health $(hp) add_value")


def room(p, passive):
    p.item("room/second",
           "execute unless score @s fi.room = @s zx.rg_room run function fallenitem:room/reset",
           *(f"tag @s remove fi.carry.{key}" for key in sorted(passive)),
           f"function {N}dispatch/second", f"function {N}gear/refresh",
           "execute unless entity @s[tag=fi.carry.battery] run scoreboard players reset @s fi.battery_equip",
           f"function {N}room/visit",
           "tag @s add fi.passive")
    p.item("room/reset",
           "scoreboard players operation @s fi.room = @s zx.rg_room",
           *(f"scoreboard players set @s {o} 0" for o in
             ("fi.bread", "fi.wait", "fi.haste", "fi.armor", "fi.paper", "fi.kills",
              "fi.spender_dmg", "fi.spender_on", "fi.golem_drain", "fi.coin_battle", "fi.coin_ast")),
           "tag @s remove fi.royal_reward")
    p.item("room/visit",
           "execute unless data storage fallentarot:floor card.key run return 0",
           "execute unless score @s zx.rg_room matches 0..24 run return 0",
           "execute store result storage fallenitem:work visit.id int 1 run scoreboard players get @s zx.rg_room",
           f"function {N}room/visit_cell with storage fallenitem:work visit")
    p.item("room/visit_cell",
           '$execute if data storage fallenitem:rooms c$(id) run return 0',
           '$data modify storage fallenitem:rooms c$(id) set value 1b',
           f"execute if entity {PARTY[:-1]},tag=fi.carry.tarot_box] run function {N}tarot/change")
    p.item("room/win",
           "execute if entity @s[tag=fi.royal_reward] run scoreboard players add #lumen sd.floor 3",
           f'execute if entity @s[tag=fi.carry.bent_coin] unless data storage {RUN} current{{kind:"boss"}} run function {N}coin/shards',
           "tag @s remove fi.royal_reward",
           *(f"scoreboard players set @s {o} 0" for o in ("fi.bread", "fi.wait")),
           f"function {N}win")


def damage_hooks(p):
    p.around("fallendream:internal/hurt/event",
             "scoreboard players operation @s zx.hurt_evt *= #100",
             f"execute if entity @s[{ACTIVE},tag=fi.carry.roller] if score @s zx.hurt_evt matches 1.. at @s run function {N}effect/roller/hurt",
             f"execute if entity @s[{ACTIVE},tag=fi.carry.amber_tear] if score @s fi.wall matches 1 if score @s zx.hurt_evt matches 3000.. at @s run function {N}effect/amber_tear/hurt",
             after=True)
    p.mc("fallendream:internal/attack/dispatch", *p.read("fallendream:internal/attack/dispatch"),
         f"execute if entity @s[{ACTIVE},tag=!fi.extra] if data storage zx:combat events[-1].event.vx_uuid run function {N}damage/event")
    attack_passives(p)


def attack_passives(p):
    melee = 'if data storage zx:combat events[-1].event{kind:"melee"}'
    p.item("damage/event",
           f"execute unless entity @s[tag=fi.carry.paper_man] unless entity @s[tag=fi.carry.leech_blood] unless entity @s[tag=fi.carry.assassinate] unless entity @s[tag=fi.carry.spender] run return 0",
           f"execute {melee} unless score @s zx.atk_ok matches 1 run return 0",
           f"execute store result score #dealt {M} run data get storage zx:combat events[-1].event.actual",
           "execute if score #dealt fi.math matches ..0 run return 0",
           f"function {N}damage/target with storage zx:combat events[-1].event")
    p.item("damage/target",
           '$execute unless entity $(vx_uuid) run return 0',
           '$execute as $(vx_uuid) unless entity @s[tag=sd.floor_enemy] run return 0',
           f"execute if entity @s[tag=fi.carry.leech_blood] run function {N}damage/leech",
           f"$execute if entity @s[tag=fi.carry.paper_man] run function {N}damage/paper {{target:\"$(vx_uuid)\"}}",
           f"$execute {melee} if entity @s[tag=fi.carry.assassinate] run function {N}damage/back {{target:\"$(vx_uuid)\"}}",
           f"$execute {melee} if entity @s[tag=fi.carry.spender] if score @s fi.spender_on matches 1 run function {N}effect/spender/hit {{target:\"$(vx_uuid)\"}}")
    p.item("damage/leech",
           f"scoreboard players operation #heal {M} = #dealt {M}",
           f"execute unless entity @s[tag=fi.blood_cast] run scoreboard players operation #heal {M} /= #ten {M}",
           f"scoreboard players operation @s fi.heal_frac += #heal {M}",
           "scoreboard players operation #heal_pt zx.meta = @s fi.heal_frac",
           f"scoreboard players operation #heal_pt zx.meta /= #thousand {M}",
           f"scoreboard players operation @s fi.heal_frac %= #thousand {M}",
           "function fallendream:lib/heal")
    p.item("damage/paper",
           "tag @s add fi.extra",
           f"scoreboard players operation #extra {M} = #dealt {M}",
           f"execute if score @s fi.paper matches 1 run scoreboard players operation #extra {M} *= #eight {M}",
           f"execute unless score @s fi.paper matches 1 run scoreboard players operation #extra {M} *= #three {M}",
           '$data modify storage zx:in arg set value {target:"$(target)",type:"fallendream:true_damage",damage:0.0,uncapped:1b}',
           f"execute store result storage zx:in arg.damage double 0.0001 run scoreboard players get #extra {M}",
           "function fallendream:api/damage", "tag @s remove fi.extra")
    p.item("damage/back",
           "tag @s add fi.attack_owner",
           f'$execute at $(target) rotated as $(target) rotated ~ 0 positioned ^ ^ ^-0.8 if entity @s[distance=..1.5] run function {N}damage/back_hit {{target:"$(target)"}}',
           "tag @s remove fi.attack_owner")
    p.item("damage/back_hit",
           "tag @s add fi.extra",
           f"scoreboard players operation #extra {M} = #dealt {M}",
           f"scoreboard players operation #extra {M} *= #three {M}",
           '$data modify storage zx:in arg set value {target:"$(target)",type:"fallendream:skill",damage:0.0,uncapped:1b}',
           f"execute store result storage zx:in arg.damage double 0.0001 run scoreboard players get #extra {M}",
           "function fallendream:api/damage", "tag @s remove fi.extra")


def tarot(p, action, second):
    action("tarot_box",
           "execute unless data storage fallentarot:floor card.key run return 0",
           f"function {N}tarot/change")
    second("tarot_box")
    p.item("tarot/change",
           f"execute store result score #new_card {M} run random value 1..21 fallenitem:tarot",
           f"execute if score #new_card {M} >= #card ft.math run scoreboard players add #new_card {M} 1",
           f"execute {FIGHT} run function fallentarot:combat/clear",
           f"scoreboard players operation #card ft.math = #new_card {M}",
           "execute store result score #reverse ft.math run random value 0..1 fallenitem:tarot",
           "function fallentarot:set_card",
           f"execute as {PARTY} at @s if score @s zx.rg_room matches 0..24 run function fallentarot:tool/refresh",
           f"execute {FIGHT} if data storage {RUN} current.x run function fallentarot:combat/start with storage {RUN} current",
           f"execute as {PARTY} run function fallentarot:info with storage fallentarot:floor card")


def field_items(p, action, second, stat):
    action("broom", "execute if score @s fi.rush matches 1.. run return 0",
           "scoreboard players set @s fi.rush 120",
           "tag @e[tag=fi.broom_hit,distance=0..] remove fi.broom_hit")
    second("broom")
    p.item("effect/broom/tick",
           "scoreboard players remove @s fi.rush 1",
           f"execute rotated ~ 0 positioned ^ ^ ^0.65 if block ~ ~ ~ air if block ~ ~1 ~ air run return run function {N}effect/broom/step",
           "scoreboard players set @s fi.rush 0")
    p.item("effect/broom/step", "teleport @s ~ ~ ~",
           f"execute if entity @e[{ENEMY},distance=..1.25,tag=!fi.broom_hit] run function {N}effect/broom/hit")
    p.item("effect/broom/hit",
           *stat("max_mana"),
           f'data modify storage zx:in arg set value {{target:"@e[{ENEMY},distance=..1.25,tag=!fi.broom_hit]",type:"fallendream:skill",damage:0.0,uncapped:1b}}',
           "execute store result storage zx:in arg.damage double 0.08 run data get storage manacore:out r.value",
           "function fallendream:api/damage",
           f"tag @e[{ENEMY},distance=..1.25,tag=!fi.broom_hit] add fi.broom_hit")
    action("banner", f"execute store result score #flag {M} run random value 1..3 fallenitem:banner",
           f"execute summon minecraft:marker run function {N}effect/banner/spawn",
           'summon minecraft:item_display ~ ~ ~ {Tags:["fi.flag_visual"],item:{id:"minecraft:red_banner",count:1},transformation:{translation:[0f,0.8f,0f],scale:[0.8f,0.8f,0.8f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')
    p.item("effect/banner/spawn",
           "tag @s add fi.flag", "scoreboard players set @s fi.flag_time 12",
           "scoreboard players operation @s fi.flag_kind = #flag fi.math",
           f"scoreboard players add #flag_serial {M} 1",
           f"scoreboard players operation @s fi.instance = #flag_serial {M}")
    p.item("effect/banner/second",
           "scoreboard players remove @s fi.flag_time 1",
           *(f"execute if score @s fi.flag_time matches {remaining} run function {N}effect/banner/pulse"
             for remaining in (9, 6, 3, 0)),
           f"execute if score @s fi.flag_time matches ..0 store result storage fallenitem:banner apply.id int 1 run scoreboard players get @s fi.instance",
           f"execute if score @s fi.flag_time matches ..0 run function {N}effect/banner/forget with storage fallenitem:banner apply",
           "execute if score @s fi.flag_time matches ..0 run kill @e[tag=fi.flag_visual,distance=..0.01]",
           "execute if score @s fi.flag_time matches ..0 run kill @s")
    p.item("effect/banner/pulse",
           "execute unless score #phase sd.floor matches 2 run return 0",
           "execute store result storage fallenitem:banner apply.id int 1 run scoreboard players get @s fi.instance",
           "execute store result storage fallenitem:banner apply.kind int 1 run scoreboard players get @s fi.flag_kind",
           f"execute as @e[{ENEMY},distance=..5] run function {N}effect/banner/target")
    p.item("effect/banner/target",
           "data modify storage fallenitem:banner apply.mob set from entity @s UUID",
           f"function {N}effect/banner/level with storage fallenitem:banner apply")
    p.item("effect/banner/level",
           f"scoreboard players set #banner_level {M} 0",
           f'$execute if data storage fallenitem:banner counts.f$(id)."$(mob)" store result score #banner_level {M} run data get storage fallenitem:banner counts.f$(id)."$(mob)"',
           f'execute store result storage fallenitem:banner apply.level int 1 run scoreboard players get #banner_level {M}',
           f"function {N}effect/banner/give with storage fallenitem:banner apply",
           f"scoreboard players add #banner_level {M} 1",
           f'$execute store result storage fallenitem:banner counts.f$(id)."$(mob)" int 1 run scoreboard players get #banner_level {M}')
    p.item("effect/banner/give",
           f"$scoreboard players set #flag_active {M} $(kind)",
           *(f'$execute if score #flag_active {M} matches {index} run effect give @s minecraft:{effect} 1 $(level) true'
             for index, effect in enumerate(("weakness", "slowness", "levitation"), 1)))
    p.item("effect/banner/forget", "$data remove storage fallenitem:banner counts.f$(id)")
