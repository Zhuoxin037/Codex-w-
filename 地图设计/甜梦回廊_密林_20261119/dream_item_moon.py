"""Run a recorded card beside the current card with independent combat state."""
from dream_items import M, N, PARTY, RUN


SLOTS = range(1, 5)
ROOTS = {"arc", "card", "combat", "fool", "love", "tower"}


def retarget(row, index):
    # The damage type already exists. Each record owns its scores, actors and storage.
    return (row.replace("fallentarot:aftershock", "__aftershock__")
            .replace("fallentarot:stone", "__stone__")
            .replace("fallentarot:", f"fallenmoon{index}:")
            .replace("ft.", f"fm{index}.")
            .replace("__aftershock__", "fallentarot:aftershock")
            .replace("__stone__", "fallentarot:stone"))


def stage_moon(p, action, second):
    prefix = p.path("fallentarot:load").rsplit("/", 1)[0]
    files = {}
    for pack in reversed(p.packs):
        for path in (pack / prefix).rglob("*.mcfunction"):
            key = path.relative_to(pack / prefix).with_suffix("").as_posix()
            if key.split("/", 1)[0] in ROOTS and not key.startswith("fool/script/"):
                files[key] = path.read_text(encoding="utf8").splitlines()
    for index in SLOTS:
        for key, rows in files.items():
            p.mc(f"fallenmoon{index}:{key}", *(retarget(row, index) for row in rows))
        p.mc(f"fallenmoon{index}:load", *(retarget(row, index) for row in p.read("fallentarot:load")))
        moon_slot(p, index)

    second("false_moon", f"function {N}moon/register with storage fallenitem:work work_item")
    action("false_moon",
           f"return run function {N}moon/use with storage fallenitem:work work_item")
    p.item("moon/use",
           'execute unless data storage fallentarot:floor card.id run return 0',
           f"$execute if data storage fallenitem:items i$(id).moon run return run function {N}moon/restore {{id:$(id)}}",
           "$data modify storage fallenitem:items i$(id).moon set from storage fallentarot:floor card",
           f"$function {N}moon/register {{id:$(id)}}",
           '$title @s actionbar [{text:"已记录 ",color:"light_purple"},{nbt:"i$(id).moon.name",storage:"fallenitem:items"},{text:" · "},{nbt:"i$(id).moon.side",storage:"fallenitem:items"}]',
           "return 1")
    p.item("moon/restore",
           "execute if score #phase sd.floor matches 2 run function fallentarot:combat/clear",
           '$execute store result score #card ft.math run data get storage fallenitem:items i$(id).moon.id',
           '$execute store result score #reverse ft.math run data get storage fallenitem:items i$(id).moon.reverse',
           '$data remove storage fallenitem:items i$(id).moon',
           "function fallentarot:set_card",
           f"execute as {PARTY} at @s if score @s zx.rg_room matches 0..24 run function fallentarot:tool/refresh",
           f"execute if score #phase sd.floor matches 2 if data storage {RUN} current.cell run function fallentarot:combat/start with storage {RUN} current",
           f"execute as {PARTY} run function fallentarot:info with storage fallentarot:floor card",
           "return 1")
    p.item("moon/register",
           "$execute unless data storage fallenitem:items i$(id).moon.id run return 0",
           f"$scoreboard players set #moon_item {M} $(id)",
           *(f"execute if score #moon_{i} {M} = #moon_item {M} run return run scoreboard players set #moon_seen_{i} {M} 1" for i in SLOTS),
           *(f"$execute if score #moon_{i} {M} matches 0 run return run function {N}moon/{i}/bind {{id:$(id)}}" for i in SLOTS))
    p.item("moon/load",
           *(line for i in SLOTS for line in (
               f"function fallenmoon{i}:load",
               f"scoreboard players add #moon_{i} {M} 0")))
    p.item("moon/sweep",
           *(f"scoreboard players set #moon_seen_{i} {M} 0" for i in SLOTS))
    p.item("moon/tidy",
           *(f"execute if score #moon_seen_{i} {M} matches 0 if score #moon_{i} {M} matches 1.. run scoreboard players set #moon_{i} {M} 0" for i in SLOTS))
    p.item("moon/tick",
           f"execute in sweetdream:floor_1_forest unless data storage {RUN} {{floor:2}} run function {N}moon/dimension",
           f"execute in sweetdream:floor_2_trial if data storage {RUN} {{floor:2}} run function {N}moon/dimension")
    p.item("moon/dimension", *(f"function {N}moon/{i}/tick" for i in SLOTS))
    p.item("moon/clear",
           *(f"execute if score #armed fm{i}.math matches 1 run function fallenmoon{i}:combat/clear" for i in SLOTS))
    moon_hooks(p)


def moon_slot(p, index):
    fork = f"fallenmoon{index}:"
    math = f"fm{index}.math"
    local = f"moon/{index}/"
    p.item(local + "bind",
           f"$data modify storage {fork}floor card set from storage fallenitem:items i$(id).moon",
           f"execute store result score #card {math} run data get storage {fork}floor card.id",
           f"execute store result score #reverse {math} run data get storage {fork}floor card.reverse",
           f"scoreboard players add #rev {math} 1",
           f"scoreboard players operation #moon_{index} {M} = #moon_item {M}",
           f"scoreboard players set #moon_seen_{index} {M} 1",
           "return 1")
    p.item(local + "tick",
           f"scoreboard players set #live {math} 0",
           f"execute unless score #moon_{index} {M} matches 1.. run return run function {N}{local}stop",
           f"execute unless entity {PARTY} run return run function {N}{local}stop",
           f"execute if score #card {math} = #card ft.math if score #reverse {math} = #reverse ft.math run return run function {N}{local}stop",
           f"execute if score #card {math} matches 3 if score #card ft.math matches 3 run return run function {N}{local}stop",
           *(f"execute if score #live fm{i}.math matches 1 if score #card {math} = #card fm{i}.math if score #reverse {math} = #reverse fm{i}.math run return run function {N}{local}stop" for i in range(1, index)),
           *(f"execute if score #live fm{i}.math matches 1 if score #card {math} matches 3 if score #card fm{i}.math matches 3 run return run function {N}{local}stop" for i in range(1, index)),
           f"scoreboard players set #live {math} 1",
           f"execute if score #card {math} matches 1 as {PARTY} at @s if score @s zx.rg_room matches 0..24 run function {N}{local}visit",
           f"execute unless score #phase sd.floor matches 2 run return run function {N}{local}stop",
           f"execute unless data storage {RUN} current.cell run return run function {N}{local}stop",
           f"execute unless score #armed {math} matches 1 run function {fork}combat/start with storage {RUN} current",
           f"execute if score #armed {math} matches 1 run function {fork}combat/tick")
    p.item(local + "visit",
           f"execute as @s if score @s fm{index}.rev = #rev {math} if score @s fm{index}.room = @s zx.rg_room run return 0",
           f"execute store result storage {fork}floor refresh.cell int 1 run scoreboard players get @s zx.rg_room",
           f"function {fork}fool/visit with storage {fork}floor refresh")
    p.item(local + "stop",
           f"execute if score #armed {math} matches 1 run function {fork}combat/clear",
           f"execute as @a[scores={{fm{index}.cap=1..}}] run function {fork}love/restore_previous")


def moon_hooks(p):
    # Insert extra card checks where the original card participates in skill calculation.
    for name in ("internal/skill/check_mana", "internal/mana/consume", "internal/cooldown/start_go"):
        full = f"manacore:{name}"
        current = p.root / p.path(full)
        rows = current.read_text(encoding="utf8").splitlines() if current.exists() else p.read(full)
        generated = []
        for row in rows:
            generated.append(row)
            if row.startswith("execute ") and ("fallentarot:fool/cost" in row or "fallentarot:arc/magician/" in row
                                               or "run scoreboard players set @s ft.flag 1" in row):
                generated.extend(f"execute if score #live fm{i}.math matches 1 " + retarget(row[8:], i) for i in SLOTS)
        p.mc(full, *generated)
