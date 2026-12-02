# ============================================================
# fallendream:equipment/staff/lucid_illusion/hook_calc —— 强化额外法球: 技能伤害 +3%/球
# ------------------------------------------------------------
# @calc: add  ← 加算型 hook, 必须排在 lib/dmg_add_apply 之前(见 damage_calc 事件表)。
# 【文案】"本次生成的额外法球常态效果强化为每有一个法球则自身每秒额外恢复 1.5%
#          魔力值且自身技能伤害 +3%。"
# 【口径】"技能伤害"不挑通道 => 三条通道各写一份(D01 口径 B)。
# 【★ 按当前强化球数现算 ★】每个 f 槽记着自己的到期刻, 过期自然失效, 不用另设开关。
# ============================================================
execute unless entity @s[type=minecraft:player] run return 0
execute unless score @s zx.li_px matches 1.. run return 0

scoreboard players operation #pct zx.meta = @s zx.li_px
scoreboard players operation #pct zx.meta *= #3 zx.meta
execute store result storage zx:work put.pct int 1 run scoreboard players get #pct zx.meta
function fallendream:lib/dmg_add_put_any
