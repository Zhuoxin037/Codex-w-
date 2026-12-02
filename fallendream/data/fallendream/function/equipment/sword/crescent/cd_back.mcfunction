# ============================================================
# fallendream:equipment/sword/crescent/cd_back —— 超限·缺月: 增伤每 10% 换 1 秒冷却
# ------------------------------------------------------------
# 【谁调用它】freeze_end(结算之后、清零 cr_b 之前)
# 【原文】"且这期间增伤每有 10% 则本技能冷却 -1 秒。"
# 【换算】N = floor(cr_b / 10) 秒 ⇒ 刻数 = N × 20。
# ============================================================

scoreboard players operation #cr_cd zx.meta = @s zx.cr_b
scoreboard players operation #cr_cd zx.meta /= #10 zx.meta
scoreboard players operation #cr_cd zx.meta *= #20 zx.meta

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run return 0

data modify storage manacore:in arg set value {uuid:"",skill:"fallendream:crescent",ticks:0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.ticks int 1 run scoreboard players get #cr_cd zx.meta
function manacore:api/cooldown/reduce
