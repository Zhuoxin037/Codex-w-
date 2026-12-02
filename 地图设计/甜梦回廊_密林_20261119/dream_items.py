"""Build the hotbar item pack against the active room and tarot overlays."""
from pathlib import Path
import argparse
import json

from floor_route_map import DIMS
from migrate_world_resources import WORLD
from tarot_floor import Overlay


PACK = "zzzzzzzzz_fallendream_items"
N = "fallenitem:"
F = "sweetdream_floor:"
M = "fi.math"
RUN = f"{F}run"
KEY = "minecraft:paper[minecraft:custom_data~{fi_item:1b}]"
ACTIVE = "tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,scores={sd.floor_death=0}"
PARTY = f"@a[{ACTIVE},distance=0..]"
DEFS = (
    # id, name, tier, charge limit, vanilla item model, passive and active tooltip
    ("free_heart", "自由之心", 3, 3, "heart_of_the_sea", "每秒对 4 格内被控制的生物造成 5 点真实伤害。", "对 4 格内的生物施加一次持续 2 秒的随机控制。"),
    ("tarot_box", "塔罗盒", 3, 2, "ender_chest", "首次进入新房间时，切换当前塔罗牌。", "立即切换塔罗牌。"),
    ("binding_doll", "束缚玩偶", 2, 1, "armor_stand", "生物被控制时，对其造成相当于自身基础攻击力的伤害。", "使准星处的生物浮空 1 秒。"),
    ("paper_man", "纸扎人", 4, 5, "paper", "造成伤害时，额外造成该伤害 30% 的真实伤害。近战需满蓄力。", "本房间内，额外伤害提高至 80%。"),
    ("leech_blood", "汲取者之血", 4, 2, "red_dye", "造成伤害时，恢复相当于该伤害 10% 的生命。近战需满蓄力。", "对 4 格内生物造成基础攻击力的伤害，这一击的吸血提高至 100%。"),
    ("amber_tear", "琥珀泪", 4, 1, "honeycomb", "无琥珀壁时每 5 秒生成一层。持有琥珀壁时，一次失去至少 3 点生命会消耗它，冰冻 3 格内生物 2 秒并恢复 2% 魔力。", "立即获得琥珀壁。"),
    ("pure", "“至纯”", 5, 4, "nether_star", "魔力上限、基础攻击力、最大生命值、移速和攻速提高 30%。", "对本房间内生物造成最大魔力值 ×0.2 + 基础攻击力 ×10 + 最大生命值的伤害。"),
    ("mana_case", "魔力匣", 1, 3, "amethyst_shard", "每次使用技能储存 10 魔力，最多 500。", "清空储量并恢复等量魔力。"),
    ("cat", "猫", 2, 2, "salmon", "猫会间歇嘲讽 1 秒。", "使猫在原地持续嘲讽 5 秒。"),
    ("bread", "干面包", 1, 1, "bread", "战斗中每 20 秒恢复 2 点生命。", "本房间内，下三次治疗的间隔缩短至 10 秒。"),
    ("royal_assets", "王国资产", 4, 1, "gold_block", "", "在本房间击杀第 5 只生物时可用，胜利后额外获得 3 梦屑。"),
    ("spender", "挥金", 1, 1, "gold_nugget", "进入战斗房间时扣除 2 梦屑。之后满蓄力近战命中可射出金币并击退 1 格，间隔 3 秒。", "扣除 3 梦屑。当前房间内，金币额外造成基础攻击力 ×支出后梦屑数的伤害。"),
    ("battery", "蓄电池", 3, 6, "lightning_rod", "武器冷却结束后可额外储备最多一半原冷却时长。", "触发快捷栏中蓄电池前一位武器的主动技能。"),
    ("shovel", "铁铲", 1, 1, "iron_shovel", "基础攻击力提高 5%。", "在此处挖洞。同层最多两个洞，可以在两个洞之间往返。离开战斗会重置该房间。"),
    ("roller", "碾轮", 2, 3, "minecart", "实际损失生命时，恢复 0.5% 魔力。", "对自己造成 5 次 1 点真实伤害。"),
    ("bone_growth", "骨质增生", 2, 3, "bone", "基础攻击力增加时，魔力上限等量增加。", "该道具额外提供的魔力上限变为五倍，持续 30 秒。"),
    ("banner", "战旗", 1, 2, "red_banner", "战旗在虚弱、缓慢和浮空三种效果之间变化。", "立起半径 5 格、持续 12 秒的旗帜。每 3 秒施加 1 秒效果，同一生物每多触发一次，等级提高一级。"),
    ("mire", "泥沼", 1, 4, "mud", "", "使 3 格内生物获得 8 秒缓慢Ⅱ。"),
    ("chime", "风铃", 1, 2, "bell", "移速提高 5%。", "本房间内获得迅捷Ⅲ。"),
    ("golem", "魔像", 3, 8, "carved_pumpkin", "技能耗魔提高 30%，冷却时间缩短 30%。", "战斗中结束所有技能冷却。本房间内之后使用技能会额外扣除当前 20% 魔力。"),
    ("bent_coin", "被掰弯的硬币", 3, 4, "sunflower", "战后梦屑奖励有 50% 概率增加 1。", "支付 2 梦屑，尝试翻倍当前奖励或商品。失败时清除该奖励或商品。"),
    ("broom", "魔女的扫帚", 3, 1, "bamboo", "移速提高 12%，魔力上限提高 8%。", "向前冲刺直到撞墙，对沿途生物造成最大魔力值 ×0.08 的伤害。"),
    ("shield", "不退者之盾", 3, 3, "shield", "击退抗性增加 99。", "解除负面效果并恢复 20% 最大生命值。"),
    ("plated", "覆甲", 2, 3, "iron_chestplate", "护甲与护甲韧性各增加 1。", "该被动在本房间内翻倍。"),
    ("assassinate", "刺杀", 4, 1, "iron_sword", "从生物背后以满蓄力近战命中时，伤害提高 30%。", "突刺到准星处生物的背后。"),
    ("abyss", "无底洞", 2, 12, "hopper", "进入战斗房间时召唤一只追踪血量最高敌人的蝗虫，造成基础攻击力 ×2 的伤害。", "消耗所有充能，召唤等量蝗虫。"),
    ("void", "“虚空”", 4, 4, "ender_eye", "", "吸取本房间的全部道具，获得其被动效果与主动效果。"),
    ("crystal_ball", "水晶球", 3, 0, "end_crystal", "记录最近三次法杖普攻的伤害与被动效果。", "发射已记录的法球。冷却 12 秒，战斗胜利也会刷新。"),
    ("false_moon", "虚假之月", 3, 2, "clock", "记录的塔罗牌效果持续生效。", "记录当前塔罗。再次使用将它设为当前塔罗并清空记录。"),
    ("d6", "D6", 4, 6, "quartz_block", "略微提高抽到精器与异器的概率。", "刷新本房间的全部商品或奖励装备，排除本次被换掉的装备。"),
    ("d4", "D4", 2, 4, "bone_block", "", "刷新自身全部装备和天赋。"),
    ("piggy_bank", "存钱罐", 1, 4, "flower_pot", "每有 3 梦屑，魔力上限、基础攻击力和最大生命值提高 1%。", "获得 1 梦屑。"),
)
TIERS = (None, ("常器", "white"), ("异器", "gray"), ("精器", "aqua"), ("秘器", "gold"), ("禁器", "dark_red"))


def j(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


class ItemOverlay(Overlay):
    def __init__(self, output, source):
        self.root = output
        self.source = source
        self.packs = sorted((p for p in source.iterdir() if p.is_dir() and p.name != PACK), reverse=True)

    def item(self, function, *rows):
        self.mc(N + function, *rows)

    def advancement(self, name, trigger, conditions, reward):
        self.asset(f"data/fallenitem/advancement/{name}.json", j({
            "criteria": {"action": {"trigger": "minecraft:" + trigger, "conditions": conditions}},
            "rewards": {"function": N + reward},
        }))


def inventory(p, effects):
    p.advancement("use", "using_item", {"item": {"items": "minecraft:paper", "predicates": {
        "minecraft:custom_data": "{fi_item:1b}"} }}, "use/event")
    p.advancement("pedestal", "player_interacted_with_entity", {"entity": {
        "type": "minecraft:interaction", "nbt": '{Tags:["fi.button"]}'}}, "pedestal/interact")
    p.item("scan",
           "scoreboard players set @s fi.first 0", "scoreboard players set @s fi.second 0",
           "scoreboard players set @s fi.first_slot -1",
           f"execute unless items entity @s hotbar.* {KEY} run return 0",
           *(f'execute if items entity @s hotbar.{i} {KEY} run function {N}scan/slot {{slot:{i}}}'
             for i in range(9)))
    p.item("scan/slot",
           f"execute if score @s fi.first matches 1.. unless entity @s[tag=sd.astro.item_belt] run return 0",
           "execute if score @s fi.second matches 1.. run return 0",
           '$execute store result score @s fi.scan run data get entity @s Inventory[{Slot:$(slot)b}].components."minecraft:custom_data".fi_serial',
           "execute unless score @s fi.scan matches 1.. run return 0",
           f'$execute if score @s fi.first matches 0 run return run function {N}scan/first {{slot:$(slot)}}',
           "scoreboard players operation @s fi.second = @s fi.scan")
    p.item("scan/first",
           "scoreboard players operation @s fi.first = @s fi.scan",
           "$scoreboard players set @s fi.first_slot $(slot)")
    p.item("use/event",
           "advancement revoke @s only fallenitem:use",
           f"execute unless entity @s[{ACTIVE}] run return 0",
           "scoreboard players add @s fi.hold 0",
           "scoreboard players operation #previous fi.math = @s fi.hold",
           "scoreboard players operation @s fi.hold = #now manacore.meta",
           "scoreboard players add #previous fi.math 1",
           "execute if score #previous fi.math >= @s fi.hold run return 0",
           "execute store result score @s fi.pick run data get entity @s SelectedItem.components.\"minecraft:custom_data\".fi_serial",
           f"function {N}scan",
           f"execute if score @s fi.pick = @s fi.first run return run function {N}use/prepare",
           f"execute if score @s fi.pick = @s fi.second if score @s fi.pick matches 1.. run function {N}use/prepare")
    p.item("use/prepare",
           "execute unless score @s fi.pick matches 1.. run return 0",
           "execute store result storage fallenitem:work selected.id int 1 run scoreboard players get @s fi.pick",
           f"function {N}use/load with storage fallenitem:work selected")
    p.item("use/load",
           '$data modify storage fallenitem:work work_item set from storage fallenitem:items i$(id)',
           f"execute if data storage fallenitem:work work_item.type run function {N}use/dispatch with storage fallenitem:work work_item")
    p.item("use/dispatch",
           '$execute store result score #charge fi.math run scoreboard players get #i$(id) fi.charge',
           'execute store result score #cap fi.math run data get storage fallenitem:work work_item.cap',
           'execute if data storage fallenitem:work work_item{type:"abyss"} run scoreboard players set #cap fi.math 1',
           f'execute unless score #charge fi.math >= #cap fi.math run return run function {N}use/wait',
           f'$execute unless function {N}effect/$(type)/active run return 0',
           '$scoreboard players set #i$(id) fi.charge 0',
           'playsound minecraft:block.amethyst_block.chime master @s ~ ~ ~ 0.65 1.25',
           "return 1")
    p.item("use/wait", 'title @s actionbar [{"text":"充能 ","color":"gray"},{"score":{"name":"#charge","objective":"fi.math"}},{"text":"/"},{"score":{"name":"#cap","objective":"fi.math"}}]')
    p.item("win",
           f"function {N}scan",
           f"execute if score @s fi.first matches 1.. store result storage fallenitem:work selected.id int 1 run scoreboard players get @s fi.first",
           f"execute if score @s fi.first matches 1.. run function {N}charge with storage fallenitem:work selected",
           f"execute if score @s fi.second matches 1.. store result storage fallenitem:work selected.id int 1 run scoreboard players get @s fi.second",
           f"execute if score @s fi.second matches 1.. run function {N}charge with storage fallenitem:work selected")
    p.item("charge",
           '$execute store result score #cap fi.math run data get storage fallenitem:items i$(id).cap',
           '$execute if data storage fallenitem:items i$(id){type:"crystal_ball"} run scoreboard players set #i$(id) fi.ready 0',
           "$execute if score #i$(id) fi.charge < #cap fi.math run scoreboard players add #i$(id) fi.charge 1")
    p.item("dispatch/second",
           f"function {N}scan",
           f"execute if score @s fi.first matches 1.. store result storage fallenitem:work selected.id int 1 run scoreboard players get @s fi.first",
           f"execute if score @s fi.first matches 1.. run function {N}passive/second with storage fallenitem:work selected",
           f"execute if score @s fi.second matches 1.. store result storage fallenitem:work selected.id int 1 run scoreboard players get @s fi.second",
           f"execute if score @s fi.second matches 1.. run function {N}passive/second with storage fallenitem:work selected")
    p.item("passive/second",
           '$data modify storage fallenitem:work work_item set from storage fallenitem:items i$(id)',
           *(f'execute if data storage fallenitem:work work_item{{type:"{key}"}} run function {N}effect/{key}/second with storage fallenitem:work work_item'
             for key in sorted(effects["passive"])))


def pedestal(p, playable):
    p.item("pedestal/random",
           f"execute store result score #roll {M} run random value 1..{len(playable)} fallenitem:pedestal",
           f"return run function {N}pedestal/pick")
    p.item("pedestal/pick",
           *(f"execute if score #roll {M} matches {i} run return run function {N}pedestal/create_{key}"
             for i, key in enumerate(playable, 1)))
    for key, title, tier, cap, model, passive, active in DEFS:
        if key not in playable:
            continue
        label, color = TIERS[tier]
        p.item("pedestal/create_" + key,
               f"scoreboard players add #serial {M} 1",
               f'execute store result storage fallenitem:work fresh.id int 1 run scoreboard players get #serial {M}',
               f"function {N}pedestal/register_{key} with storage fallenitem:work fresh")
        data = dict(type=key, cap=cap, title=title, color=color, model=model, tier=label, passive=passive, active=active)
        p.item("pedestal/register_" + key,
               f'$data modify storage fallenitem:items i$(id) set value {j(data)}',
               '$data modify storage fallenitem:items i$(id).id set value $(id)',
               f"$scoreboard players set #i$(id) fi.charge {1 if key == 'abyss' else cap}",
               f"function {N}pedestal/spawn with storage fallenitem:work fresh")
        components = {
            "minecraft:item_name": {"text": title, "color": color, "italic": False},
            "minecraft:item_model": f"minecraft:{model}",
            "minecraft:lore": [{"text": label + " · 道具", "color": color, "italic": False}] +
            ([{"text": passive, "color": "gray", "italic": False}] if passive else []) +
            [{"text": active, "color": "white", "italic": False},
             {"text": ("冷却 12 秒 · 右键释放" if key == "crystal_ball" else
                       "充能 1–12 · 右键释放" if key == "abyss" else f"充能 {cap} · 右键释放"),
              "color": "gray", "italic": False}],
        }
        args = ",".join(f"{k}={j(v)}" for k, v in components.items())
        p.item("pedestal/equip_" + key,
               f'$return run item replace entity @s hotbar.$(slot) with minecraft:paper[{args},'
               f'minecraft:custom_data={{fi_item:1b,fi_type:"{key}",fi_serial:$(id)}},minecraft:max_stack_size=1,'
               'minecraft:consumable={consume_seconds:3600,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:false}]')
    p.item("pedestal/spawn",
           "scoreboard players set #stand_room fi.math -1",
           "execute if entity @s[type=minecraft:player] run scoreboard players operation #stand_room fi.math = @s zx.rg_room",
           "execute if entity @s[type=minecraft:item] run scoreboard players operation #stand_room fi.math = @p[tag=sd.floor_run,distance=..64] zx.rg_room",
           'summon minecraft:block_display ~-0.35 ~ ~-0.35 {Tags:["fi.stand"],block_state:{Name:"minecraft:polished_deepslate"},transformation:{translation:[0f,0f,0f],scale:[0.7f,0.37f,0.7f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
           f"execute summon minecraft:interaction run function {N}pedestal/bind with storage fallenitem:work fresh",
           "return 1")
    p.item("pedestal/bind",
           'data merge entity @s {width:0.95f,height:1.45f,response:1b,Tags:["fi.stand","fi.button"]}',
           "scoreboard players operation @s fi.room = #stand_room fi.math",
           "$scoreboard players set @s fi.instance $(id)",
           f"function {N}pedestal/render with storage fallenitem:work fresh")
    p.item("pedestal/render",
           "kill @e[type=minecraft:item_display,tag=fi.icon,distance=..0.01]",
           "kill @e[type=minecraft:text_display,tag=fi.label,distance=..0.01]",
           '$data modify storage fallenitem:work display set from storage fallenitem:items i$(id)',
           f"function {N}pedestal/render_item with storage fallenitem:work display")
    p.item("pedestal/render_item",
           '$summon minecraft:item_display ~ ~ ~ {Tags:["fi.stand","fi.icon"],billboard:"center",brightness:{block:15,sky:15},item:{id:"minecraft:$(model)",count:1},transformation:{translation:[0f,0.73f,0f],scale:[0.44f,0.44f,0.44f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
           '$summon minecraft:text_display ~ ~ ~ {Tags:["fi.stand","fi.label"],billboard:"center",background:0,transformation:{translation:[0f,1.16f,0f],scale:[0.7f,0.7f,0.7f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]},text:[{text:"$(title)",color:"$(color)"},{text:"\\n$(tier)",color:"gray"}]}')
    p.asset("data/fallenitem/predicate/sneaking.json", j({
        "condition": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_sneaking": True}}
    }))
    p.item("pedestal/preview",
           "execute store result storage fallenitem:work aimed.id int 1 run scoreboard players get @e[tag=fi.chosen,distance=..5,limit=1] fi.instance",
           f"function {N}pedestal/preview_item with storage fallenitem:work aimed",
           "return 1")
    p.item("pedestal/preview_item",
           '$data modify storage fallenitem:work description set from storage fallenitem:items i$(id)',
           'tellraw @s [{"nbt":"description.title","storage":"fallenitem:work","color":"aqua"},{"text":"  "},{"nbt":"description.tier","storage":"fallenitem:work","color":"gray"}]',
           'execute unless data storage fallenitem:work description{passive:""} run tellraw @s {"nbt":"description.passive","storage":"fallenitem:work","color":"gray"}',
           'tellraw @s {"nbt":"description.active","storage":"fallenitem:work","color":"white"}')
    p.item("pedestal/interact",
           "advancement revoke @s only fallenitem:pedestal",
           f"execute unless entity @s[{ACTIVE}] run return 0",
           "data modify storage fallenitem:work click.uuid set from entity @s UUID",
           f"function {N}pedestal/find with storage fallenitem:work click")
    p.item("pedestal/find",
           '$tag @e[type=minecraft:interaction,tag=fi.button,distance=..5,sort=nearest,limit=1,nbt={interaction:{player:$(uuid)}}] add fi.chosen',
           f"execute if entity @e[tag=fi.chosen,distance=..5,limit=1] run function {N}pedestal/trade",
           "data remove entity @e[tag=fi.chosen,distance=..5,limit=1] interaction",
           "tag @e[tag=fi.chosen,distance=..5] remove fi.chosen")
    p.item("pedestal/poll",
           "data modify storage fallenitem:work click.uuid set from entity @s interaction.player",
           "tag @s add fi.chosen",
           f"function {N}pedestal/poll_actor with storage fallenitem:work click",
           "data remove entity @s interaction",
           "tag @s remove fi.chosen")
    p.item("pedestal/poll_actor",
           f'$execute as @a[{ACTIVE},distance=..5,nbt={{UUID:$(uuid)}},limit=1] at @s run function {N}pedestal/trade')
    p.item("pedestal/trade",
           f"execute if score @e[tag=fi.chosen,distance=..5,limit=1] fi.instance matches 0 run return run function {N}pedestal/deposit",
           f"execute if entity @e[tag=fi.chosen,tag=fi.fixed,distance=..5,limit=1] if predicate fallenitem:sneaking run return run function {N}pedestal/preview",
           f"function {N}scan",
           f"execute store result score #carried {M} run clear @s {KEY} 0",
           "scoreboard players set #capacity fi.math 1",
           "execute if entity @s[tag=sd.astro.item_belt] run scoreboard players set #capacity fi.math 2",
           "scoreboard players set #slot fi.math -1",
           "scoreboard players set #out fi.math 0",
           *(f"execute if score #carried {M} < #capacity {M} unless items entity @s hotbar.{i} * run scoreboard players set #slot {M} {i}" for i in reversed(range(7))),
           "execute if score #carried fi.math >= #capacity fi.math run scoreboard players operation #slot fi.math = @s fi.first_slot",
           "execute if score #carried fi.math >= #capacity fi.math run scoreboard players operation #out fi.math = @s fi.first",
           'execute if score #slot fi.math matches ..-1 run return run title @s actionbar {"text":"快捷栏需要空位，或放回要交换的道具","color":"gray"}',
           "execute store result storage fallenitem:work trade.id int 1 run scoreboard players get @e[tag=fi.chosen,distance=..5,limit=1] fi.instance",
           "execute store result storage fallenitem:work trade.slot int 1 run scoreboard players get #slot fi.math",
           f"execute store result score #equipped {M} run function {N}pedestal/equip with storage fallenitem:work trade",
           f"execute unless score #equipped {M} matches 1.. run return 0",
           "execute if score #out fi.math matches 1.. run scoreboard players operation @e[tag=fi.chosen,distance=..5,limit=1] fi.instance = #out fi.math",
           "execute if score #out fi.math matches 1.. store result storage fallenitem:work fresh.id int 1 run scoreboard players get #out fi.math",
           f"execute if score #out {M} matches 1.. at @e[tag=fi.chosen,distance=..5,limit=1] run function {N}pedestal/render with storage fallenitem:work fresh",
           f"execute if score #out {M} matches 0 as @e[tag=fi.chosen,tag=fi.fixed,distance=..5,limit=1] at @s run return run function {N}pedestal/empty",
           "execute if score #out fi.math matches 0 at @e[tag=fi.chosen,distance=..5,limit=1] run kill @e[tag=fi.stand,distance=..0.55]",
           "return 1")
    p.item("pedestal/empty",
           "scoreboard players set @s fi.instance 0",
           "kill @e[type=minecraft:item_display,tag=fi.icon,distance=..0.01]",
           "kill @e[type=minecraft:text_display,tag=fi.label,distance=..0.01]",
           "return 1")
    p.item("pedestal/deposit",
           "execute unless entity @e[tag=fi.chosen,tag=fi.fixed,distance=..5,limit=1] run return 0",
           f'execute unless items entity @s weapon.mainhand {KEY} run return run title @s actionbar {j({"text":"手持道具右键放入","color":"gray"})}',
           'execute store result score #returned fi.math run data get entity @s SelectedItem.components."minecraft:custom_data".fi_serial',
           "execute unless score #returned fi.math matches 1.. run return 0",
           "execute store result storage fallenitem:work fresh.id int 1 run scoreboard players get #returned fi.math",
           "item replace entity @s weapon.mainhand with minecraft:air",
           "scoreboard players operation @e[tag=fi.chosen,tag=fi.fixed,distance=..5,limit=1] fi.instance = #returned fi.math",
           f"execute at @e[tag=fi.chosen,tag=fi.fixed,distance=..5,limit=1] run function {N}pedestal/render with storage fallenitem:work fresh",
           "return 1")
    p.item("pedestal/equip",
           '$data modify storage fallenitem:work trade.id set value $(id)',
           '$data modify storage fallenitem:work trade.slot set value $(slot)',
           '$data modify storage fallenitem:work trade.type set from storage fallenitem:items i$(id).type',
           f"return run function {N}pedestal/equip_call with storage fallenitem:work trade")
    p.item("pedestal/equip_call", f"$return run function {N}pedestal/equip_$(type) with storage fallenitem:work trade")
    p.item("pedestal/drop",
           'execute store result storage fallenitem:work fresh.id int 1 run data get entity @s Item.components."minecraft:custom_data".fi_serial',
           f"execute if entity @a[{ACTIVE},distance=..16] run function {N}pedestal/spawn with storage fallenitem:work fresh",
           "kill @s")


def lifecycle(p, passive):
    p.item("load", *(f"scoreboard objectives add {objective} dummy" for objective in
                     (M, "fi.instance", "fi.charge", "fi.scan", "fi.pick", "fi.first", "fi.second", "fi.first_slot",
                      "fi.hold", "fi.room", "fi.run", "fi.roll", "fi.rush", "fi.haste", "fi.armor", "fi.wait", "fi.mana",
                      "fi.bread", "fi.paper", "fi.wall", "fi.wall_tick", "fi.roll_gap", "fi.kills", "fi.mp_bonus",
                      "fi.atk_bonus", "fi.hp_bonus", "fi.heal_frac", "fi.flag_time", "fi.flag_kind", "fi.ask", "fi.watch",
                      "fi.atk_base", "fi.bone_until", "fi.spender_dmg", "fi.spender_on", "fi.spender_until",
                      "fi.locusts", "fi.cat_id", "fi.cat_hold", "fi.cat_wait", "fi.taunt_time",
                      "fi.ready", "fi.golem_drain", "fi.cast_tick", "fi.coin_battle", "fi.coin_ast",
                      "fi.battery_equip", "fi.battery_cast", "fi.mana_serial", "fi.crystal_id", "fi.taunt_reset")),
           f"scoreboard players add #serial {M} 0",
           f"scoreboard players set #second {M} 0",
           *(f"scoreboard players set #{key} {M} {value}" for key, value in
             (("three", 3), ("five", 5), ("seven", 7), ("eight", 8), ("ten", 10), ("hundred", 100),
              ("thousand", 1000), ("five_milli", 5000))),
           f"function {N}moon/load")
    p.item("tick",
           f"scoreboard players add #second {M} 1",
           f"execute if score #second {M} matches 20.. run function {N}second",
           f"function {N}moon/tick",
           f"execute as @a[{ACTIVE}] if score @s fi.roll matches 1.. at @s run function {N}effect/roller/tick",
           f"execute as @a[{ACTIVE}] if score @s fi.rush matches 1.. at @s run function {N}effect/broom/tick",
           *(f'execute as @a[{ACTIVE}] at @s as @e[type=minecraft:interaction,tag={tag},distance=..5,nbt={{interaction:{{}}}}] at @s run function {N}{route}/poll'
             for tag, route in (("fi.button", "pedestal"), ("fi.burrow_button", "burrow"))),
           *(f"execute in {dim} as @e[tag=sd.floor_enemy,distance=0..,scores={{fi.taunt_time=0..}}] at @s run function {N}effect/cat/enemy_tick" for dim in DIMS),
           *(f"execute in {dim} as @e[tag=sd.floor_enemy,distance=0..,scores={{fi.taunt_reset=0..}}] unless score @s fi.taunt_time matches 0.. at @s run function {N}effect/cat/enemy_tick" for dim in DIMS),
           *(f'''execute in {dim} as @e[type=minecraft:item,distance=0..,nbt={{Item:{{components:{{"minecraft:custom_data":{{fi_item:1b}}}}}}}}] at @s run function {N}pedestal/drop''' for dim in DIMS),
           f"execute as @a[tag=fi.passive,tag=!sd.floor_run] at @s run function {N}cleanup")
    p.item("second",
           f"scoreboard players set #second {M} 0",
           f"function {N}moon/sweep",
           f"execute as @a[{ACTIVE}] at @s run function {N}room/second",
           f"function {N}moon/tidy",
           f"execute as @a[{ACTIVE}] if score #phase sd.floor matches 2 at @s run function {N}owed",
           *(f"execute in {dim} if entity @a[{ACTIVE},tag=fi.carry.binding_doll,distance=0..] if score #phase sd.floor matches 2 run function {N}control/tick" for dim in DIMS),
           *(f"execute in {dim} as @e[tag=fi.flag,distance=0..] at @s run function {N}effect/banner/second" for dim in DIMS))
    p.item("cleanup",
           "tag @s remove fi.passive",
           *(f"tag @s remove fi.carry.{key}" for key in sorted(passive)),
           "scoreboard players reset @s fi.room",
           *(f"scoreboard players reset @s {o}" for o in
             ("fi.haste", "fi.armor", "fi.mana", "fi.roll", "fi.rush", "fi.wall", "fi.wall_tick", "fi.heal_frac",
              "fi.atk_base", "fi.bone_until", "fi.cat_hold", "fi.locusts")),
           f"function {N}gear/refresh")
    p.item("arrival",
           f"function {N}baseline",
           "execute if score #last_serial fi.math = #serial sd.floor if data storage fallenitem:work floor run return 0",
           "scoreboard players operation #last_serial fi.math = #serial sd.floor",
           f"function {N}floor_reset")
    p.item("floor_reset",
           *(f"execute in {dim} run kill @e[tag={tag},distance=0..]" for dim in DIMS for tag in ("fi.stand", "fi.burrow")),
           "data modify storage fallenitem:burrow holes set value []",
           "data modify storage fallenitem:work floor set value 1b",
           *(f"data remove storage fallenitem:rooms c{i}" for i in range(25)))
    p.around(F+"combat/win", "function fallentarot:combat/clear",
             f"function {N}moon/clear",
             f"execute as {PARTY} at @s run function {N}room/win", after=True)
    p.around(F+"combat/begin", "function fallentarot:combat/start",
             f"execute if score #phase sd.floor matches 2 as {PARTY} at @s run function {N}combat/start_player", after=True)
    p.around(F+"run/arrive", "function fallenrooms:cabinet/tick", f"function {N}arrival", after=True)
    p.around(F+"run/start", "scoreboard players add #serial sd.floor 1",
             f"function {F}pool/load", "data modify storage fallenitem:excluded ids set value []", after=True)
    p.around(F+"next/wait", "floor set value 2", "data remove storage fallenitem:work floor", after=True)
    p.mc(F+"run/recycle_kit", f"execute if entity @s[tag=fi.passive] run function {N}cleanup",
         f"clear @s {KEY}", *p.read(F+"run/recycle_kit"))


def talent(p):
    p.around(F+"astrology/claim", "unless data storage sweetdream_floor:run astro_pool[0]",
             'execute unless entity @s[tag=sd.astro.item_belt] run data modify storage sweetdream_floor:run astro_pool append value {id:24,weight:125}')
    p.mc(F+"astrology/claim", *(p.root/p.path(F+"astrology/claim")).read_text(encoding="utf8").splitlines(),
         f"execute if score @s fi.coin_ast matches 1 run function {N}coin/extra_astro")
    label = '{"text":"凡格 · 道具腰带  可以多携带 1 件道具。","color":"aqua"}'
    p.mc(F+"astrology/grant_24",
         "execute if entity @s[tag=sd.astro.item_belt] run return 0",
         "tag @s add sd.astro.item_belt", f"tellraw @s {label}")
    p.mc(F+"astrology/list", *p.read(F+"astrology/list"),
         f"execute if entity @s[tag=sd.astro.item_belt] run tellraw @s {label}")
    p.mc(F+"astrology/reset", "tag @s remove sd.astro.item_belt", *p.read(F+"astrology/reset"))


def build(output, source):
    from dream_item_effects import stage
    from dream_item_room import stage_room
    p = ItemOverlay(output, source)
    p.asset("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 道具"}}))
    for event in ("load", "tick"):
        p.asset(f"data/minecraft/tags/function/{event}.json", j({"values": [N + event]}))
    effects = stage(p)
    lifecycle(p, effects["passive"])
    talent(p)
    inventory(p, effects)
    playable = [key for key, *_ in DEFS if key in effects["active"]]
    pedestal(p, playable)
    stage_room(p, len(playable))
    return p.root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD / "datapacks")
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "item_pack")
    args = parser.parse_args()
    print(build(args.output, args.source))
