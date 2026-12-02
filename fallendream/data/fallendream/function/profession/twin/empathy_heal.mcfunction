# ============================================================
# fallendream:profession/twin/empathy_heal —— 共感：反击命中「噬心」生物后回血
# ------------------------------------------------------------
# 【谁调用它】profession/twin/reflect 末尾（反击那几发打完之后）
# 【执行者】本我者玩家
# 【入参】#jem_got zx.meta = 本次所受伤害（毫点，hurt 里 damage_taken×100 得到的）
# 【文案（2026-11-27 合稿）】若本我者的反击命中了附有「噬心」的生物，则为本我者
#   恢复相当于本次所受伤害 10% 的生命。
# 【★ 10% 太小, 不能直接除 ★】一次受伤 8 点 = 8000 毫点, 10% = 800 毫点 = 0.8 点,
#   直接 /1000 取整会得到 0 —— 小额反击永远回不到血。所以按 sirius 的老办法挂个
#   余数累积器 zx.j_em_acc(毫点), 攒够 1000 才真正调 lib/heal。
# 【★ lib/heal 是跨拍的 ★】它靠"压上限→顶满→下一拍 core/tick 撤上限", 所以这里
#   只负责把 #heal_pt 填成整点, 不要在这里自己写 Health(玩家 NBT 写不了)。
# ============================================================

scoreboard players add @s zx.j_em_acc 0

# ① 本次所受伤害的 10%（毫点）
scoreboard players operation #jem_h zx.meta = #jem_got zx.meta
scoreboard players operation #jem_h zx.meta /= #10 zx.meta
scoreboard players operation @s zx.j_em_acc += #jem_h zx.meta

# ② 攒够 1 点（1000 毫点）才换整点回血
scoreboard players operation #heal_pt zx.meta = @s zx.j_em_acc
scoreboard players operation #heal_pt zx.meta /= #1000 zx.meta
scoreboard players operation @s zx.j_em_acc %= #1000 zx.meta
execute if score #heal_pt zx.meta matches 1.. run function fallendream:lib/heal

# ③ 表现（绿色治疗粒子；只是给玩家一个"回了点血"的反馈）
execute if score #heal_pt zx.meta matches 1.. at @s run particle minecraft:heart ~ ~1 ~ 0.4 0.5 0.4 0.02 6 normal
