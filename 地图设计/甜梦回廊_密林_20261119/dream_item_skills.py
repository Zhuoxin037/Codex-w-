"""Item hooks into the existing mana, cooldown and staff projectile pipelines."""
from dream_items import ACTIVE, M, N, j


def stage_skills(p, action, second):
    second("golem")
    action("golem",
           "execute unless score #phase sd.floor matches 2 run return 0",
           "function fallendream:lib/uuid",
           'data modify storage manacore:in arg set value {uuid:""}',
           "data modify storage manacore:in arg.uuid set from storage zx:data self.uuid",
           "function manacore:api/cooldown/reset_all",
           "scoreboard players set @s fi.golem_drain 1")
    for function, before in (("manacore:internal/mana/consume", "scoreboard players set #ok manacore.math 0"),
                             ("manacore:internal/skill/check_mana", "#cur manacore.math < #need")):
        p.around(function, before,
                 f"execute if entity @s[{ACTIVE}] unless data storage zx:work mp_p{{passive:1b}} run function {N}golem/check")
    p.item("golem/check",
           f"execute if entity @s[tag=fi.carry.golem] run function {N}golem/cost",
           "execute if score @s fi.golem_drain matches 1 run function fallenitem:golem/drain")
    p.item("golem/cost",
           f"scoreboard players operation #extra_cost {M} = #need manacore.math",
           f"scoreboard players operation #extra_cost {M} /= #ten {M}",
           f"scoreboard players operation #extra_cost {M} *= #three {M}",
           f"scoreboard players operation #need manacore.math += #extra_cost {M}")
    p.item("golem/drain",
           f"scoreboard players operation #extra_cost {M} = #cur manacore.math",
           f"scoreboard players operation #extra_cost {M} /= #five {M}",
           f"scoreboard players operation #need manacore.math += #extra_cost {M}")
    p.around("manacore:internal/cooldown/start_go", "start_done with storage",
             f"execute if entity @s[{ACTIVE},tag=fi.carry.golem] if score #dur manacore.math matches 1.. run function {N}golem/cooldown")
    p.item("golem/cooldown",
           f"scoreboard players operation #dur manacore.math *= #seven {M}",
           f"scoreboard players operation #dur manacore.math /= #ten {M}")

    second("crystal_ball", "$scoreboard players set @s fi.crystal_id $(id)")
    action("crystal_ball",
           f"function {N}crystal/use with storage fallenitem:work work_item",
           "execute unless score #crystal_used fi.math matches 1 run return 0")
    p.around("fallendream:projectile/ball/fire", 'ball.attack_kind set value "staff"',
             f'execute if entity @s[{ACTIVE},tag=fi.carry.crystal_ball,tag=!fi.crystal_replay] run function {N}crystal/find',
             after=True)
    p.item("crystal/find",
           'execute unless data storage zx:work ball{attack_kind:"staff"} run return 0',
           'execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["staff"]}] run return 0',
           "execute unless score @s fi.crystal_id matches 1.. run return 0",
           "execute store result storage fallenitem:work snap.id int 1 run scoreboard players get @s fi.crystal_id",
           f"function {N}crystal/record with storage fallenitem:work snap")
    p.item("crystal/record",
           '$execute unless data storage fallenitem:items i$(id).shots run data modify storage fallenitem:items i$(id).shots set value []',
           '$data modify storage fallenitem:items i$(id).shots append from storage zx:work ball',
           '$execute if data storage fallenitem:items i$(id).shots[3] run data remove storage fallenitem:items i$(id).shots[0]')
    p.item("crystal/use",
           "scoreboard players set #crystal_used fi.math 0",
           "$execute if score #i$(id) fi.ready > #now manacore.meta run return 0",
           "$execute unless data storage fallenitem:items i$(id).shots[0] run return 0",
           "$data modify storage fallenitem:work replay set from storage fallenitem:items i$(id).shots",
           "$data remove storage fallenitem:items i$(id).shots",
           "$scoreboard players operation #i$(id) fi.ready = #now manacore.meta",
           "$scoreboard players add #i$(id) fi.ready 240",
           "tag @s add fi.crystal_replay",
           f"function {N}crystal/replay",
           "tag @s remove fi.crystal_replay", "scoreboard players set #crystal_used fi.math 1")
    p.item("crystal/replay",
           "data modify storage zx:work ball set from storage fallenitem:work replay[0]",
           "data remove storage fallenitem:work replay[0]",
           "function fallendream:projectile/ball/fire",
           f"execute if data storage fallenitem:work replay[0] run function {N}crystal/replay")

    for event in ("skill_cast", "cooldown_start"):
        p.asset(f"data/manacore/tags/function/event/{event}.json", j({"values": [N + "skill/after"]}))
    p.item("skill/after",
           "execute if entity @s[tag=fi.battery_running] run scoreboard players set @s fi.battery_cast 1",
           f"execute unless entity @s[{ACTIVE},tag=fi.carry.mana_case] run return 0",
           "execute unless score @s fi.mana_serial matches 1.. run return 0",
           "execute if score @s fi.cast_tick = #now manacore.meta run return 0",
           "scoreboard players operation @s fi.cast_tick = #now manacore.meta",
           "execute store result storage fallenitem:work mana_case.id int 1 run scoreboard players get @s fi.mana_serial",
           f"function {N}mana_case/charge with storage fallenitem:work mana_case")
    p.item("mana_case/charge",
           "$scoreboard players add #i$(id) fi.mana 10",
           "$execute if score #i$(id) fi.mana matches 501.. run scoreboard players set #i$(id) fi.mana 500")
    battery(p, action, second)


def battery(p, action, second):
    from json import loads
    from dream_items import F

    second("battery",
           "execute unless score @s fi.battery_equip matches 0.. run function fallenitem:battery/equip")
    p.item("battery/equip",
           "function fallendream:lib/uuid",
           'data modify storage fallenitem:battery user.uuid set from storage zx:data self.uuid',
           f"function {N}battery/equip_clock with storage fallenitem:battery user")
    p.item("battery/equip_clock",
           '$function sweetdream_floor:clock/seed {uuid:"$(uuid)"}',
           '$execute store result score @s fi.battery_equip run data get storage manacore:players "$(uuid)".sd_weapon_clock')
    filename = "manacore:internal/cooldown/start_go"
    original = (p.root / p.path(filename)).read_text(encoding="utf8").splitlines()
    cut = next(i for i, row in enumerate(original) if row.startswith("execute if score #dur manacore.math matches ..0 "))
    p.mc(filename, *original[:cut],
         f'$execute if entity @s[{ACTIVE},tag=fi.carry.battery,tag=!fi.battery_running] if score #dur manacore.math matches 1.. run function {N}battery/discount {{uuid:"$(uuid)",skill:"$(skill)"}}',
         *original[cut:],
         f'$execute if entity @s[{ACTIVE}] if score #total manacore.math matches 1.. run function {N}battery/record {{uuid:"$(uuid)",skill:"$(skill)"}}')
    p.item("battery/record",
           '$execute if data storage manacore:players "$(uuid)".cooldowns."$(skill)".end run data modify storage fallenitem:battery history."$(uuid)"."$(skill)" set from storage manacore:players "$(uuid)".cooldowns."$(skill)"')
    p.item("battery/discount",
           '$execute unless data storage sweetdream_floor:clock weapons."$(skill)" run return 0',
           '$execute unless data storage fallenitem:battery history."$(uuid)"."$(skill)".end run return 0',
           '$function sweetdream_floor:clock/cooldown_now {uuid:"$(uuid)",skill:"$(skill)"}',
           f'$execute store result score #ready {M} run data get storage fallenitem:battery history."$(uuid)"."$(skill)".end',
           f'$execute store result score #reserve {M} run data get storage fallenitem:battery history."$(uuid)"."$(skill)".total 0.5',
           f"scoreboard players operation #ready {M} > @s fi.battery_equip",
           f"scoreboard players operation #elapsed {M} = #sd_weapon_now manacore.math",
           f"scoreboard players operation #elapsed {M} -= #ready {M}",
           f"execute unless score #elapsed {M} matches 1.. run return 0",
           f"scoreboard players operation #elapsed {M} < #reserve {M}",
           f"scoreboard players operation #dur manacore.math -= #elapsed {M}",
           f"execute if score #dur manacore.math matches ..0 run scoreboard players set #dur manacore.math 1")
    action("battery",
           f"execute if entity @s[tag=fi.battery_running] run return 0",
           f"execute store result score #battery_slot {M} run data get entity @s SelectedItemSlot",
           f"execute unless score #battery_slot {M} matches 1..8 run return 0",
           f"scoreboard players remove #battery_slot {M} 1",
           f"execute store result storage fallenitem:battery user.slot int 1 run scoreboard players get #battery_slot {M}",
           f"return run function {N}battery/inspect with storage fallenitem:battery user")
    supported = []
    for line in p.read(F + "pool/load"):
        mark = " entries append value "
        if mark not in line:
            continue
        entry = loads(line.partition(mark)[2])
        if entry["category"] not in ("sword", "axe", "staff", "tool"):
            continue
        key = entry["id"]
        directory = entry["fn"].rsplit("/", 1)[0]
        names = ("skill", "cast") if entry["category"] == "staff" else ("cast", "skill")
        cast = next((f"{directory}/{name}" for name in names
                     if any((pack / p.path(f"{directory}/{name}")).is_file() for pack in p.packs)), None)
        if cast is None:
            continue
        supported.append(key)
        p.item(f"battery/cast/{key}",
               f"function {cast}",
               "return run scoreboard players get @s fi.battery_cast")
    p.item("battery/inspect",
           "data modify storage fallenitem:battery user.weapon set value {}",
           '$data modify storage fallenitem:battery user.weapon set from entity @s Inventory[{Slot:$(slot)b}].components."minecraft:custom_data"',
           f"execute unless data storage fallenitem:battery user.weapon.skill run return 0",
           "data modify storage fallenitem:battery user.key set from storage fallenitem:battery user.weapon.zx[0]",
           "data modify storage fallenitem:battery user.skill set from storage fallenitem:battery user.weapon.skill",
           "function fallendream:lib/uuid",
           "data modify storage fallenitem:battery user.uuid set from storage zx:data self.uuid",
           *(f'execute if data storage fallenitem:battery user{{key:"{key}"}} run return run function {N}battery/fire with storage fallenitem:battery user'
             for key in supported),
           "return 0")
    p.item("battery/fire",
           "data remove storage fallenitem:battery saved",
           '$data modify storage fallenitem:battery saved set from storage manacore:players "$(uuid)".cooldowns."$(skill)"',
           '$data remove storage manacore:players "$(uuid)".cooldowns."$(skill)"',
           'summon minecraft:armor_stand ~ ~ ~ {Invisible:1b,Marker:1b,NoGravity:1b,Tags:["fi.escrow"]}',
           "item replace entity @e[type=minecraft:armor_stand,tag=fi.escrow,distance=..0.02,limit=1] weapon.mainhand from entity @s weapon.mainhand",
           "$item replace entity @s weapon.mainhand from entity @s hotbar.$(slot)",
           "$item replace entity @s hotbar.$(slot) with air",
           "tag @s add fi.battery_running",
           "scoreboard players set @s fi.battery_cast 0",
           f"$function {N}battery/cast/$(key)",
           "tag @s remove fi.battery_running",
           "$item replace entity @s hotbar.$(slot) from entity @s weapon.mainhand",
           "item replace entity @s weapon.mainhand from entity @e[type=minecraft:armor_stand,tag=fi.escrow,distance=0..,limit=1] weapon.mainhand",
           "item replace entity @e[type=minecraft:armor_stand,tag=fi.escrow,distance=0..,limit=1] weapon.mainhand with air",
           "kill @e[type=minecraft:armor_stand,tag=fi.escrow,distance=0..,limit=1]",
           '$execute if score @s fi.battery_cast matches 0 if data storage fallenitem:battery saved run data modify storage manacore:players "$(uuid)".cooldowns."$(skill)" set from storage fallenitem:battery saved',
           "return run scoreboard players get @s fi.battery_cast")
