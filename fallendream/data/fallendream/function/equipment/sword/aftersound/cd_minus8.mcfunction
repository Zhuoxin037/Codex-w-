# ============================================================
# fallendream:equipment/sword/aftersound/cd_minus8 —— 超限·余响: 收尾时本技能冷却 -8 秒
# ------------------------------------------------------------
# 【谁调用它】close(累计收回 ≥5 只时)
# 【接口】manacore:api/cooldown/reduce 把结束时刻往前推, 只对"正在冷却"的技能生效。
# ============================================================

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:aftersound",seconds:8.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/cooldown/reduce
tellraw @s {"text":"余响回响：冷却 -8 秒","color":"aqua"}
