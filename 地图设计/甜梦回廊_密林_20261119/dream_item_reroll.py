"""Refresh the bearer’s equipment in place and reapply their talent grants."""
import json
import re
from collections import defaultdict

from dream_items import F, M, N


def stage_d4(p, action):
    equipment = {}
    grouped = defaultdict(list)
    for line in p.read(F + "pool/load"):
        marker = " entries append value "
        if marker not in line:
            continue
        entry = json.loads(line.partition(marker)[2])
        given = ""
        for source in (entry["signed"], entry["fn"]):
            try:
                rows = p.read(source)
            except StopIteration:
                continue
            given = next((row.partition("give @s ")[2] for row in rows
                          if row.startswith(("$give @s ", "give @s "))), "")
            if given:
                break
        if not given:
            continue
        given = given.replace("$(refund)", str(entry.get("raw_refund", 0)))
        if "$(" in given:
            continue
        armor_slot = re.search(r'equippable=\{slot:"?([a-z]+)', given)
        if entry["category"] == "armor" and not armor_slot:
            continue
        key = armor_slot[1] if entry["category"] == "armor" else entry.get("group", "weapon")
        pair = (key, entry["tier"])
        equipment[entry["id"]] = (pair, given)
        grouped[pair].append(entry)

    slots = [(f"hotbar.{i}", i) for i in range(9)]
    slots += [(f"inventory.{i}", i + 9) for i in range(27)]
    slots += [("weapon.offhand", -106)]
    slots += [(f"armor.{slot}", i + 100) for i, slot in enumerate(("feet", "legs", "chest", "head"))]
    action("d4",
           f"scoreboard players set #rerolled {M} 0",
           f"scoreboard players set #reroll_job {M} 0",
           f"scoreboard players operation #reroll_job {M} = @s zx.job",
           *(f'execute if data entity @s Inventory[{{Slot:{index}b}}].components."minecraft:custom_data".zx[0] run function {N}d4/slot {{slot:"{slot}",index:{index}}}'
             for slot, index in slots),
           f"function {N}d4/talents",
           f"execute unless score #rerolled {M} matches 1.. run return 0")
    p.item("d4/slot",
           '$data modify storage fallenitem:reroll gear.slot set value "$(slot)"',
           '$data modify storage fallenitem:reroll gear.id set from entity @s Inventory[{Slot:$(index)b}].components."minecraft:custom_data".zx[0]',
           f"function {N}d4/classify with storage fallenitem:reroll gear")
    p.item("d4/classify",
           f"$function {N}d4/gear/$(id) with storage fallenitem:reroll gear")
    for (slot, tier), entries in grouped.items():
        p.item(f"d4/pool/{slot}_{tier}",
               "data modify storage fallenitem:reroll candidates set value []",
               *(f'execute {"if score #reroll_job fi.math matches " + str(e["job"]) + " " if e["job"] else ""}'
                 f'unless data storage fallenitem:excluded ids[{{id:"{e["id"]}"}}] run data modify storage fallenitem:reroll candidates append value {{id:"{e["id"]}"}}'
                 for e in entries))
    for key, ((slot, tier), _) in equipment.items():
        p.item(f"d4/gear/{key}",
               f"function {N}d4/pool/{slot}_{tier}",
               f'data remove storage fallenitem:reroll candidates[{{id:"{key}"}}]',
               f"function {N}d4/pick")
    p.item("d4/pick",
           f"execute store result score #d4_size {M} run data get storage fallenitem:reroll candidates",
           f"execute unless score #d4_size {M} matches 1.. run return 0",
           f"scoreboard players remove #d4_size {M} 1",
           f"execute store result storage fallenitem:reroll select.max int 1 run scoreboard players get #d4_size {M}",
           f"function {N}d4/index with storage fallenitem:reroll select")
    p.item("d4/index",
           f"$execute store result storage fallenitem:reroll select.index int 1 run random value 0..$(max) fallenitem:d4",
           f"function {N}d4/choose with storage fallenitem:reroll select")
    p.item("d4/choose",
           "$data modify storage fallenitem:reroll gear.id set from storage fallenitem:reroll candidates[$(index)].id",
           f"execute if function {N}d4/replacement run scoreboard players add #rerolled {M} 1")
    p.item("d4/replacement",
           f"return run function {N}d4/replace_call with storage fallenitem:reroll gear")
    p.item("d4/replace_call", f"$return run function {N}d4/replace/$(id) with storage fallenitem:reroll gear")
    for key, (_pair, given) in equipment.items():
        p.item(f"d4/replace/{key}", f'$return run item replace entity @s $(slot) with {given}')
    stage_talents(p)


def stage_talents(p):
    tiers = (
        ("return_mana", "herb", "scout", "attack", "health"),
        ("twice", "recover", "cut", "shield", "item_belt"),
        ("rewind", "heart", "starlight", "mana"),
    )
    scores = ("sd.astro_floor", "sd.god_floor", "sd.god_menu", "sd.god_hidden", "sd.astro_last", "sd.astro_cd")
    p.item("d4/talents",
           *(line for index, tags in enumerate(tiers, 1) for line in (
               f"scoreboard players set #d4_t{index} {M} 0",
               *(f"execute if entity @s[tag=sd.astro.{key}] run scoreboard players add #d4_t{index} {M} 1"
                 for key in tags))),
           f"execute if score #d4_t1 {M} matches 0 if score #d4_t2 {M} matches 0 if score #d4_t3 {M} matches 0 run return 0",
           f"scoreboard players add #rerolled {M} 1",
           *(f"scoreboard players operation #d4_saved_{i} {M} = @s {obj}" for i, obj in enumerate(scores)),
           f"function {F}astrology/reset",
           *(f"execute if score #d4_saved_{i} {M} matches -2147483648..2147483647 run scoreboard players operation @s {obj} = #d4_saved_{i} {M}" for i, obj in enumerate(scores)),
           *(f"scoreboard players reset #d4_saved_{i} {M}" for i in range(len(scores))),
           *(f"execute if score #d4_t{i} {M} matches 1.. run function {N}d4/talent_{i}" for i in (2, 1, 3)))
    for index, tags in enumerate(tiers, 1):
        p.item(f"d4/talent_{index}",
               "data modify storage fallenitem:reroll candidates set value []",
               *(f"execute unless entity @s[tag=sd.astro.{key}] run data modify storage fallenitem:reroll candidates append value {index * 10 + number}"
                 for number, key in enumerate(tags)),
               f"execute store result score #d4_size {M} run data get storage fallenitem:reroll candidates",
               f"execute unless score #d4_size {M} matches 1.. run return 0",
               f"scoreboard players remove #d4_size {M} 1",
               f"execute store result storage fallenitem:reroll select.max int 1 run scoreboard players get #d4_size {M}",
               f"function {N}d4/talent_index with storage fallenitem:reroll select",
               f"scoreboard players remove #d4_t{index} {M} 1",
               f"execute if score #d4_t{index} {M} matches 1.. run function {N}d4/talent_{index}")
    p.item("d4/talent_index",
           "$execute store result storage fallenitem:reroll select.index int 1 run random value 0..$(max) fallenitem:d4_talent",
           f"function {N}d4/talent_pick with storage fallenitem:reroll select")
    p.item("d4/talent_pick",
           "$data modify storage fallenitem:reroll select.id set from storage fallenitem:reroll candidates[$(index)]",
           f"function {N}d4/talent_grant with storage fallenitem:reroll select")
    p.item("d4/talent_grant", f"$function {F}astrology/grant_$(id)")
