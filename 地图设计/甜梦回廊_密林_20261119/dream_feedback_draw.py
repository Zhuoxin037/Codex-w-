"""Put category, tag, and claim interactions at the same in-world table."""
from dream_feedback import F, N, RUN


D = "drawlab:combat/"
STATE = "drawlab:combat"


def text(x, y, z, value, tag, scale=.72):
    return (f'summon minecraft:text_display ~{x:g} ~{y:g} ~{z:g} '
            f'{{Tags:["{tag}"],billboard:"center",background:0,shadow:1b,'
            f'brightness:{{block:15,sky:15}},text:{value},'
            f'transformation:{{translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f],'
            'left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')


def draw_table(p):
    p.mc(D + "room/build", *table_build())
    p.mc(D + "room/prompt", text(0, .96, 0, '{text:"抽取装备",color:"#f4d8a1"}', "dl.idle"))
    p.mc(D + "room/start", *(row for row in p.read(D + "room/start") if "tellraw" not in row))
    p.mc(D + "room/clear", *p.read(D + "room/clear"), "kill @e[tag=ff.choice,distance=0..]")
    p.mc(D + "room/end", *p.read(D + "room/end"), f"data remove storage {STATE} event_source")
    p.around(D + "room/tick", "scoreboard players set #remaining dl.combat 0",
             f"execute as @e[type=minecraft:interaction,tag=ff.option,distance=0..] at @s if data entity @s interaction.player run function {N}draw/click")
    p.fix("draw/click",
          f"data modify storage {STATE} tap.uuid set from entity @s interaction.player",
          "data remove entity @s interaction",
          f"execute store result storage {STATE} tap.code int 1 run scoreboard players get @s ff.option",
          f"function {N}draw/resolve with storage {STATE} tap")
    p.fix("draw/resolve",
          f'$execute as @a[nbt={{UUID:$(uuid)}},distance=..4] at @s run function {N}draw/input {{code:$(code)}}')
    p.fix("draw/input",
          "$scoreboard players set #input sd.floor $(code)",
          f"function {D}turn/input")
    p.mc(F + "reward/category_menu", f"execute if data storage {STATE} room run return run function {N}draw/menu with storage {STATE} room",
         *(row for row in p.read(F + "reward/category_menu") if "先选" not in row))
    p.mc(F + "reward/show", f"execute if data storage {STATE} room run return run function {N}draw/menu with storage {STATE} room",
         *p.read(F + "reward/show"))
    p.fix("draw/menu", f"$execute positioned $(x).5 81 $(z).5 run function {N}draw/choices")
    p.fix("draw/choices",
          "kill @e[tag=dl.idle,distance=..5]",
          "kill @e[tag=ff.choice,distance=..5]",
          f'execute if data storage {RUN} {{choosing_category:1b}} run return run function {N}draw/categories',
          *(f"execute if data storage {RUN} offers[{i}] run function {N}draw/tag_{i}" for i in range(4)))
    categories = [option(x, 38+i, f'{{text:"{name}",color:"#f4d8a1"}}')
                  for i,(x,name) in enumerate(((-.57,"武器"),(.57,"盔甲")))]
    p.fix("draw/categories", *(row for lines in categories for row in lines))
    for i, x in enumerate((-.99,-.33,.33,.99)):
        p.fix(f"draw/tag_{i}", *option(x, 30+i, f'{{nbt:"offers[{i}].name",storage:"{RUN}",color:"#e9cf9d"}}', compact=True))
    blank = '{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"drawlab:tablet"}}'
    choose = []
    for row in p.read(D + "draw/choose"):
        if "unless data storage drawlab:combat items[0]" in row:
            row = f"execute unless data storage {STATE} items[0] run data modify storage {STATE} items append value {blank}"
        if f"function {D}draw/stage" in row:
            choose += ["kill @e[tag=ff.choice,distance=0..]",
                       *(f"execute unless data storage {STATE} items[{i}] run data modify storage {STATE} items append value {blank}" for i in range(1,4))]
        choose.append(row)
    p.mc(D + "draw/choose", *choose)
    p.mc(D + "draw/start_claim",
         "kill @e[tag=ff.choice,distance=0..]",
         "scoreboard players set #turn dl.combat 3",
         f"function {N}draw/claim_prompt_at with storage {STATE} room")
    p.fix("draw/claim_prompt_at", f"$execute positioned $(x).5 81 $(z).5 run function {N}draw/claim_prompt")
    p.fix("draw/claim_prompt", text(0, 1.34, 0, '{text:"右击领取",color:"#f4d8a1"}', "dl.play"))
    p.mc(D + "turn/full",
         'title @s actionbar {text:"背包已满",color:"yellow"}',
         f"function {N}draw/full_at with storage {STATE} room")
    p.fix("draw/full_at", f"$execute positioned $(x).5 81 $(z).5 unless entity @e[tag=ff.choice,distance=..3] run function {N}draw/full")
    p.fix("draw/full", *option(.92, 116, '{text:"销毁",color:"#dcafa2"}'))
    slots = [f"hotbar.{i}" for i in range(9)] + [f"inventory.{i}" for i in range(27)]
    p.mc(D + "turn/claim",
         "scoreboard players set #space dl.combat 0",
         *(f"execute if score #space dl.combat matches 0 unless items entity @s {slot} * run scoreboard players set #space dl.combat 1" for slot in slots),
         f"execute if score #space dl.combat matches 0 run return run function {D}turn/full",
         f"execute if data storage {STATE} result.id run function {F}reward/give_go with storage {STATE} result",
         f"function {D}turn/done")
    p.mc(D + "turn/input", *(row for row in p.read(D + "turn/input") if "matches 117 " not in row))
    p.mc(D + "turn/release", "kill @e[tag=ff.choice,distance=0..]", *p.read(D + "turn/release"))
    p.mc(D + "turn/done", *(row for row in p.read(D + "turn/done") if "轮到下一位" not in row))
    join = []
    for row in p.read(D + "turn/join"):
        if row == f"function {F}reward/ask":
            join.append(f'execute if data storage {STATE} room{{kind:"event"}} if data storage {STATE} event_source run data modify storage {RUN} draw_source set from storage {STATE} event_source')
        join.append(row.replace(f'if data storage {RUN} current{{kind:"elite"}}',
                                f'if data storage {STATE} room{{kind:"elite"}}'))
    p.mc(D + "turn/join", *join)
    # Event equipment uses the same animated claim path, with one recipient.
    p.around(F + "reward/ask", "data remove storage sweetdream_floor:run exact_tier",
             f'execute if data storage {RUN} choice_room{{kind:"event"}} unless data storage {STATE} room run return run function {N}draw/event')
    p.fix("draw/event",
          f'data modify storage {STATE} event_source set value "normal"',
          f"execute if data storage {RUN} draw_source run data modify storage {STATE} event_source set from storage {RUN} draw_source",
          "tag @s add ff.event_chooser",
          "execute as @a[tag=sd.floor_run,tag=!ff.event_chooser,distance=0..] if score @s sd.flow_pick = #flow_pick sd.floor run scoreboard players operation @s dl.done = #flow_pick sd.floor",
          "tag @s remove ff.event_chooser",
          f"function {D}room/start")


def option(x, code, value, compact=False):
    width = ".61" if compact else ".94"
    return (
        text(x, 1.0, .20, value, "ff.choice", .68 if compact else .8),
        f'summon minecraft:interaction ~{x:g} ~.95 ~.20 {{Tags:["ff.choice","ff.option","ff.o{code}"],width:{width}f,height:.42f,response:1b}}',
        f"scoreboard players set @e[type=minecraft:interaction,tag=ff.o{code},distance=..3,limit=1] ff.option {code}",
    )


def piece(x,y,z,w,h,d,block):
    return (f'summon minecraft:block_display ~{x:g} ~{y:g} ~{z:g} '
            f'{{Tags:["dl.set"],block_state:{{Name:"minecraft:{block}"}},'
            f'transformation:{{translation:[0f,0f,0f],scale:[{w}f,{h}f,{d}f],'
            'left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')


def octagon(half, bevel, y, height, block):
    shoulder = half - bevel
    return (
        piece(-half, y, -shoulder, 2 * half, height, 2 * shoulder, block),
        piece(-shoulder, y, -half, 2 * shoulder, height, bevel, block),
        piece(-shoulder, y, shoulder, 2 * shoulder, height, bevel, block),
    )


def altar():
    # A floor-mounted copper socket. The hollow opening leaves the draw animation visible.
    yield from octagon(.69, .18, .01, .057, "polished_blackstone")
    yield from octagon(.61, .17, .067, .142, "chiseled_tuff")
    yield from octagon(.57, .15, .209, .033, "waxed_exposed_cut_copper")
    yield from octagon(.51, .145, .242, .10, "polished_deepslate")
    yield piece(-.265, .342, -.265, .53, .027, .53, "waxed_oxidized_cut_copper")
    yield piece(-.155, .369, -.155, .31, .021, .31, "pearlescent_froglight")
    for side in (-1, 1):
        foot = -.42 if side < 0 else .28
        body = -.38 if side < 0 else .26
        neck = -.342 if side < 0 else .237
        yield piece(foot, .342, -.215, .14, .081, .43, "polished_blackstone")
        yield piece(body, .423, -.148, .12, .152, .296, "waxed_oxidized_cut_copper")
        yield piece(neck, .575, -.10, .105, .026, .20, "waxed_exposed_cut_copper")
        yield piece(neck, .601, -.081, .105, .066, .162, "polished_blackstone")


def table_build():
    return (*altar(),
            'summon minecraft:interaction ~ ~.04 ~ {Tags:["dl.click"],width:1.46f,height:.66f,response:1b}',
            f"function {D}room/prompt")
