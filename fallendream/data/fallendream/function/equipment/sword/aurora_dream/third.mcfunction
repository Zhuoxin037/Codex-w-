# ============================================================
# fallendream:equipment/sword/aurora_dream/third —— 超限·极光与幻梦: 打满 3 次的结算
# ------------------------------------------------------------
# 【执行者】玩家   【目标】@e[tag=zx.ad_t,limit=1](on_hit 刚钉的)
# 【做三件事】清该目标的计数 / 时停 +1 秒 / 一次 ×0.12 最大魔力真伤, 并让本次触发数 +1
# 【★ 时停 +1 秒为什么不走 lib/timestop ★】lib/timestop 的语义是"重新施法、取较长者",
#   会把结束时刻按 now+ticks 重算; 这里要的是"在现有剩余时间上再加 20 刻",
#   所以直接对 zx.ts_end 做加法即可(它是绝对刻, unfreeze_sweep 每秒比一次)。
# ============================================================

scoreboard players set @e[tag=zx.ad_t,distance=0..,limit=1] zx.ad_h 0
scoreboard players add @e[tag=zx.ad_t,distance=0..,limit=1] zx.ts_end 20
scoreboard players add @s zx.ad_n 1

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:"",max_mana_mul:0.12,independent_multiplier:1.0,custom_damage:0.0,health_ratio:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc

data modify storage zx:in arg set value {target:"",damage:0.0}
data modify storage zx:in arg.target set value "@e[tag=zx.ad_t,distance=0..,limit=1]"
data modify storage zx:in arg.damage set from storage manacore:out r.damage
data modify storage zx:in arg.s2_b_damage set value {n:0,d:1}
data modify storage zx:in arg.s2_b_damage set from storage manacore:out r.s2_b_damage
data modify storage zx:in arg.type set value "fallendream:true_damage"
data modify storage zx:in arg.uncapped set value 1b
execute at @s run function fallendream:internal/attack/api_skill

execute at @e[tag=zx.ad_t,distance=0..,limit=1] run particle minecraft:end_rod ~ ~1 ~ 0.4 0.5 0.4 0.06 14 normal
execute at @e[tag=zx.ad_t,distance=0..,limit=1] run playsound minecraft:block.amethyst_block.chime player @a ~ ~ ~ 0.7 1.6
