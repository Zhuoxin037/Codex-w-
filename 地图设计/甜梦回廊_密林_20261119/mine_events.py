"""Second-floor encounters and their room-local choices."""

import re

from dream_items import j
from mine_routes import CELLS, DIM, F, G, GRAPH, M, PLAYER, RUN, STATE, prepend, put, toast
from mine_combat import ANCHORS, CREATURES


EVENTS = {
    12: ("rockfall", "落石"),
    13: ("forked_forge", "更好……的铸造坊？"),
    14: ("gems", "“闪亮”的宝石！"),
    15: ("demolition", "爆破专家"),
}


def button(label, trigger):
    return {"text": label, "color": "gold", "click_event": {
        "action": "run_command", "command": f"/trigger sd.floor_cmd set {trigger}"}}


def options(*pairs):
    result=[]
    for label,index in pairs:
        if result:
            result.append({"text":"   "})
        result.append(button(f"[{label}]",index))
    return "tellraw @s "+j(result)


def intro(title, copy):
    return f"tellraw @s {j([{'text': title + chr(10), 'color': 'green'}, {'text': copy, 'color': 'gray'}])}"


def layouts(p):
    for variant, (name, _) in EVENTS.items():
        p.mc(G+f"shell/event_{variant}",f"function {M}site/{name}")
        p.mc(G+f"detail/event_{variant}","# 此事件的建筑和细部由 shell 一并布置。")
    for i in range(3):
        p.mc(G+f"shell/mineyard_{i}",f"function {M}site/mineyard")
        p.mc(G+f"detail/mineyard_{i}",f"execute align xyz run function {M}cart/place")
    p.mc(G+"canvas/icon_mineyard",
         "fill ~-8 ~ ~-8 ~9 ~ ~9 minecraft:brown_terracotta",
         "fill ~-6 ~ ~-1 ~7 ~ ~5 minecraft:black_terracotta",
         "fill ~-6 ~ ~ ~6 ~ ~3 minecraft:iron_block",
         "fill ~-4 ~ ~-1 ~4 ~ ~1 minecraft:cobbled_deepslate",
         "fill ~-4 ~ ~4 ~-2 ~ ~6 minecraft:gray_concrete",
         "fill ~3 ~ ~4 ~5 ~ ~6 minecraft:gray_concrete")
    p.mc(F+"room/info/mineyard",intro("矿场","坐上木栈道旁的矿车，选择五间以内的目的地。"))
    p.mc(F+"room/service/mineyard",f"function {F}room/info/mineyard")

    path=G+"gen/assign"
    p.around(path, F+"generation/optional",
             f'execute if data storage {RUN} {{floor:2}} run function {G}gen/assign_one {{kind:"mineyard"}}')
    # Preserve the original rich-floor room replacement. Only the normal event
    # picker is restricted to this non-repeating second-floor pool.
    put(p, "event/pool", f"data modify storage {RUN} unused_events set value [12,13,14,15]")


def routes(p):
    path=F+"room/info/event"
    old=p.read(path)
    i=next(i for i,row in enumerate(old) if F+"flow/record_event" in row)+1
    p.mc(path,*old[:i],*(f'execute if dimension {DIM} if data storage {RUN} inspected{{variant:{variant}}} '
        f'run return run function {M}event/{name}/show' for variant,(name,_) in EVENTS.items()),*old[i:])
    prepend(p,F+"room/service/event",
            *(f'execute if dimension {DIM} if data storage {RUN} inspected{{variant:{variant}}} '
              f'run return run function {M}event/{name}/pick with storage {RUN} inspected'
              for variant,(name,_) in EVENTS.items()))
    path=F+"run/route"
    p.around(path, F+"junction/mirror_route",
             f'execute if dimension {DIM} if score #input sd.floor matches 3400..3424 run return run function {M}cart/route',
             f'execute if dimension {DIM} if score #input sd.floor matches 3450 run return run function {M}event/escape',
             after=True)
    put(p,"event/done", f"function {F}room/event/accept")
    p.around(F+"room/arrive", F+"room/announce",
             f'execute if dimension {DIM} if data storage {RUN} inspected{{kind:"event",variant:12}} '
             f'run function {M}event/escape_hint with storage {RUN} inspected',
             f'execute if dimension {DIM} if data storage {RUN} inspected{{kind:"event",variant:14}} '
             f'run function {M}event/escape_hint with storage {RUN} inspected')
    put(p,"event/escape_hint",
        f'$execute if data storage {STATE} floor.escape[{{cell:$(cell),ready:1b}}] run '+options(("从检修梯撤离",3450)))
    put(p,"event/escape",
        f"execute unless entity @s[{PLAYER}] run return 0",
        f'execute if data storage {RUN} choice_room run return 0',
        f'execute if data storage {RUN} encounter run return 0',
        *(f'execute if score @s zx.rg_room matches {cell} if data storage {STATE} floor.escape[{{cell:{cell},ready:1b}}] '
          f'run return run function {M}event/climb with storage {STATE} floor.escape[{{cell:{cell}}}]'
          for cell in CELLS))
    put(p,"event/climb",
        f'$execute unless data storage {GRAPH} floor.cells[{{cell:$(from),visited:1b,present:1b}}] run return 0',
        f'$function {F}room/read_go {{cell:$(from)}}',
        f"execute store result score #mine_safe sd.floor run function fallenroute:floor/can_land with storage {RUN} inspected",
        "execute unless score #mine_safe sd.floor matches 1 run return 0",
        f"$execute store result score #exit_guard fnv.math run function fallennav:exit/check {{route:\"mine_ladder\",cell:$(from),team:0}}",
        "execute if score #exit_guard fnv.math matches 1 run return 0",
        f"$return run function {F}room/teleport_cell with storage {GRAPH} floor.cells[$(from)]")
    p.mc("fallennav:exit/resume/mine_ladder",f"function {M}event/escape",
         "$execute if score @s zx.rg_room matches $(cell) run return 1", "return 0")


def rockfall(p):
    n="event/rockfall/"
    put(p,n+"show",intro(EVENTS[12][1],"你头顶的石头突然松动，开始落下。"),
        options(("在原地找掩体躲避",20),("迅速跑出房间",21)))
    put(p,n+"pick",
        f"execute if score #input sd.floor matches 20 run return run function {M}{n}hide",
        f"$execute if score #input sd.floor matches 21 run return run function {M}{n}run {{cell:$(cell)}}")
    put(p,n+"hide",
        f"execute unless score @s sd.explore matches 1.. run return run {toast('需要 1 点探索。')}",
        f"function {M}event/done",
        "scoreboard players remove @s sd.explore 1",
        toast("落石砸到了你的腿。掩体里还留着东西。","gray"),
        "execute store result score #mine_roll sd.floor run random value 1..2 fallendream:rogue",
        f"execute if score #mine_roll sd.floor matches 1 run return run function {M}{n}draw",
        f"function {M}{n}supply")
    put(p,n+"draw",f'data modify storage {RUN} draw_source set value "normal"',f"function {F}reward/ask")
    supply=next(row for row in p.read(F+"room/event/supply") if row.startswith("give "))
    put(p,n+"supply",supply.replace("林地补给","矿洞补给"),
        toast("你找到了一份补给。","green"))
    put(p,n+"run",
        f"function {M}event/done",
        "scoreboard players add @s sd.explore 1",
        f"function {M}collapse/shake",
        toast("你躲开了落石。头顶的岩层变得更不稳定。探索 +1。","gray"),
        f'$execute if data storage {STATE} floor.escape[{{cell:$(cell)}}] run data modify storage {STATE} floor.escape[{{cell:$(cell)}}].ready set value 1b',
        f'$execute if data storage {STATE} floor.escape[{{cell:$(cell),ready:1b}}] run return run function {M}event/climb with storage {STATE} floor.escape[{{cell:$(cell)}}]')


def gems(p):
    n="event/gems/"
    put(p,n+"show",intro(EVENTS[14][1],"好多闪亮的宝石！我偷偷拿一点，应该没事吧？"),
        f"function {M}{n}menu with storage {RUN} inspected")
    put(p,n+"menu",
        f'$execute unless data storage {STATE} floor.gems[{{cell:$(cell)}}] run data modify storage {STATE} floor.gems append value {{cell:$(cell),chance:80}}',
        f'$execute store result score #mine_gems sd.floor run data get storage {STATE} floor.gems[{{cell:$(cell)}}].chance',
        'tellraw @s [{text:"获得梦屑的概率 ",color:"gray"},{score:{name:"#mine_gems",objective:"sd.floor"},color:"yellow"},{text:"%",color:"yellow"}]',
        options(("拿一颗宝石",20),("不拿",21)))
    put(p,n+"pick",
        f'$execute if score #input sd.floor matches 20 if data storage {STATE} floor.gems[{{cell:$(cell)}}] '
        f'run return run function {M}{n}roll with storage {STATE} floor.gems[{{cell:$(cell)}}]',
        f"execute if score #input sd.floor matches 21 run return run function {M}{n}leave")
    put(p,n+"leave",toast("在这种地方，还是管好自己吧。","gray"),f"function {M}event/done")
    put(p,n+"roll",
        "execute store result score #mine_roll sd.floor run random value 1..100 fallendream:rogue",
        f"$execute if score #mine_roll sd.floor matches ..$(chance) run return run function {M}{n}gain {{cell:$(cell),chance:$(chance)}}",
        f"$function {M}{n}fail {{cell:$(cell)}}")
    put(p,n+"gain",
        "scoreboard players add #lumen sd.floor 1",
        "$scoreboard players set #mine_gems sd.floor $(chance)",
        "scoreboard players remove #mine_gems sd.floor 20",
        f'$execute store result storage {STATE} floor.gems[{{cell:$(cell)}}].chance int 1 run scoreboard players get #mine_gems sd.floor',
        toast("你拿到了一颗宝石。梦屑 +1。","green"),
        f"$function {M}{n}menu {{cell:$(cell)}}")
    put(p,n+"fail",
        f"function {M}event/done",
        f"function {M}collapse/incident",
        f"function {M}collapse/refresh",
        toast("这里好像要塌下来了！四周的巷道都堵住了。"),
        f'$execute unless data storage {STATE} floor.escape[{{cell:$(cell)}}] run data modify storage {STATE} floor.escape append value {{cell:$(cell),from:10}}',
        f'$data modify storage {STATE} floor.escape[{{cell:$(cell)}}].ready set value 1b',
        f"$function {M}event/escape_hint {{cell:$(cell)}}")


def demolition(p):
    n="event/demolition/"
    put(p,n+"show",intro(EVENTS[15][1],"“嘿朋友。你是不是对那些倒塌的落石非——常——烦恼？只要你给我一点好处，我就帮你把那些全部炸掉！”"),
        options(("真的吗？拜托你了！ · 1 梦屑",20),("暂时不需要",21)))
    put(p,n+"pick",
        f"execute if score #input sd.floor matches 21 run return run function {M}event/done",
        "execute unless score #input sd.floor matches 20 run return 0",
        f"execute unless score #lumen sd.floor matches 1.. run return run {toast('需要 1 梦屑。')}",
        f"execute unless data storage {STATE} floor.cave_ins[0] run return run {toast('现在没有需要炸开的落石。','gray')}",
        "scoreboard players remove #lumen sd.floor 1",
        f"function {M}collapse/reopen_all",
        f"data modify storage {STATE} floor.escape[{{ready:1b}}].ready set value 0b",
        f"function {M}collapse/blast",
        f"function {M}collapse/refresh",
        "playsound minecraft:entity.generic.explode block @a[distance=..24] ~ ~ ~ 1 .65",
        toast("一声巨响之后，倒塌的路都通了。岩层也松动了一些。","gray"),
        f"function {M}event/done")


def forge(p):
    n="event/forked_forge/"
    put(p,n+"show",
        f'execute if data storage {STATE} floor.forges[{{waiting:1b}}] run return run function {M}{n}wait',
        intro(EVENTS[13][1],"招牌上写着「童叟无欺」。这里看起来和铸造坊差不多，价钱还便宜一点。"),
        options(("相信这个铸造坊 · 3 梦屑",20),("感觉是骗人的",21)))
    put(p,n+"wait",toast("老板让你等等。半个钟头过去了，柜台后还是没动静。","gray"),
        options(("给我滚出来！",20),("这次就算了……",21)))
    put(p,n+"pick",
        f"execute if score #input sd.floor matches 21 run return run function {M}event/done",
        "execute unless score #input sd.floor matches 20 run return 0",
        f'$execute if data storage {STATE} floor.forges[{{cell:$(cell),waiting:1b}}] run return run function {M}{n}fight',
        f"execute unless score #lumen sd.floor matches 3.. run return run {toast('需要 3 梦屑。')}",
        f"function {M}{n}pool",
        f"execute unless data storage {RUN} forge_pool[0] run return run {toast('身上需要一条可提升的升级。')}",
        "scoreboard players remove #lumen sd.floor 3",
        "execute store result score #mine_roll sd.floor run random value 1..100 fallendream:rogue",
        f"execute if score #mine_roll sd.floor matches ..40 run return run function {M}{n}win",
        f'$data modify storage {STATE} floor.forges append value {{cell:$(cell),waiting:1b}}',
        f"function {M}{n}wait")
    pairs=re.findall(r'up:\["([^"]+)"\].*?value \{id:"([^"]+)"\}',"\n".join(p.read(F+"forge/promote")))
    assert pairs, "missing forge upgrade table"
    put(p,n+"pool",f"data modify storage {RUN} forge_pool set value []",
        *(f'function {M}{n}candidate {{base:"{base}",next:"{next_}"}}' for base,next_ in pairs))
    put(p,n+"candidate",
        "scoreboard players set #mine_upgrade sd.floor 0",
        *(f'$execute if items entity @s {slot} *[minecraft:custom_data~{{up:["$(base)"]}}] run scoreboard players set #mine_upgrade sd.floor 1'
          for slot in ("hotbar.*","inventory.*","armor.*","weapon.offhand")),
        f'$execute if score #mine_upgrade sd.floor matches 1 run data modify storage {RUN} forge_pool append value {{id:"$(next)"}}')
    put(p,n+"win",
        f"function {F}forge/sample",
        f"function {F}forge/give with storage {RUN} forge_choice",
        toast("这里果然童叟无欺。你拿到了一份提升版升级。","green"),
        f"function {M}event/done")
    put(p,n+"fight",
        "execute if function fallenfeedback:armor/team run return 0",
        f"function {F}combat/count_weapons",
        f"execute if score #weapons sd.floor matches 4.. run return run {toast('开战最多带三把武器。')}",
        f"function {M}event/done",
        f'data modify storage {RUN} current.kind set value "elite"',
        f"data modify storage {RUN} current.mine_forge set value 1b",
        f"function {F}combat/begin")
    path="fallenmine_mob:encounter/spawn"
    rows=p.read(path)
    p.mc(path,rows[0],
         f"execute if data storage {RUN} current{{mine_forge:1b}} run return run function {M}{n}encounter",*rows[1:])
    put(p,n+"encounter",
        "execute store result score #mine_roll sd.floor run random value 1..2 fallendream:rogue",
        f"execute if score #mine_roll sd.floor matches 1 run return run function {M}{n}team_1",
        f"function {M}{n}team_2")
    teams=(("lava","thrower","caged","archer","wall","bog","stone"),
           ("thrower","thrower","caged","archer","archer","wall","stone"))
    for i,team in enumerate(teams,1):
        points=sum(CREATURES[kind][0] for kind in team)
        places=iter((*ANCHORS,(0,-5)))
        spawn=[]
        for kind in team:
            if kind in ("lava","wall"):
                spawn.append(f"function fallenmine_mob:spawn/{kind}")
            else:
                x,z=next(places)
                spawn.append(f'execute positioned ~{x} ~ ~{z} run function fallenmine_mob:spawn/ground {{kind:"{kind}"}}')
        put(p,n+f"team_{i}",
            f"scoreboard players set #mob_budget sd.floor {points}",
            f"data modify storage {RUN} encounter_team set value {j(team)}",*spawn)


def stage(p):
    layouts(p)
    routes(p)
    rockfall(p)
    gems(p)
    demolition(p)
    forge(p)
