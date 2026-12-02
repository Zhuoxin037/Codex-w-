$execute unless entity $(vx_uuid) run return 0

scoreboard players add @s zx.j_orb 0
execute unless score @s zx.j_orb matches 1.. run return 0

# ---------- 第一段：单体追加 + 易伤 ----------
function fallendream:equipment/armor/eagle_hat/orb_before
function fallendream:batch22/mage/spend_one
function fallendream:equipment/armor/eagle_hat/orb_after
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.03}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
$data modify storage zx:work a set value {target:"$(vx_uuid)",type:"fallendream:skill",uncapped:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
execute unless data storage zx:work a.s2_b_num run data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage manacore:out r.s2_b_damage
function fallendream:lib/num/plain
function fallendream:internal/attack/submit_extra

# 易伤 2 秒（40 刻）
$scoreboard players operation $(vx_uuid) zx.pn_until = #now manacore.meta
$scoreboard players add $(vx_uuid) zx.pn_until 40
$tag $(vx_uuid) add zx.pn_vul
$execute as $(vx_uuid) at @s run function fallendream:equipment/axe/throe/watch_init

# ---------- 第二段：范围追加 + 轻微吸引 ----------
execute unless score @s zx.j_orb matches 1.. run return 0
function fallendream:equipment/armor/eagle_hat/orb_before
function fallendream:batch22/mage/spend_one
function fallendream:equipment/armor/eagle_hat/orb_after
data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.03}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc

# ★ 范围 2 格 -> 3 格: 本次攻击命中的那只带「噬心」就扩到 3 格(2026-11-27 合稿)。
#   · 选择器半径只能写字面量(不能代变量) ⇒ 按档各写一条互斥的命令。
#   · 判据写 `as <uuid>` 再判 @s[tag=…]: 裸 UUID 后面不能接选择器参数。
#   · bool 先落进 storage, 让两条命令各自门控 —— 不要用"先圈 3 格再摘 2 格外那圈",
#     因为 victim 被第一段打死时 `at $(vx_uuid)` 会选 0 人, 摘不掉, 静默变成 3 格。
data modify storage zx:work thd set value {sh:0b}
$execute as $(vx_uuid) if entity @s[tag=zx.status.shixin] run data modify storage zx:work thd.sh set value 1b
tag @e[tag=zx.th_aoe] remove zx.th_aoe
$execute at $(vx_uuid) if data storage zx:work thd{sh:0b} run tag @e[type=!#fallendream:no_damage,distance=..2] add zx.th_aoe
$execute at $(vx_uuid) if data storage zx:work thd{sh:1b} run tag @e[type=!#fallendream:no_damage,distance=..3] add zx.th_aoe

data modify storage zx:work a set value {target:"@e[tag=zx.th_aoe]",type:"fallendream:skill",uncapped:1b,u0:0,u1:0,u2:0,u3:0,num:0.0}
execute store result storage zx:work a.u0 int 1 run scoreboard players get @s manacore.u0
execute store result storage zx:work a.u1 int 1 run scoreboard players get @s manacore.u1
execute store result storage zx:work a.u2 int 1 run scoreboard players get @s manacore.u2
execute store result storage zx:work a.u3 int 1 run scoreboard players get @s manacore.u3
data modify storage zx:work a.num set from storage manacore:out r.damage
execute unless data storage zx:work a.s2_b_num run data modify storage zx:work a.s2_b_num set value {n:0,d:1}
data modify storage zx:work a.s2_b_num set from storage manacore:out r.s2_b_damage
function fallendream:lib/num/plain
$execute at $(vx_uuid) run function fallendream:internal/attack/submit_extra

# 向被命中的那只轻微吸引（0.75 格，遇障碍即停）—— 名单复用上面的 zx.th_aoe，
# 所以"范围扩到 3 格"时被吸的也是那 3 格内这一批, 与文案的"这些生物"对齐。
$execute at $(vx_uuid) run tag @e[tag=zx.th_aoe] add zx.pn_v
$execute as @e[tag=zx.pn_v,distance=0..] at @s facing entity $(vx_uuid) feet positioned ^ ^ ^0.75 if block ~ ~ ~ #minecraft:replaceable run tp @s ~ ~ ~
tag @e[tag=zx.pn_v,distance=..64] remove zx.pn_v
tag @e[tag=zx.th_aoe] remove zx.th_aoe

$tag $(vx_uuid) remove zx.victim
