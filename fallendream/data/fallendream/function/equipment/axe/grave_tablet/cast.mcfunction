# ============================================================
# fallendream:equipment/axe/grave_tablet/cast —— 断碑（下界斧 · 主动技能）
# ------------------------------------------------------------
# 【触发】主手/副手右键（consume_item）。
# 【技能原文（用户 2026-12-02 定稿）】
#   魔力 320 · 冷却 40 秒
#   "使用后向准星方向砸出一道长 8 格的裂口，对裂口上及两侧 1.5 格内的全部生物造成
#    相当于自身基础攻击力 ×5 的真实伤害。若目标护甲值不低于 15，该次伤害提高 100%。
#    每命中一个生物，本技能的冷却时间减少 6 秒，单次最多减少 30 秒。
#    若使用后本技能结束冷却，则对自身前方 4 格、120° 扇形范围内的生物造成一次相当于
#    自身基础攻击力 ×3 的真实伤害，之后使其被打向本次攻击的中间位置。"
# 【四要素】
#   ① 触发：右键。
#   ② 范围：长 8 格 × 两侧 1.5 格 ⇒ 8 个纵向采样点（1~8 格），每点横向 3 条（-1.5/0/+1.5），
#      判定半径 1.5，覆盖"裂口上及两侧 1.5 格"。
#   ③ 次数：立即 1 次；扇形追加段只在"本次减完后冷却归零"时再打 1 次。
#   ④ 时长：无持续（设计明确**不做滞留裂缝**）。
# 【★ 2026-12-02 改动 ★】
#   · 魔力 300→320、冷却 45→40、长度 6→8、倍率 ×4→×5、护甲门槛加成 80%→100%
#   · 删掉"护甲 ≥15 附加噬心"（新文案没有这条）
#   · 追加"冷却归零 → 前方 4 格 120° 扇形 ×3 真伤 + 打向中间位置"
#     ⇒ 40 秒 / 每命中 -6 秒 / 上限 -30 秒，按当前数值这条分支**算术上不可能触发**
#       （40-30=10 秒还剩）；仍按字面实装，日后调数值即可自然生效。
# 【★ 真实伤害 ★】a.type 写 fallendream:true_damage（storage 值，不是命令字面量）。
# 【★ 护甲判定 ★】读目标自己的 attribute minecraft:armor 当前值。
# ============================================================
advancement revoke @s only fallendream:equipment/axe/grave_tablet

execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["grave_tablet"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["grave_tablet"]}] run return 0

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return fail

# ② 只读检查：冷却 + 魔力 320
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:grave_tablet",mana:320.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/skill/check
execute if data storage manacore:out r{reason:"cooldown"} run tellraw @s [{"text":"断碑冷却中，还剩 ","color":"red"},{"nbt":"r.remaining","storage":"manacore:out"},{"text":" tick","color":"red"}]
execute if data storage manacore:out r{reason:"mana"} run tellraw @s [{"text":"魔力不足（需要 320）","color":"red"}]
execute unless data storage manacore:out r{success:1b} run return fail

# ③ 扣 320
data modify storage manacore:in arg set value {uuid:"",value:320.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function fallendream:lib/mana/pay
execute if data storage manacore:out r{success:0b} run tellraw @s [{"text":"魔力不足（需要 320）","color":"red"}]
execute if data storage manacore:out r{success:0b} run return fail

# ④ 起冷却 40 秒（allow reduce：本技能可以被 cooldown/reduce 减）
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:grave_tablet",cooldown_seconds:40.0,reduce:1b}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/cooldown/start

# ⑤ 预结算三档：×5 / ×5 再 +100%（独立乘区 2.0） / 扇形 ×3
data modify storage zx:work gt set value {d5:0.0,d10:0.0,f3:0.0,u0:0,u1:0,u2:0,u3:0}

data modify storage manacore:in arg set value {uuid:"",attack_mul:5.0,independent_multiplier:1.0,custom_damage:0.0,health_ratio:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work gt.d5 set from storage manacore:out r.damage
data modify storage zx:work gt.s2_b_d5 set value {n:0,d:1}
data modify storage zx:work gt.s2_b_d5 set from storage manacore:out r.s2_b_damage

data modify storage manacore:in arg set value {uuid:"",attack_mul:5.0,independent_multiplier:2.0,custom_damage:0.0,health_ratio:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work gt.d10 set from storage manacore:out r.damage
data modify storage zx:work gt.s2_b_d10 set value {n:0,d:1}
data modify storage zx:work gt.s2_b_d10 set from storage manacore:out r.s2_b_damage

data modify storage manacore:in arg set value {uuid:"",attack_mul:3.0,independent_multiplier:1.0,custom_damage:0.0,health_ratio:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/damage/calc
data modify storage zx:work gt.f3 set from storage manacore:out r.damage
data modify storage zx:work gt.s2_b_f3 set value {n:0,d:1}
data modify storage zx:work gt.s2_b_f3 set from storage manacore:out r.s2_b_damage

data modify storage zx:work gt.u0 set from entity @s UUID[0]
data modify storage zx:work gt.u1 set from entity @s UUID[1]
data modify storage zx:work gt.u2 set from entity @s UUID[2]
data modify storage zx:work gt.u3 set from entity @s UUID[3]

# ⑥ 收集裂口上的生物（长 8 格）
tag @e[tag=zx.gt_hit] remove zx.gt_hit
execute rotated ~ 0 positioned ^ ^ ^1.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^2.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^3.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^4.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^5.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^6.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^7.0 run function fallendream:equipment/axe/grave_tablet/probe
execute rotated ~ 0 positioned ^ ^ ^8.0 run function fallendream:equipment/axe/grave_tablet/probe

# ⑦ 逐个结算（护甲 ≥15 的那只吃 ×2 档），并数命中数
scoreboard players set #gt_n zx.meta 0
execute as @e[tag=zx.gt_hit,distance=..24] at @s run function fallendream:equipment/axe/grave_tablet/one

tag @e[tag=zx.gt_hit] remove zx.gt_hit

# ⑧ 每命中一个 -6 秒（5 个封顶 = -30 秒）
execute if score #gt_n zx.meta matches 1.. run function fallendream:equipment/axe/grave_tablet/cd

# ⑨ 若本次减完后冷却已归零 -> 前方 4 格 120° 扇形追加一次 ×3 真伤
data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:grave_tablet"}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/cooldown/get
execute if data storage manacore:out r.ready run function fallendream:equipment/axe/grave_tablet/fan

# ⑩ 表现
execute at @s run playsound minecraft:entity.iron_golem.attack player @a ~ ~ ~ 1.0 0.7
execute at @s run playsound minecraft:block.deepslate.break player @a ~ ~ ~ 1.0 0.8
execute rotated ~ 0 positioned ^ ^ ^4.0 run particle minecraft:block{block_state:"minecraft:polished_deepslate"} ~ ~0.1 ~ 2.0 0.1 2.0 0.02 36 normal
