"""Reward transaction for the Bent Coin."""
from dream_items import F, M, N, RUN


def stage_rewards(p, action, second):
    second("bent_coin")
    action("bent_coin",
           "execute unless score #lumen sd.floor matches 2.. run return 0",
           f"execute if score #phase sd.floor matches 3 if data storage drawlab:combat room run return run function {N}coin/battle",
           "execute unless score #phase sd.floor matches 1 run return 0",
           f"function {F}room/read",
           f'execute if data storage {RUN} inspected{{kind:"merchant"}} run return run function {N}coin/shop',
           f'execute if data storage {RUN} inspected{{kind:"astrology"}} run return run function {N}coin/astrology',
           "return 0")
    p.item("coin/roll", "scoreboard players remove #lumen sd.floor 2",
           f"execute store result score #coin {M} run random value 0..1 fallenitem:bent_coin",
           f'execute if score #coin {M} matches 1 run title @s actionbar {{text:"翻倍",color:"gold"}}',
           f'execute if score #coin {M} matches 0 run title @s actionbar {{text:"归零",color:"gray"}}')
    p.item("coin/battle",
           "execute unless score @s sd.flow_pick = #flow_pick sd.floor run return 0",
           "execute if score @s dl.done = #flow_pick sd.floor run return 0",
           "execute if score #turn dl.combat matches 1.. unless score @s dl.actor = #owner dl.combat run return 0",
           "execute if score #turn dl.combat matches 2 run return 0",
           "execute if score @s fi.coin_battle matches 1 run return 0",
           f"function {N}coin/roll",
           f"execute if score #coin {M} matches 1 run scoreboard players set @s fi.coin_battle 1",
           f"execute if score #coin {M} matches 0 run function drawlab:combat/turn/done",
           "return 1")
    p.around("drawlab:combat/turn/done", "scoreboard players operation @s dl.done",
             f"execute if score @s fi.coin_battle matches 1 run return run function {N}coin/extra_battle")
    p.item("coin/extra_battle",
           "scoreboard players set @s fi.coin_battle 0",
           "function drawlab:combat/turn/release",
           'tellraw @s {"text":"你还可以抽取一次。","color":"gold"}')
    p.item("coin/shop",
           f"execute unless data storage {RUN} merchant.stock run function {F}market/init",
           f"data modify storage fallenitem:work stock set from storage {RUN} merchant.stock",
           "execute unless data storage fallenitem:work stock[0] run return 0",
           f"function {N}coin/roll",
           "scoreboard players set @s fr.quote_time 0",
           f"function {N}coin/shop_next",
           f"function {F}shop/market with storage {RUN} inspected",
           "return 1")
    p.item("coin/shop_next",
           f"function {N}coin/shop_one with storage fallenitem:work stock[0]",
           "data remove storage fallenitem:work stock[0]",
           f"execute if data storage fallenitem:work stock[0] run function {N}coin/shop_next")
    p.item("coin/shop_one",
           f'$execute if data storage {RUN} merchant.bought[{{code:$(code)}}] run return 0',
           f'$execute if score #coin {M} matches 0 run return run data modify storage {RUN} merchant.bought append value {{code:$(code)}}',
           "$function $(signed) {refund:0}")
    p.item("coin/astrology",
           f"execute store result score #astro_floor sd.floor run data get storage {RUN} floor",
           "execute if score @s sd.astro_floor = #astro_floor sd.floor run return 0",
           "execute if score @s fi.coin_ast matches 1 run return 0",
           f"function {N}coin/roll",
           f"execute if score #coin {M} matches 1 run scoreboard players set @s fi.coin_ast 1",
           f"execute if score #coin {M} matches 0 run scoreboard players operation @s sd.astro_floor = #astro_floor sd.floor",
           "return 1")
    p.item("coin/extra_astro",
           "scoreboard players set @s fi.coin_ast 0",
           "scoreboard players set @s sd.astro_floor -1",
           "scoreboard players set #input sd.floor 20",
           f"function {F}astrology/claim",
           "scoreboard players operation @s sd.astro_floor = #astro_floor sd.floor")
    p.item("coin/shards",
           f"execute store result score #coin_bonus {M} run random value 0..1 fallenitem:coin_bonus",
           f"execute if score #coin_bonus {M} matches 1 run scoreboard players add #lumen sd.floor 1")
    stage_d6(p, action, second)


def stage_d6(p, action, second):
    second("d6")
    action("d6",
           f"execute if score #phase sd.floor matches 3 if data storage drawlab:combat room run return run function {N}reroll/battle",
           "execute unless score #phase sd.floor matches 1 run return 0",
           f"function {F}room/read",
           f'execute if data storage {RUN} inspected{{kind:"merchant"}} run return run function {N}reroll/shop',
           f'execute if data storage {RUN} inspected{{kind:"blackmarket"}} run return run function {N}reroll/black',
           "return 0")
    for key in ("merchant", "black"):
        room = "shop" if key == "merchant" else "black"
        service = "market" if key == "merchant" else "black"
        p.item(f"reroll/{room}",
               f"execute unless data storage {RUN} {key}.stock run function {F}{service}/init",
               f"data modify storage fallenitem:work discard set from storage {RUN} {key}.stock",
               "execute unless data storage fallenitem:work discard[0] run return 0",
               f"function {N}reroll/remove_list",
               "scoreboard players set @s fr.quote_time 0",
               f"function {F}{service}/init",
               f"function {F}shop/{service} with storage {RUN} inspected",
               "return 1")
    p.item("reroll/remove_list",
           f"function {N}reroll/exclude with storage fallenitem:work discard[0]",
           "data remove storage fallenitem:work discard[0]",
           f"execute if data storage fallenitem:work discard[0] run function {N}reroll/remove_list")
    p.item("reroll/exclude",
           f'$data remove storage {F}pool entries[{{id:"$(id)"}}]',
           f'$data remove storage {F}pool upgrades[{{id:"$(id)"}}]',
           f'$data remove storage {RUN} pool[{{id:"$(id)"}}]',
           f'$data remove storage {RUN} black_beta[{{id:"$(id)"}}]',
           '$data modify storage fallenitem:excluded ids append value {id:"$(id)"}')
    p.around(F + "black/init", "run market_pool set from storage sweetdream_floor:run black_beta",
             "data modify storage fallenitem:work beta_filter set from storage fallenitem:excluded ids",
             f"execute if data storage fallenitem:work beta_filter[0] run function {N}reroll/beta_filter")
    p.item("reroll/beta_filter",
           f"function {N}reroll/beta_drop with storage fallenitem:work beta_filter[0]",
           "data remove storage fallenitem:work beta_filter[0]",
           f"execute if data storage fallenitem:work beta_filter[0] run function {N}reroll/beta_filter")
    p.item("reroll/beta_drop", f'$data remove storage {RUN} black_beta[{{id:"$(id)"}}]')
    p.item("reroll/battle",
           "execute unless score #turn dl.combat matches 3 run return 0",
           "execute unless score @s dl.actor = #owner dl.combat run return 0",
           "execute unless data storage drawlab:combat result.id run return 0",
           f"execute store result score #remaining {M} run data get storage {RUN} pool",
           f"execute unless score #remaining {M} matches 2.. run return 0",
           f"function {N}reroll/exclude with storage drawlab:combat result",
           f"execute store result score #remaining {M} run data get storage {RUN} pool",
           f"scoreboard players remove #remaining {M} 1",
           f"execute store result storage {RUN} draw.max int 1 run scoreboard players get #remaining {M}",
           f"function {F}reward/random with storage {RUN} draw",
           "kill @e[tag=dl.play,distance=0..]",
           f"function drawlab:combat/draw/choose with storage {RUN} draw",
           "return 1")
    for source, values in (("normal", {4702:4202,2749:2949,2158:2458}),
                           ("elite", {3000:None,3200:3500}),
                           ("shop", {6500:6600,3000:3100,500:300})):
        function = f"{F}reward/roll_{source}"
        original = p.read(function)
        changed = []
        for line in original:
            if source == "elite":
                if "eligible.t1" in line or "sd.floor 3000" in line:
                    if "eligible.t1" in line:
                        line = line.replace("sd.floor 3000", "sd.floor 2500")
                    elif "eligible.t2" in line:
                        line = line.replace("sd.floor 3000", "sd.floor 3200")
                else:
                    line = line.replace("sd.floor 3200", "sd.floor 3500")
            else:
                for old, new in values.items():
                    line = line.replace(f"sd.floor {old}", f"sd.floor {new}")
            changed.append(line)
        p.item(f"reroll/roll_{source}", *changed)
        p.mc(function, f"execute if entity @s[tag=fi.carry.d6] run return run function {N}reroll/roll_{source}", *original)
