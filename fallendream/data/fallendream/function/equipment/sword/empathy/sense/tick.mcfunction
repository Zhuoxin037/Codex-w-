# ============================================================
# fallendream:equipment/sword/empathy/sense/tick —— 「感官」到期清理
# ------------------------------------------------------------
# 【谁调用它】core/tick(三维度各扫一遍带 zx.em_sense 的生物)
# ============================================================

execute if score @s zx.em_end > #now manacore.meta run return 0
tag @s remove zx.em_sense
scoreboard players set @s zx.em_hit 0
