# ============================================================
# fallendream:equipment/sword/blood_loss/hp_clear —— 撤掉「心血」的最大生命加成
# ------------------------------------------------------------
# 【谁调用它】hp_sync(不在手上时) / hp_sync 自己的重挂前置
# 【为什么单独一层】5 条 remove 在 hp_sync 里要写两遍(撤 + 掉手), 抽出来省一处漏改。
# ============================================================

attribute @s minecraft:max_health modifier remove fallendream:bld_hp_1
attribute @s minecraft:max_health modifier remove fallendream:bld_hp_2
attribute @s minecraft:max_health modifier remove fallendream:bld_hp_3
attribute @s minecraft:max_health modifier remove fallendream:bld_hp_4
attribute @s minecraft:max_health modifier remove fallendream:bld_hp_5
