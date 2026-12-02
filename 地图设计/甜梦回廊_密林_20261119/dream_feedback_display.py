"""Readable item previews, charge and tarot information."""
import json
import re

from dream_feedback import F, N
from dream_items import DEFS, KEY, TIERS, j
from tarot_floor import CARDS, card_rows


TAROT = "fallentarot:floor"
LOOK = "zx:look"
def lines(value, max_units):
    result, line, width = [], "", 0
    for char in value:
        units = 1 if ord(char) > 255 else .54
        if line and width + units > max_units and char not in "。，、；：）！」":
            result.append(line.rstrip())
            line, width = "", 0
        line += char
        width += units
    if line.strip():
        result.append(line.strip())
    return result


def labels(key, tier, cap, passive, active, width):
    from dream_lore import item_lore

    label, color = TIERS[tier]
    return item_lore(key, label, color, cap, passive, active)


def displays(p):
    for key,title,tier,cap,model,passive,active in DEFS:
        name = "fallenitem:pedestal/equip_" + key
        try:
            old = p.read(name)
        except StopIteration:
            continue
        p.mc(name, *(replace_lore(row,j(labels(key,tier,cap,passive,active,21))) for row in old))
        name = "fallenitem:pedestal/register_" + key
        revised = []
        for row in p.read(name):
            token = " set value {"
            if token in row and row.startswith("$data modify storage fallenitem:items"):
                left,_,payload = row.partition(token)
                data = json.loads("{"+payload)
                data["visible"] = preview(title, tier, passive, active)
                row = left + " set value " + j(data)
            revised.append(row)
        p.mc(name,*revised)
    # Place the description on the same anchor as the item; leaving range hides it.
    model = p.read("fallenitem:pedestal/render_item")[0]
    p.mc("fallenitem:pedestal/render_item", model,
         '$summon minecraft:text_display ~ ~ ~ {Tags:["fi.stand","fi.label"],billboard:"center",shadow:1b,background:0,line_width:165,view_range:0.12f,brightness:{block:15,sky:15},transformation:{translation:[0f,1.33f,0f],scale:[0.48f,0.48f,0.48f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},text:{text:"$(title)",color:"$(color)"}}',
         'execute if data storage fallenitem:work display.visible run data modify entity @e[type=minecraft:text_display,tag=fi.label,distance=..0.01,limit=1] text set from storage fallenitem:work display.visible')
    p.mc(F+"run/mirror_text", *p.read(F+"run/mirror_text"),
         f"execute if data storage {TAROT} card.name run function {N}hud/tarot with storage {TAROT} card")
    p.fix("hud/tarot",
          f'$data modify storage {LOOK} xline append value {{text:"  ◇ $(name) · $(side)",color:"$(color)"}}',
          f"execute if data storage {TAROT} card{{id:1}} if score @s ft.rev = #rev ft.math if score @s ft.room = @s zx.rg_room run function {N}hud/fool")
    p.fix("hud/fool",
          f"execute store result storage {LOOK} ff_fool.cell int 1 run scoreboard players get @s ft.room",
          f"function {N}hud/fool_room with storage {LOOK} ff_fool")
    p.fix("hud/fool_room",
          f'$execute if data storage {TAROT} rooms.c$(cell).atk run function {N}hud/fool_values with storage {TAROT} rooms.c$(cell)')
    p.fix("hud/fool_values",
          "$scoreboard players set #ff_enemy ft.math $(atk)",
          "$execute if score #reverse ft.math matches 1 run scoreboard players set #ff_enemy ft.math $(mana)",
          "scoreboard players set #ff_neg2 ft.math -2",
          "execute if score #reverse ft.math matches 1 run scoreboard players operation #ff_enemy ft.math /= #ff_neg2 ft.math",
          "scoreboard players add #ff_enemy ft.math 100",
          f'data modify storage {LOOK} xline append value {{text:"  魔耗 ",color:"gray",extra:[{{score:{{name:"@s",objective:"ft.mana"}}}},{{text:"%　敌攻 "}},{{score:{{name:"#ff_enemy",objective:"ft.math"}}}},{{text:"%"}}]}}')
    cards(p)
    item_hud(p)
    cabinet(p)


def cards(p):
    for key, name in CARDS.values():
        p.mc("fallentarot:card/"+key, *card_rows(key, name))


def replace_lore(row, new_lore):
    start = row.index("minecraft:lore=")+len("minecraft:lore=")
    end = row.index(",minecraft:custom_data=",start)
    return row[:start] + new_lore + row[end:]


def preview(title,tier,passive,active):
    content = [{"text":title,"color":TIERS[tier][1],"italic":False},
               {"text":"  "+TIERS[tier][0],"color":"gray","italic":False}]
    for word,desc in (("被动技能",passive),("主动技能",active)):
        if desc:
            wrapped=lines(desc,18)
            content.append({"text":"\n"+word,"color":"gold","italic":False})
            content.extend({"text":"\n"+line,"color":"gray","italic":False} for line in wrapped)
    return content


def item_hud(p):
    path="fallendream:equipment/tool/look/render_go"
    rows=p.read(path)
    title=next(row for row in rows if row.startswith("title @s actionbar "))
    start=title.index('{"text":"   ⏳')
    end=title.index('{"nbt":"xline"',start)
    p.mc(path,*(row for row in rows if row!=title),
         f"execute if entity @s[tag=sd.floor_hud] if items entity @s weapon.mainhand {KEY} run return run function {N}hud/item",
         title)
    p.fix("hud/item",
          f"execute store result storage {LOOK} ff_item.id int 1 run data get entity @s SelectedItem.components.\"minecraft:custom_data\".fi_serial",
          f"function {N}hud/charge with storage {LOOK} ff_item",
          title[:start]+title[end:])
    p.fix("hud/charge",
          f'$execute unless data storage fallenitem:items i$(id).cap run return 0',
          f'$execute if data storage fallenitem:items i$(id){{type:"crystal_ball"}} run return run function {N}hud/crystal {{id:$(id)}}',
          '$scoreboard players operation #ff_charge fi.math = #i$(id) fi.charge',
          f'$data modify storage {LOOK} xline append value {{text:"  充能 ",color:"#ebce94",extra:[{{score:{{name:"#ff_charge",objective:"fi.math"}}}},{{text:"/"}},{{nbt:"i$(id).cap",storage:"fallenitem:items"}}]}}')
    p.fix("hud/crystal",
          "scoreboard players set #ff_seconds fi.math 0",
          '$execute if score #i$(id) fi.ready > #now manacore.meta run scoreboard players operation #ff_seconds fi.math = #i$(id) fi.ready',
          "execute if score #ff_seconds fi.math matches 1.. run scoreboard players operation #ff_seconds fi.math -= #now manacore.meta",
          "scoreboard players add #ff_seconds fi.math 19",
          "scoreboard players set #ff_twenty fi.math 20",
          "scoreboard players operation #ff_seconds fi.math /= #ff_twenty fi.math",
          f'data modify storage {LOOK} xline append value {{text:"  水晶球 ",color:"#ebce94",extra:[{{score:{{name:"#ff_seconds",objective:"fi.math"}}}},{{text:" 秒"}}]}}')


def cabinet(p):
    path=F+"wardrobe/draw"
    p.mc(path, *(row.replace("装备寄存","寄存").replace("#f4e2c1","#fff0ca").replace("#b5dfd7","#e7d4aa") for row in p.read(path) if "右击存取" not in row))
    path=F+"wardrobe/contents"
    p.mc(path, *(row for row in p.read(path) if "空位" not in row))
