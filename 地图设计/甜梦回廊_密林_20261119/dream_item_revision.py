"""Additional obtainable items in the run's existing item-room pool."""
import re

from dream_items import N, F, RUN, TIERS, j
from dream_feedback_display import labels, preview
from dream_talent_revision import ACTIVE


REV = "fallenrev:"
ITEMS = (
    ("hemorrhage", "失血症", 2, 3, "redstone", "自身受到伤害时，额外受到 1 点真实伤害。", "恢复已损失生命值的 20%。"),
    ("d12", "D12", 1, 3, "copper_block", "", "重置当前房间的布置。"),
    ("d10", "D10", 2, 6, "exposed_copper", "", "重新分配当前普通或精英战斗房的生物。"),
    ("curse_eye", "诅咒眼", 3, 4, "spider_eye", "对生物造成真实伤害时，恢复 1.5% 生命值和魔力值。", "对房间内生命值高于一半的生物造成相当于自身基础攻击力的真实伤害。"),
    ("pandora", "潘多拉之心", 4, 4, "echo_shard", "每场战斗首次受到负面效果时，将效果和时长存入匣中，最多存三种。", "将存下的效果施加给自身 5 格内的敌人，随后清空。"),
    ("cognition", "认知污染", 5, 6, "sculk_catalyst", "带有你施加的五大状态的生物倒下时，将剩余状态传给 4 格内最近的敌人。每份状态最多转移一次。", "使准星处的一只普通敌人在 6 秒内被附近敌人视为首要目标。若它在此期间倒下，将身上的五大状态传给 6 格内所有敌人。"),
)


def items(p):
    pick = p.read(N+"pedestal/pick")
    existing = max(int(m[1]) for row in pick if (m:=re.search(r"#roll fi.math matches (\d+)", row)))
    for index, rec in enumerate(ITEMS, existing+1):
        make_item(p, rec)
        pick.append(f"execute if score #roll fi.math matches {index} run return run function {N}pedestal/create_{rec[0]}")
    p.item("pedestal/pick",*pick)
    for path, delta in (("pedestal/random", 0), ("room/exhibit_stock", -1)):
        p.item(path, *(re.sub(r'\brandom value 1\.\.\d+(?= fallenitem:pedestal)',f"random value 1..{existing+len(ITEMS)+delta}",row)
                       for row in p.read(N+path)))
    illness(p)
    dice(p)
    curse(p)
    capacity(p)
    from dream_approved_items import stage
    stage(p)


def capacity(p):
    extra = ("frv.item3", "frv.item4", "frv.item5")
    p.item("load", *p.read(N+"load"),
           *(f"scoreboard objectives add {ob} dummy" for ob in (*extra,"frv.capacity","frv.n_items")))
    p.mc(REV+"item/capacity", "scoreboard players set @s frv.capacity 1",
         "execute if entity @s[tag=sd.astro.item_belt] run scoreboard players add @s frv.capacity 1",
         "execute if entity @s[tag=sd.astro.large_belt] run scoreboard players add @s frv.capacity 3")
    p.item("scan", f"function {REV}item/capacity",
           *(f"scoreboard players set @s {ob} 0" for ob in (*extra,"frv.n_items")), *p.read(N+"scan"))
    slot = next(row for row in p.read(N+"scan/slot") if "Inventory[" in row)
    p.item("scan/slot",
           "execute if score @s frv.n_items >= @s frv.capacity run return 0",
           "scoreboard players set @s fi.scan 0", slot,
           "execute unless score @s fi.scan matches 1.. run return 0",
           "scoreboard players add @s frv.n_items 1",
           f'$execute if score @s frv.n_items matches 1 run return run function {N}scan/first {{slot:$(slot)}}',
           *(f"execute if score @s frv.n_items matches {i} run scoreboard players operation @s {obj} = @s fi.scan"
             for i,obj in enumerate(("fi.second", *extra),2)))
    for path, op in (("win","charge"),("dispatch/second","passive/second")):
        p.item(path,*p.read(N+path), *(row for obj in extra for row in (
            f"execute if score @s {obj} matches 1.. store result storage fallenitem:work selected.id int 1 run scoreboard players get @s {obj}",
            f"execute if score @s {obj} matches 1.. run function {N}{op} with storage fallenitem:work selected")))
    p.item("use/event", *p.read(N+"use/event"),
           *(f"execute if score @s fi.pick = @s {obj} if score @s fi.pick matches 1.. run return run function {N}use/prepare" for obj in extra))
    trade = p.read(N+"pedestal/trade")
    first = trade.index("scoreboard players set #capacity fi.math 1")
    trade[first:first+2] = ["scoreboard players operation #capacity fi.math = @s frv.capacity"]
    p.item("pedestal/trade",*trade)
    for key in ("hemorrhage", "curse_eye", "pandora", "cognition"):
        p.mc(REV+"item/has_"+key,
             f"function {N}scan", "scoreboard players set #found frv.math 0", *(row for obj in ("fi.first","fi.second",*extra) for row in (
                 f"execute if score @s {obj} matches 1.. store result storage {REV} items.carried.id int 1 run scoreboard players get @s {obj}",
                 f"execute if score @s {obj} matches 1.. store result score #found frv.math run function {REV}item/type_{key} with storage {REV} items.carried",
                 "execute if score #found frv.math matches 1 run return 1")), "return 0")
        p.mc(REV+"item/type_"+key,
             f'$execute unless data storage fallenitem:items i$(id){{type:"{key}"}} run return 0',
             f'$data modify storage {REV}items matched.id set value $(id)', "return 1")


def make_item(p, record):
    key, title, tier, charge, model, passive, active = record
    label,color=TIERS[tier]
    entry=dict(type=key,cap=charge,title=title,color=color,model=model,tier=label,passive=passive,active=active,
               visible=preview(title,tier,passive,active))
    p.item(f"pedestal/create_{key}", "scoreboard players add #serial fi.math 1",
           "execute store result storage fallenitem:work fresh.id int 1 run scoreboard players get #serial fi.math",
           f"function {N}pedestal/register_{key} with storage fallenitem:work fresh")
    p.item(f"pedestal/register_{key}", f'$data modify storage fallenitem:items i$(id) set value {j(entry)}',
           '$data modify storage fallenitem:items i$(id).id set value $(id)',
           f'$scoreboard players set #i$(id) fi.charge {charge}',
           f"function {N}pedestal/spawn with storage fallenitem:work fresh")
    p.item(f"pedestal/equip_{key}",
           f'$return run item replace entity @s hotbar.$(slot) with minecraft:paper[minecraft:item_name={j({"text":title,"color":color})},'
           f'minecraft:item_model="minecraft:{model}",minecraft:lore={j(labels(key,tier,charge,passive,active,21))},'
           f'minecraft:custom_data={{fi_item:1b,fi_type:"{key}",fi_serial:$(id)}},minecraft:max_stack_size=1,'
           'minecraft:consumable={consume_seconds:3600,animation:"none",sound:"minecraft:intentionally_empty",has_consume_particles:false}]')


def carrying(key):
    item=f'minecraft:paper[minecraft:custom_data~{{fi_item:1b,fi_type:"{key}"}}]'
    return f"if items entity @s hotbar.* {item} if function {REV}item/has_{key}"


def illness(p):
    p.item("effect/hemorrhage/active", f"function {REV}item/heal_lost", "return 1")
    base=p.read(F+"astrology/heal_one")
    index=base.index("scoreboard players add #talent_hp sd.floor 1000")
    base[index:index+1]=[
        "scoreboard players set #five frv.math 5",
        "scoreboard players operation #missing frv.math = #talent_max sd.floor",
        "scoreboard players operation #missing frv.math -= #talent_hp sd.floor",
        "scoreboard players operation #missing frv.math /= #five frv.math",
        "scoreboard players operation #talent_hp sd.floor += #missing frv.math",
    ]
    p.mc(REV+"item/heal_lost", *base)
    p.around("fallendream:internal/hurt/event", "scoreboard players operation @s zx.hurt_evt *= #100",
             f"execute if entity @s[{ACTIVE},tag=!frv.bleed] if score @s zx.hurt_evt matches 1.. {carrying('hemorrhage')} run function {REV}item/bleed",
             after=True)
    p.mc(REV+"item/bleed", "tag @s add frv.bleed",
         "scoreboard players operation #original_hurt frv.math = @s zx.hurt_evt",
         "damage @s 1 fallendream:parallel_true_damage",
         "scoreboard players operation @s zx.hurt_evt = #original_hurt frv.math",
         "tag @s remove frv.bleed")


def dice(p):
    p.item("effect/d10/active",
           "execute unless score #phase sd.floor matches 2 run return 0",
           f'execute if data storage {RUN} current{{kind:"boss"}} run return 0',
           f"execute unless data storage {RUN} current.radius run return 0",
           f"return run function {REV}item/reroll_mobs with storage {RUN} current")
    p.mc(REV+"item/reroll_mobs",
         '$execute positioned $(x).5 81 $(z).5 unless entity @e[tag=sd.floor_enemy,distance=..$(radius)] run return 0',
         '$execute positioned $(x).5 81 $(z).5 run kill @e[tag=sd.floor_enemy,distance=..$(radius)]',
         '$execute positioned $(x).5 81 $(z).5 run kill @e[tag=sd.mob.prop,distance=..$(radius)]',
         f'$execute positioned $(x).5 81 $(z).5 run function {F}combat/spawn',
         "return 1")
    p.item("effect/d12/active", f"function {F}room/read",
           f"execute unless data storage {RUN} inspected.kind run return 0",
           f"return run function {REV}item/rebuild with storage {RUN} inspected")
    p.mc(REV+"item/rebuild",
         '$execute positioned $(x) 80 $(z) run function fallendream:rogue/detail/$(kind)_$(variant)',
         f'function {F}routes/portal/build with storage {RUN} inspected',
         "return 1")


def curse(p):
    p.item("effect/curse_eye/active",
           "execute unless score #phase sd.floor matches 2 run return 0",
           "function fallendream:lib/uuid",
           'data modify storage manacore:in arg set value {uuid:"",key:"base_attack"}',
           'data modify storage manacore:in arg.uuid set from storage zx:data self.uuid',
           "function manacore:api/stats/get",
           f"data modify storage {REV} items.curse_damage set from storage manacore:out r.value",
           "tag @e[tag=frv.curse_target,distance=..26] remove frv.curse_target",
           f"execute as @e[tag=sd.floor_enemy,distance=..26] run function {REV}item/curse_mark",
           "execute unless entity @e[tag=frv.curse_target,distance=..26] run return 0",
           'data modify storage zx:in arg set value {target:"@e[tag=frv.curse_target,distance=..26]",damage:0.0,type:"fallendream:true_damage",uncapped:1b}',
           f"data modify storage zx:in arg.damage set from storage {REV} items.curse_damage",
           "function fallendream:api/damage",
           "tag @e[tag=frv.curse_target,distance=..26] remove frv.curse_target", "return 1")
    p.mc(REV+"item/curse_mark",
         "execute store result score #mob_hp frv.math run data get entity @s Health 200",
         "execute store result score #mob_max frv.math run attribute @s minecraft:max_health get 100",
         "execute if score #mob_hp frv.math > #mob_max frv.math run tag @s add frv.curse_target")
    p.around("fallendream:internal/damage/one", "run function fallendream:internal/attack/from_damage",
             f'execute if data storage zx:work ob{{type:"fallendream:true_damage"}} if data storage zx:work hit_success_stack[-1].result{{ok:1b}} unless data storage zx:work ob{{src:"enemy"}} run function {REV}item/curse_owner')
    p.mc(REV+"item/curse_owner", "data modify storage zx:work ub set from storage zx:work hit_success_stack[-1].s2_source",
         "function fallendream:lib/u_by",
         f"execute as @a[{ACTIVE},tag=zx.ub,limit=1] at @s {carrying('curse_eye')} run function {REV}item/curse_refill")
    p.mc(REV+"item/curse_refill", f"function {REV}talent/save_mana",
         "function fallendream:lib/uuid",
         f'execute if data storage zx:data self{{ok:1b}} run function {REV}item/curse_mana with storage zx:data self',
         f"function {REV}talent/restore_mana",
         "scoreboard players set #frv_pct sd.floor 15",
         f"function {REV}item/curse_heal")
    p.mc(REV+"item/curse_mana",
         '$execute store result score #mana frv.math run data get storage manacore:players "$(uuid)".stats.max_mana 1000',
         'scoreboard players set #15 frv.math 15',
         'scoreboard players operation #mana frv.math *= #15 frv.math',
         f'execute store result storage {REV} items.refill.value double 0.000001 run scoreboard players get #mana frv.math',
         f'function {F}run/mana with storage {REV} items.refill')
    base=p.read(F+"astrology/heal_one")
    index=base.index("scoreboard players add #talent_hp sd.floor 1000")
    base[index:index+1]=["scoreboard players operation #heal frv.math = #talent_max sd.floor",
                         "scoreboard players operation #heal frv.math *= #frv_pct sd.floor",
                         "scoreboard players set #1000 frv.math 1000",
                         "scoreboard players operation #heal frv.math /= #1000 frv.math",
                         "scoreboard players operation #talent_hp sd.floor += #heal frv.math"]
    p.mc(REV+"item/curse_heal",*base)
