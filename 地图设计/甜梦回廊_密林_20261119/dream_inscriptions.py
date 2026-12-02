"""Fix the live floor's use triggers, descriptions and observatory fixture."""
from argparse import ArgumentParser
from pathlib import Path
import json
import re

from dream_feedback_display import preview
from dream_feedback_draw import piece, text
from dream_items import DEFS, ItemOverlay, TIERS, j
from dream_lore import item_lore
from dream_starledger import ACTIVE, KEY, LORE, NS, emit
from migrate_world_resources import WORLD
from tarot_floor import CARD_MARK, CARDS, HAND_ROWS, INFO_ROWS, card_faces, card_rows, hand_lore
from tarot_tools import preview_rows


PACK = "zzzzzzzzzzzzzzzzzzz_fallendream_inscriptions"
P = "falleninscription:"
F = "sweetdream_floor:"
T = "fallentarot:"
S = T + "floor"
I = "fallenitem:pedestal/"
WORK = P + "work"
LORE_MARK = "fd_text:1b"
STAR_OLD = KEY[:-1] + ",!minecraft:custom_data~{fd_text:1b}]"
CARD_OLD = "minecraft:paper[minecraft:custom_data~{ft_card:1b},!minecraft:custom_data~{" + CARD_MARK + "}]"
ITEM_OLD = "minecraft:paper[minecraft:custom_data~{fi_item:1b},!minecraft:custom_data~{fd_text:1b}]"
MELEE_LORE = "fd_melee_lore:1b"
MELEE_DEVICES = {key: passive for key, _, _, _, _, passive, _ in DEFS
                 if key in {"assassinate", "spender", "paper_man", "leech_blood"}}
DEVICE_OLD = (ITEM_OLD, *(f'minecraft:paper[minecraft:custom_data~{{fi_item:1b,fi_type:"{key}"}},'
                        f'!minecraft:custom_data~{{{MELEE_LORE}}}]' for key in MELEE_DEVICES))
INVENTORY = tuple((f"hotbar.{i}", i) for i in range(9)) + tuple(
    (f"inventory.{i}", 9+i) for i in range(27)) + (("weapon.offhand", -106),)


def modifier(p, name, rows, mark=LORE_MARK):
    p.asset(f"data/falleninscription/item_modifier/{name}.json", j([
        {"function": "minecraft:set_lore", "mode": "replace_all", "lore": rows},
        {"function": "minecraft:set_custom_data", "tag": "{" + mark + "}"},
    ]))


def starledger(p):
    emit(p.mc, p.asset)
    tags = re.findall(r"tag=(sd\.astro\.[a-z0-9_]+)", "\n".join(p.read(F+"astrology/list")))
    assert tags
    p.mc(NS+"report", 'tellraw @s {text:"本局天赋",color:"light_purple"}',
             'execute if entity @s[' + ",".join("tag=!"+tag for tag in sorted(set(tags))) +
             '] run return run tellraw @s {text:"尚未获得天赋。",color:"gray"}',
         "function " + F + "astrology/list")
    modifier(p, "star", LORE)


def old_lore(p, key, *predicates):
    p.mc(P+key+"/old", *(f"execute if items entity @s {slot} {predicate} run return 1"
                         for predicate in predicates for slot in ("hotbar.*","inventory.*","weapon.offhand")), "return 0")


def tarot(p):
    for key, name in CARDS.values():
        p.mc(T+"card/"+key, *card_rows(key, name))
        for index, (_, paragraphs, color) in enumerate(card_faces(key)):
            modifier(p, f"tarot/{key}_{index}", hand_lore(paragraphs, color), LORE_MARK + "," + CARD_MARK)
    p.mc(T+"card/hand", *HAND_ROWS)
    p.mc(T+"info", f"execute unless data storage {S} card{{{CARD_MARK}}} run function {P}tarot/refresh with storage {S} card",
         *INFO_ROWS)
    p.mc(T+"scene/title", *(row.replace("$(detail)", "$(title)") for row in p.read(T+"scene/title")))
    p.mc(T+"tool/preview", *preview_rows())
    old_lore(p, "tarot", CARD_OLD)
    p.mc(P+"tarot/sync",
         f"execute unless data storage {S} card{{{CARD_MARK}}} run function {P}tarot/refresh with storage {S} card",
         f"execute if function {P}tarot/old run function {P}tarot/update with storage {S} card")
    p.mc(P+"tarot/refresh", f"$function {T}card/$(key)")
    p.mc(P+"tarot/update",
         f'$data modify storage {WORK} tarot.key set value "$(key)"',
         f'execute store result storage {WORK} tarot.index int 1 run data get storage {S} card.reverse',
         f"function {P}tarot/slots with storage {WORK} tarot")
    p.mc(P+"tarot/slots", *(f"$execute if items entity @s {slot} {CARD_OLD} "
                           f"run item modify entity @s {slot} {P}tarot/$(key)_$(index)" for slot, _ in INVENTORY))


def devices(p):
    rel = "data/fallenitem/function/pedestal"
    keys = sorted({path.stem.removeprefix("register_") for pack in p.packs
                   for path in (pack/rel).glob("register_*.mcfunction")})
    tiers = {tier: i for i, tier in enumerate(TIERS) if tier}
    display_rows = []
    for key in keys:
        register = I+"register_"+key
        rows = p.read(register)
        line = next(row for row in rows if row.startswith("$data modify storage fallenitem:items") and " set value {" in row)
        left,_,payload = line.partition(" set value ")
        data = json.loads(payload)
        mark = LORE_MARK
        if key in MELEE_DEVICES:
            data["passive"] = MELEE_DEVICES[key]
            mark += "," + MELEE_LORE
        tier = tiers[(data["tier"], data["color"])]
        lore = item_lore(key, data["tier"], data["color"], data["cap"], data["passive"], data["active"])
        data["visible"] = preview(data["title"],tier,data["passive"],data["active"])
        p.mc(register, *(left+" set value "+j(data) if row==line else row for row in rows))
        equip = I+"equip_"+key
        p.mc(equip, *(re.sub(r'(minecraft:lore=)(\[.*\])(?=,minecraft:custom_data=)',
                             lambda hit: hit[1]+j(lore), row, count=1)
                      .replace("{fi_item:1b,", "{fi_item:1b,"+mark+",") for row in p.read(equip)))
        modifier(p, f"device/{key}", lore, mark)
        display_rows.append(f'data modify storage {WORK} devices.{key} set value {j(data["visible"])}')
    p.mc(P+"devices/load", f"data modify storage {WORK} devices set value {{}}", *display_rows)
    render = I+"render_item"
    p.mc(render, f'$execute if data storage {WORK} devices.$(type) run data modify storage fallenitem:work display.visible set from storage {WORK} devices.$(type)',
         *p.read(render))
    p.mc(P+"devices/update", *(f'execute if items entity @s {slot} {predicate} '
                              f'run function {P}devices/read {{slot:"{slot}",nbt:{nbt}}}'
                              for slot, nbt in INVENTORY for predicate in DEVICE_OLD))
    p.mc(P+"devices/read",
         f'$data modify storage {WORK} item.key set from entity @s Inventory[{{Slot:$(nbt)b}}].components."minecraft:custom_data".fi_type',
         f'$data modify storage {WORK} item.slot set value "$(slot)"',
         f"function {P}devices/apply with storage {WORK} item")
    p.mc(P+"devices/apply", f"$item modify entity @s $(slot) {P}device/$(key)")


def maintenance(p):
    old_lore(p, "star", STAR_OLD)
    old_lore(p, "device", *DEVICE_OLD)
    p.mc(P+"star/update", *(f"execute if items entity @s {slot} {STAR_OLD} run item modify entity @s {slot} {P}star"
                            for slot,_ in INVENTORY))
    p.mc(P+"active",
         f"execute if function {P}star/old run function {P}star/update",
         f"execute if data storage {S} card.key run function {P}tarot/sync",
         f"execute if function {P}device/old run function {P}devices/update")
    tick = (p.root / p.path(NS+"tick")).read_text(encoding="utf8").splitlines()
    p.mc(NS+"tick", *tick, f"execute as @a[{ACTIVE}] run function {P}active")


def shop(p):
    for kind in ("market","black"):
        path="fallenrooms:shop/quote_"+kind
        rows=p.read(path)
        title=next(row for row in rows if "hover_event" in row)
        detail=next(row for row in rows if "interpret:true" in row)
        index=rows.index(detail)
        p.mc(path, *(row for row in rows[:index] if row!=title),
             f'$data modify storage {WORK} goods set value {{name:"$(name)",preview:$(preview),preview_id:"$(preview_id)"}}',
             f"function {P}shop/format",
             f"function {P}shop/title with storage {WORK} goods",
             detail.replace('storage sweetdream_floor:run shop_quote.preview', f'storage {WORK} goods.preview')
                   .replace('shop_quote.preview', 'goods.preview').replace('storage:"sweetdream_floor:run"',f'storage:"{WORK}"'),
             *rows[index+1:])
        p.mc(P+"shop/title", title.replace(",bold:true",""))
    p.mc(P+"shop/format",
         *(f'data remove storage {WORK} goods.preview."minecraft:lore"[].{part}'
           for part in ("bold","extra[].bold","extra[].extra[].bold")))


def astrolabe(p):
    p.mc("fallenrooms:astral/build",
         f'$execute align xyz positioned ~-4.5 ~ ~-7.5 if block ~ ~ ~ minecraft:chiseled_tuff run return run function {P}astral/ensure {{cell:$(cell)}}',
         f'$execute align xyz positioned ~.5 ~ ~-7.5 if block ~ ~ ~ minecraft:chiseled_tuff run return run function {P}astral/ensure {{cell:$(cell)}}',
         f'$execute align xyz positioned ~-4.5 ~ ~-7.5 run function {P}astral/ensure {{cell:$(cell)}}')
    p.mc(P+"astral/ensure",
         'execute if block ~ ~2 ~ minecraft:amethyst_cluster run setblock ~ ~2 ~ minecraft:air',
         'execute if block ~ ~1 ~ minecraft:amethyst_block run setblock ~ ~1 ~ minecraft:air',
         'execute if entity @e[type=interaction,tag=fd.astral,distance=..0.25] run return 0',
         'kill @e[tag=fr.astrolabe,distance=..7]',
         'kill @e[tag=fnv.astral_decor,distance=..7]',
         'execute unless block ~ ~ ~ minecraft:chiseled_tuff run setblock ~ ~ ~ minecraft:chiseled_tuff',
         'summon minecraft:interaction ~ ~.10 ~ {Tags:["fr.astrolabe","fnv.astrolabe","fd.astral","sd.floor_junction"],width:1.65f,height:2.30f,response:1b}',
         '$scoreboard players set @e[type=interaction,tag=fd.astral,distance=..0.25,limit=1] fr.astro_room $(cell)',
         f"function {P}astral/display")
    rows = [
        piece(-.47,1.00,-.47,.94,.13,.94,"polished_blackstone"),
        piece(-.69,1.13,-.44,1.38,.12,.88,"waxed_weathered_cut_copper"),
        piece(-.46,1.13,-.66,.92,.12,.22,"waxed_weathered_cut_copper"),
        piece(-.46,1.13,.44,.92,.12,.22,"waxed_weathered_cut_copper"),
        piece(-.50,1.25,-.42,1,.048,.84,"polished_blackstone"),
        piece(-.38,1.25,-.53,.76,.048,.11,"polished_blackstone"),
        piece(-.38,1.25,.42,.76,.048,.11,"polished_blackstone"),
    ]
    for x,z in ((-.42,0),(.42,0),(0,-.43),(0,.43),(-.30,-.30),(.30,-.30),(-.30,.30),(.30,.30)):
        rows.append(piece(x-.035,1.30,z-.035,.07,.025,.07,"waxed_cut_copper"))
    rows.extend([
        piece(-.035,1.298,-.35,.07,.039,.35,"amethyst_block"),
        piece(-.035,1.298,0,.07,.039,.29,"calcite"),
        piece(-.105,1.337,-.105,.21,.17,.21,"amethyst_block"),
    ])
    caption = j([{"text":"星盘","color":"#e8ccff"},{"text":"\n右击领取天赋","color":"gray"}])
    rows.append(text(0,2.2,0,caption,"dl.set",.68))
    p.mc(P+"astral/display", *(row.replace('"dl.set"', '"fnv.astral_decor","sd.floor_junction"') for row in rows))


def build(output, source):
    p=ItemOverlay(output, source)
    p.packs = sorted((pack for pack in source.iterdir() if pack.is_dir() and pack.name != PACK), reverse=True)
    p.asset("pack.mcmeta", j({"pack":{"pack_format":71,"description":"坠梦 · 星格、塔罗与占星室"}}))
    p.asset("data/minecraft/tags/function/load.json", j({"values":[P+"devices/load"]}))
    starledger(p)
    tarot(p)
    devices(p)
    maintenance(p)
    shop(p)
    astrolabe(p)


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD/"datapacks")
    parser.add_argument("--output", type=Path, required=True)
    options=parser.parse_args()
    build(options.output, options.source)
