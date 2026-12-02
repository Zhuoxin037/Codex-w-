# ============================================================
# fallendream:equipment/armor/mirage/pct_back —— 幻昼: 退掉「基础攻击力 +2%」
# ------------------------------------------------------------
# 【执行者】玩家
# 【怎么退】按账本 zx.mr_pct(×1000 定点)取负, 走 api/stats/add 加回面板, 再把账本清零。
#   到期(见 passive ⑤)与卸下腿甲都会调它 —— 幂等, 账本为 0 时直接返回。
# ============================================================
execute unless score @s zx.mr_pct matches 1.. run return 0

function fallendream:lib/uuid
execute unless data storage zx:data self{ok:1b} run scoreboard players set @s zx.mr_pct 0
execute unless data storage zx:data self{ok:1b} run return 0

scoreboard players set #mr_bk zx.meta 0
scoreboard players operation #mr_bk zx.meta -= @s zx.mr_pct

data modify storage manacore:in arg set value {uuid:"",key:"base_attack",value:0.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
execute store result storage manacore:in arg.value double 0.001 run scoreboard players get #mr_bk zx.meta
function manacore:api/stats/add

scoreboard players set @s zx.mr_pct 0
scoreboard players set @s zx.mr_pend 0
