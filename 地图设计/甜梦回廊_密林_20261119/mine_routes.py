"""Wire the second-floor graph, rockfalls and minecart into room navigation."""

from floor_route_map import CELLS, EDGES


M = "fallenmine:"
F = "sweetdream_floor:"
G = "fallendream:rogue/"
RUN = F + "run"
GRAPH = "zx:rogue"
DIM = "sweetdream:floor_2_trial"
STATE = "fallenmine:run"
PLAYER = "tag=sd.floor_run,tag=zx.rg_active,tag=!sd.floor_mirror,gamemode=!spectator,scores={sd.floor_death=0}"
SIDES = {"east": ("~$(radius) ~ ~", "west"), "south": ("~ ~ ~$(radius)", "north"),
         "west": ("~-$(radius) ~ ~", "east"), "north": ("~ ~ ~-$(radius)", "south")}


def put(p, name, *lines):
    p.mc(M + name, *lines)


def edge_args(index):
    a, b = EDGES[index]
    side = "east" if b-a == 1 else "south"
    return f'{{edge:{index},a:{a},b:{b},side:"{side}",back:"{SIDES[side][1]}"}}'


def toast(text, color="gold"):
    return f'tellraw @s {{text:"{text}",color:"{color}"}}'


def append_to(p, path, *lines):
    p.mc(path, *p.read(path), *lines)


def prepend(p, path, *lines):
    p.mc(path, *lines, *p.read(path))


def graph(p):
    put(p, "graph/edges",
        *(line for e in range(len(EDGES)) for line in (
            f"scoreboard players set #me{e} sd.floor 0",
            f"execute store result score #me{e} sd.floor run data get storage {GRAPH} floor.edges[{e}]")))
    put(p, "graph/seed",
        *(f"scoreboard players set #md{cell} sd.floor -1" for cell in CELLS),
        "$scoreboard players set #md$(cell) sd.floor 0",
        "scoreboard players set #mine_distance sd.floor 0")
    put(p, "graph/layer",
        "scoreboard players add #mine_distance sd.floor 1",
        *(f"scoreboard players operation #mp{cell} sd.floor = #md{cell} sd.floor" for cell in CELLS),
        *(f"execute if score #me{edge} sd.floor matches 1 if score #mp{a} sd.floor matches 0.. "
          f"if score #md{b} sd.floor matches -1 run scoreboard players operation #md{b} sd.floor = #mine_distance sd.floor"
          for edge, pair in enumerate(EDGES) for a,b in (pair, pair[::-1])))
    put(p, "graph/search",
        "$execute if score #md$(to) sd.floor matches 0.. run return 1",
        "execute if score #mine_distance sd.floor matches 24.. run return 0",
        f"function {M}graph/layer",
        f"$return run function {M}graph/search {{to:$(to)}}")
    put(p, "graph/from_room", f"function {M}graph/edges", f"$function {M}graph/seed {{cell:$(cell)}}")


def collapse(p):
    prepend(p, F+"generation/reset_pool",
            f"data remove storage {STATE} floor",
            f"execute if data storage {RUN} {{floor:2}} run data modify storage {STATE} floor set value {{risk:18,cave_ins:[],escape:[]}}",
            f"execute if data storage {RUN} {{floor:2}} run return run function {M}event/pool")
    path = F+"room/land"
    old = p.read(path)
    i = next(i for i,line in enumerate(old) if "scoreboard players set @s zx.rg_room" in line)
    p.mc(path, *old[:i],
         f'$execute if dimension {DIM} if entity @s[{PLAYER}] if score @s zx.rg_room matches 0..24 '
         f'unless data storage {GRAPH} floor.cells[{{cell:$(cell),visited:1b}}] run function {M}collapse/arrival {{to:$(cell)}}',
         *old[i:])
    put(p, "collapse/arrival",
        f'$execute if data storage {GRAPH} floor.cells[{{cell:$(to),kind:"entry"}}] run return 0',
        f'$data modify storage {STATE} arrival set value {{to:$(to)}}',
        f"execute store result storage {STATE} arrival.from int 1 run scoreboard players get @s zx.rg_room",
        f"function {M}collapse/remember with storage {STATE} arrival",
        "execute if entity @s[tag=sd.mine_bypass] run return 0",
        f'execute if data storage {RUN} encounter run return 0',
        f'execute if data storage {RUN} choice_room run return 0',
        f"execute unless data storage {STATE} floor.risk run data modify storage {STATE} floor.risk set value 18",
        f"execute store result score #mine_risk sd.floor run data get storage {STATE} floor.risk",
        "execute store result score #mine_roll sd.floor run random value 1..100 fallendream:rogue",
        "execute if score #mine_roll sd.floor > #mine_risk sd.floor run return 0",
        f"function {M}collapse/from with storage {STATE} arrival")
    put(p, "collapse/remember",
        f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(from),visited:1b,present:1b}}] run return 0',
        f'$execute if data storage {GRAPH} floor.cells[{{cell:$(to),kind:"event",variant:12}}] run function {M}collapse/save_exit {{cell:$(to),from:$(from)}}',
        f'$execute if data storage {GRAPH} floor.cells[{{cell:$(to),kind:"event",variant:14}}] run function {M}collapse/save_exit {{cell:$(to),from:$(from)}}')
    put(p, "collapse/save_exit",
        f'$execute unless data storage {STATE} floor.escape[{{cell:$(cell)}}] run data modify storage {STATE} floor.escape append value {{cell:$(cell),from:$(from)}}')
    put(p, "collapse/from",
        "$scoreboard players set #mine_target sd.floor $(to)",
        *(f"execute if score @s zx.rg_room matches {a} if score #mine_target sd.floor matches {b} run return run function {M}collapse/try {edge_args(e)}"
          for e,pair in enumerate(EDGES) for a,b in (pair,pair[::-1])))
    put(p, "collapse/try",
        f"function {M}graph/edges",
        "$execute unless score #me$(edge) sd.floor matches 1 run return 0",
        "$scoreboard players set #me$(edge) sd.floor 0",
        f"$function {M}graph/seed {{cell:$(a)}}",
        f"$execute store result score #mine_linked sd.floor run function {M}graph/search {{to:$(b)}}",
        "execute unless score #mine_linked sd.floor matches 1 run return 0",
        f"$function {M}collapse/seal {{edge:$(edge),a:$(a),b:$(b),side:\"$(side)\",back:\"$(back)\"}}",
        f"function {M}collapse/refresh",
        toast("来时的巷道塌了。"))
    put(p, "collapse/seal",
        f"$data modify storage {GRAPH} floor.edges[$(edge)] set value 2b",
        f'$execute unless data storage {STATE} floor.cave_ins[{{edge:$(edge)}}] run data modify storage {STATE} floor.cave_ins append value {{edge:$(edge),a:$(a),b:$(b),side:"$(side)",back:"$(back)"}}',
        f"$function {M}collapse/paint with storage {STATE} floor.cave_ins[{{edge:$(edge)}}]")
    put(p, "collapse/paint",
        f"$function {M}gate/seal_$(side) with storage {GRAPH} floor.cells[$(a)]",
        f"$function {M}gate/seal_$(back) with storage {GRAPH} floor.cells[$(b)]",
        f"$function {M}map/seal_$(side) with storage {GRAPH} floor.cells[$(a)]")
    put(p, "collapse/reopen_all",
        f"execute unless data storage {STATE} floor.cave_ins[0] run return 0",
        f"function {M}collapse/reopen with storage {STATE} floor.cave_ins[0]",
        f"data remove storage {STATE} floor.cave_ins[0]",
        f"function {M}collapse/reopen_all")
    put(p, "collapse/reopen",
        f"$data modify storage {GRAPH} floor.edges[$(edge)] set value 1b",
        f"$function {M}gate/reopen_$(side) {{cell:$(a),target:$(b),edge:$(edge)}}",
        f"$function {M}gate/reopen_$(back) {{cell:$(b),target:$(a),edge:$(edge)}}",
        f"$function {G}gen/link_build {{a:$(a),b:$(b),axis:\"$(side)\"}}")
    put(p, "collapse/refresh",
        f"function {F}room/event/refresh_map",
        "execute as @a[tag=rgp.open,distance=0..] run function fallenroute:floor/close")
    put(p, "collapse/incident",
        *(f"execute if score @s zx.rg_room matches {cell} run return run function {M}collapse/incident/{cell}" for cell in CELLS))
    for cell in CELLS:
        put(p, f"collapse/incident/{cell}",
            *(line for i,(a,b) in enumerate(EDGES) if cell in (a,b) for line in (
                f"execute store result score #mine_edge sd.floor run data get storage {GRAPH} floor.edges[{i}]",
                f"execute if score #mine_edge sd.floor matches 1 run function {M}collapse/seal {edge_args(i)}")))
    for name, amount, cap in (("shake", 20, 68), ("blast", 8, 68)):
        put(p, "collapse/"+name,
            f"execute unless data storage {STATE} floor.risk run data modify storage {STATE} floor.risk set value 18",
            f"execute store result score #mine_risk sd.floor run data get storage {STATE} floor.risk",
            f"scoreboard players add #mine_risk sd.floor {amount}",
            f"execute if score #mine_risk sd.floor matches {cap+1}.. run scoreboard players set #mine_risk sd.floor {cap}",
            f"execute store result storage {STATE} floor.risk int 1 run scoreboard players get #mine_risk sd.floor")


def gates_and_maps(p):
    for side,(pos,_) in SIDES.items():
        put(p, f"gate/seal_{side}",
            f"$execute positioned $(x) 81 $(z) align xyz positioned {pos} run function {M}gate/rocks_{side}")
        put(p, f"gate/rocks_{side}",
            "kill @e[tag=sd.isolated_gate,distance=..0.2]",
            f"function {M}door/collapsed/{side}",
            "particle minecraft:block{block_state:cobbled_deepslate} ~.5 ~1 ~.5 .6 .7 .6 .18 30 normal",
            "playsound minecraft:block.deepslate.break block @a[distance=..18] ~ ~ ~ .8 .6")
        put(p, f"gate/reopen_{side}",
            f'$data modify storage {STATE} repair set from storage {GRAPH} floor.cells[$(cell)]',
            f'$data modify storage {STATE} repair.target set value $(target)',
            f'$data modify storage {STATE} repair.edge set value $(edge)',
            f'function {M}gate/restore_{side} with storage {STATE} repair')
        put(p, f"gate/restore_{side}",
            f"$execute positioned $(x) 81 $(z) align xyz positioned {pos} run function {F}routes/portal/build/{side} "
            "{cell:$(cell),target:$(target),edge:$(edge)}")
    # A furnished/rebuilt room still needs a visible rockfall at that portal.
    append_to(p, F+"routes/portal/build",
              f'$execute if dimension {DIM} run function {M}gate/rebuild/$(cell)')
    for cell in CELLS:
        rows=[]
        for i,(a,b) in enumerate(EDGES):
            if cell not in (a,b):
                continue
            side="east" if b-a==1 else "south"
            if b==cell:
                side=SIDES[side][1]
            rows += [f"execute store result score #mine_edge sd.floor run data get storage {GRAPH} floor.edges[{i}]",
                     f"execute if score #mine_edge sd.floor matches 2 run function {M}gate/seal_{side} with storage {GRAPH} floor.cells[{cell}]"]
        put(p, f"gate/rebuild/{cell}", *rows)
    for side, whole, middle in (("east","~14 ~ ~-2 ~23 ~ ~1","~17 ~ ~-2 ~20 ~ ~1"),
                                ("south","~-2 ~ ~14 ~1 ~ ~23","~-2 ~ ~17 ~1 ~ ~20")):
        put(p, f"map/seal_{side}",
            f"$execute positioned $(x) 319 $(z) run fill {whole} minecraft:brown_terracotta",
            f"$execute positioned $(x) 319 $(z) run fill {middle} minecraft:red_terracotta")
    for view in ("normal","compact","narrow"):
        path=f"fallenroute:floor/board/{view}"
        rows=[]
        for line in p.read(path):
            rows.append(line)
            if line.startswith("execute if score #e") and "fallenroute:panel/road" in line:
                score=line.split()[3]
                display=line.split(" run ",1)[1].replace("fallenroute:panel/road","fallenroute:panel/collapse")
                rows.append(f"execute if score {score} rgp.sys matches 2 run {display}")
        p.mc(path,*rows)


def cart(p):
    put(p, "cart/place",
        "execute if entity @e[type=minecraft:minecart,tag=sd.mine_cart,distance=..10] run return 0",
        'summon minecraft:minecart ~5.5 ~1.12 ~.5 {Tags:["sd.mine_cart","zx.rg_mob_ui"],Invulnerable:1b,CustomName:{text:"矿车"}}')
    put(p, "cart/tick",
        f"execute unless score #phase sd.floor matches 1 run return 0",
        f"execute unless data storage {RUN} {{floor:2}} run return 0",
        f"execute in {DIM} as @a[tag=sd.mine_menu,distance=0..] at @s unless function {M}cart/seated run tag @s remove sd.mine_menu",
        f"execute in {DIM} as @e[type=minecraft:minecart,tag=sd.mine_cart,distance=0..] on passengers as @s[{PLAYER},tag=!sd.mine_menu] "
        f"at @s run function {M}cart/open")
    put(p, "cart/seated",
        "execute on vehicle if entity @s[type=minecraft:minecart,tag=sd.mine_cart] run return 1",
        "return 0")
    put(p, "cart/start",
        f"execute unless entity @s[{PLAYER}] run return 0",
        f"execute unless function {M}cart/seated run return 0",
        f"execute if data storage {RUN} encounter run return 0",
        f"execute if data storage {RUN} choice_room run return 0",
        f"function {F}room/read",
        f'execute unless data storage {RUN} inspected{{kind:"mineyard"}} run return 0',
        f"function {M}graph/from_room with storage {RUN} inspected",
        *(f"function {M}graph/layer" for _ in range(5)),
        "return 1")
    put(p, "cart/open",
        "tag @s add sd.mine_menu",
        f"execute unless function {M}cart/start run return 0",
        toast("矿车 · 消耗 1 点探索。选一间五段路以内的房间。"),
        *(f"execute if score #md{cell} sd.floor matches 1..5 run function {M}cart/list/{cell}" for cell in CELLS))
    for cell in CELLS:
        coord=f"{'ABCDE'[cell%5]}{cell//5+1}"
        click=f'click_event:{{action:"run_command",command:"/trigger sd.floor_cmd set {3400+cell}"}}'
        put(p, f"cart/list/{cell}",
            f'execute if data storage {GRAPH} floor.cells[{{cell:{cell},revealed:1b}}] run return run function {M}cart/list_named '
            f'with storage {GRAPH} floor.cells[{cell}]',
            f'tellraw @s [{{text:"[{coord} · 未探索房间]",color:"yellow",{click}}},'
            f'{{text:"   距离 ",color:"gray"}},{{score:{{name:"#md{cell}",objective:"sd.floor"}},color:"gray"}}]')
    put(p, "cart/list_named",
        f'$function {M}cart/list_button {{cell:$(cell),kind:"$(kind)"}}')
    for kind,label in {
        "entry":"入口","event":"随机事件","combat":"普通战斗","elite":"精英战斗","boss":"层主","merchant":"行商",
        "blackmarket":"黑市","forge":"铸造坊","astrology":"占星室","safe":"安全角落","gamble":"赌博房",
        "rental":"租借商人","item_room":"道具房","mineyard":"矿场",
    }.items():
        put(p,"cart/names/"+kind, f'data modify storage {STATE} cart_name set value "{label}"')
    put(p,"cart/list_button",
        f'$function {M}cart/names/$(kind)',
        "$scoreboard players set #mine_cell sd.floor $(cell)",
        "scoreboard players set #mine_cart_choice sd.floor 3400",
        "scoreboard players operation #mine_cart_choice sd.floor += #mine_cell sd.floor",
        f'data modify storage {STATE} menu set value {{}}',
        f'execute store result storage {STATE} menu.choice int 1 run scoreboard players get #mine_cart_choice sd.floor',
        f'$data modify storage {STATE} menu.cell set value $(cell)',
        f'data modify storage {STATE} menu.name set from storage {STATE} cart_name',
        f'$function {M}cart/coord/$(cell)')
    for cell in CELLS:
        coord=f"{'ABCDE'[cell%5]}{cell//5+1}"
        put(p,f"cart/coord/{cell}",
            f'data modify storage {STATE} menu.coord set value "{coord}"',
            f'function {M}cart/say with storage {STATE} menu')
    put(p,"cart/say",
        '$tellraw @s [{text:"[$(coord) · $(name)]",color:"yellow",click_event:{action:"run_command",'
        'command:"/trigger sd.floor_cmd set $(choice)"}},{text:"   距离 ",color:"gray"},'
        '{score:{name:"#md$(cell)",objective:"sd.floor"},color:"gray"}]')
    put(p,"cart/route",
        f"execute unless function {M}cart/start run return 0",
        "scoreboard players operation #mine_target sd.floor = #input sd.floor",
        "scoreboard players remove #mine_target sd.floor 3400",
        f"execute store result storage {STATE} ride.cell int 1 run scoreboard players get #mine_target sd.floor",
        f"function {M}cart/select with storage {STATE} ride")
    put(p,"cart/select",
        f'$execute unless score #md$(cell) sd.floor matches 1..5 run return run {toast("矿车现在到不了那里。")}',
        f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(cell),present:1b}}] run return 0',
        f"$function {F}room/read_go {{cell:$(cell)}}",
        f"execute store result score #mine_safe sd.floor run function fallenroute:floor/can_land with storage {RUN} inspected",
        "execute unless score #mine_safe sd.floor matches 1 run return 0",
        f'$execute store result score #exit_guard fnv.math run function fallennav:exit/check {{route:"mine_cart",cell:$(cell),team:0}}',
        "execute if score #exit_guard fnv.math matches 1 run return 0",
        f"$execute store result score #mine_paid sd.floor run function {M}cart/pay {{cell:$(cell)}}",
        f'execute unless score #mine_paid sd.floor matches 1 run return run {toast("探索不足，矿车无法出发。")}',
        "ride @s dismount",
        "tag @s remove sd.mine_menu",
        "tag @s add sd.mine_bypass",
        f"$function {F}room/teleport_cell with storage {GRAPH} floor.cells[$(cell)]",
        "tag @s remove sd.mine_bypass",
        f'$execute if score @s zx.rg_room matches $(cell) run return run function {F}routes/portal/arrived',
        "return 0")
    put(p,"cart/pay",
        f'$execute unless entity @s[tag=sd.explored.$(cell)] if data storage {RUN} inspected{{kind:"combat"}} run return run function {M}cart/pay_battle',
        f'$execute unless entity @s[tag=sd.explored.$(cell)] if data storage {RUN} inspected{{kind:"elite"}} run return run function {M}cart/pay_battle',
        "tag @s add sd.mine_paying",
        f"execute store result score #mine_paid sd.floor run function {M}cart/pay_one",
        "tag @s remove sd.mine_paying",
        "execute unless score #mine_paid sd.floor matches 1 run return 0",
        "$tag @s add sd.explored.$(cell)",
        "$scoreboard players set @s sd.flow_last $(cell)",
        "return 1")
    put(p,"cart/pay_battle",
        f"execute store result score #mine_paid sd.floor run function {F}explore/enter with storage {RUN} inspected",
        "tag @a[tag=sd.explore_arriving,distance=0..] remove sd.explore_arriving",
        "return run scoreboard players get #mine_paid sd.floor")
    put(p,"cart/pay_one",
        f"execute if score @s sd.explore matches 1.. run return run function {M}cart/charge",
        f"execute as @a[{PLAYER.replace('sd.floor_death=0','sd.floor_death=0,sd.explore=1..')},tag=!sd.mine_paying,distance=0..,limit=1] "
        f"run return run function {M}cart/donate",
        "return 0")
    put(p,"cart/charge","scoreboard players remove @s sd.explore 1","return 1")
    put(p,"cart/donate",toast("你为队友支付了 1 点矿车探索。","yellow"),f"return run function {M}cart/charge")
    p.mc("fallennav:exit/resume/mine_cart",
         f"execute unless function {M}cart/start run return 0",
         f"$return run function {M}cart/select {{cell:$(cell)}}")
