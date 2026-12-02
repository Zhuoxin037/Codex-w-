# ============================================================
# fallendream:equipment/sword/empty_seat/win_clear —— 清阵窗里的一次清阵
# ------------------------------------------------------------
# @s = 持「超限·虚位」的玩家
# 【口径】"每清除一次"按一次清空动作 +6, 不是按格数 (+清空 3 格仍然只 +6)。
# 【顺序】先读占用数, 有阵才清; count 会整份重置 manacore:work, 所以先取数再构建。
# ============================================================

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:""}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/formation/count
scoreboard players set #vd_c zx.meta 0
execute store result score #vd_c zx.meta run data get storage manacore:out r.count
execute if score #vd_c zx.meta matches ..0 run return 0

data modify storage manacore:in arg set value {uuid:""}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/formation/clear

scoreboard players add @s zx.vd_add 6
particle minecraft:enchant ~ ~1 ~ 1.2 0.8 1.2 0.3 18 normal
playsound minecraft:block.amethyst_block.break player @s ~ ~ ~ 0.5 1.6
