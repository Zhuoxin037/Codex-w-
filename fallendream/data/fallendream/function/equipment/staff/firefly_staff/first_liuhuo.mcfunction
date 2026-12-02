# ============================================================
# fallendream:equipment/staff/firefly_staff/first_liuhuo —— 本轮主动第一枚命中的萤火附加「流火」
# ------------------------------------------------------------
# 【执行者】释放者(玩家)
# 【文案(2026-11-27)】"每轮主动发射中，第一枚直接命中的「萤火」还会使该生物附加「流火」。"
# 【为什么用玩家身上的开关】"本轮"是玩家的概念, 萤火自己不知道自己是第几只命中的;
#   放技能时把 zx.ff_first 置 1, 谁先命中谁消费掉并把开关关掉。
# ============================================================

scoreboard players set @s zx.ff_first 0
data modify storage zx:work ic set value {target:"@e[tag=zx.ff_hit]",mark:"liuhuo"}
function fallendream:tag/mark with storage zx:work ic
