# ============================================================
# fallendream:equipment/sword/empathy/sense/burst —— 超限·共感: 自身再受伤 -> 感官同步
# ------------------------------------------------------------
# 【谁调用它】profession/twin/hurt(算完 #jem_got 之后)
# 【执行者】本我者玩家
# 【原文】"自身受到伤害时，附有「感官」的生物也将同步受到两倍的真实伤害，
#   并对其 2 格内的生物造成相当于其受到伤害的伤害。同一生物最多触发 3 次。"
# 【★ 只在主动窗口内生效 ★】原文这句挂在主动技能那一段("此后 12 秒内")。
# 【★ 范围 16 格 ★】原文没写范围; 感官来源只能是本武器的反击(6 格内),
#   这里用 16 格兜住"逃开一点仍在同理范围内", 同时避免全场扫描。
# ============================================================

execute unless score @s zx.j_empath matches 1.. run return 0
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{zx:["empathy"]}] unless items entity @s weapon.offhand *[minecraft:custom_data~{zx:["empathy"]}] run return 0
execute if score #jem_got zx.meta matches ..0 run return 0

# 两倍真伤(毫点)
scoreboard players set #em_d zx.meta 0
scoreboard players operation #em_d zx.meta = #jem_got zx.meta
scoreboard players operation #em_d zx.meta *= #j2 zx.meta

data modify storage zx:work em.u0 set from entity @s UUID[0]
data modify storage zx:work em.u1 set from entity @s UUID[1]
data modify storage zx:work em.u2 set from entity @s UUID[2]
data modify storage zx:work em.u3 set from entity @s UUID[3]

execute as @e[tag=zx.em_sense,distance=..16] at @s run function fallendream:equipment/sword/empathy/sense/burst_one
