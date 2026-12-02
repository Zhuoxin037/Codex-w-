# ============================================================
# fallendream:equipment/sword/contract_rift/delay_new2 —— 超限·裂契: 第二段延时(1 秒后)
# ------------------------------------------------------------
# 【和 delay_new 的区别】① 到期 +30 刻(1 秒); ② 打上 data.cr2 = 1b,
#   让 delay_hit 打完这一发后给目标补一层「侵蚀」。
# 【为什么要第二段】原文"之后再在 1 秒后追加一次基础攻击力 x2 的真实伤害并使其附加一层侵蚀"。
# ============================================================

summon minecraft:marker ~ ~ ~ {Tags:["zx.cr_delay","zx.cr_new"],data:{}}
data modify entity @e[tag=zx.cr_new,distance=0..,limit=1] data set from storage zx:work cr_delay
data modify entity @e[tag=zx.cr_new,distance=0..,limit=1] data.cr2 set value 1b
scoreboard players operation @e[tag=zx.cr_new,distance=0..,limit=1] zx.cr_due = #now manacore.meta
scoreboard players add @e[tag=zx.cr_new,distance=0..,limit=1] zx.cr_due 30
tag @e[tag=zx.cr_new,distance=0..] remove zx.cr_new
