# ============================================================
# fallendream:debug/link_probe —— 「连接」连线伤害现场探针(手工调用)
# ------------------------------------------------------------
# 【怎么用】穿上「连接」护腿, 站在另一形态 12 格内, 让怪穿过连线,
#           然后聊天栏敲:  /function fallendream:debug/link_probe
# 【看什么】每个锚点 = 1 表示执行到过该步, 0 表示没有。哪一步是 0, 断点就在它前面。
#   链: ray(连线启动) → touch(采样打中怪) → contact(读数) → s1..s6 → hit(已打伤害)
#   s1=进结算 / s2=非重复过线 / s3=冷却已过 / s4=冷却已记 / s5=伤害已算 / s6=伤害已交出
# ============================================================
tellraw @s [{"text":"===== 连接 连线伤害探针 =====","color":"gold"}]
tellraw @s [{"text":"ray 连线启动 = ","color":"gray"},{"score":{"name":"#lnk_ray22","objective":"zx.meta"}}]
tellraw @s [{"text":"touch 采样打中怪 = ","color":"gray"},{"score":{"name":"#lnk_touch22","objective":"zx.meta"}}]
tellraw @s [{"text":"contact 读数 = ","color":"gray"},{"score":{"name":"#lnk_contact22","objective":"zx.meta"}}]
tellraw @s [{"text":"s1 next追加 = ","color":"gray"},{"score":{"name":"#lnk_s122","objective":"zx.meta"}}]
tellraw @s [{"text":"s2 last通过 = ","color":"gray"},{"score":{"name":"#lnk_s222","objective":"zx.meta"}}]
tellraw @s [{"text":"s3 cool通过 = ","color":"gray"},{"score":{"name":"#lnk_s322","objective":"zx.meta"}}]
tellraw @s [{"text":"s4 cool追加 = ","color":"gray"},{"score":{"name":"#lnk_s422","objective":"zx.meta"}}]
tellraw @s [{"text":"s5 已算伤害 = ","color":"gray"},{"score":{"name":"#lnk_s522","objective":"zx.meta"}}]
tellraw @s [{"text":"s6 调hit = ","color":"gray"},{"score":{"name":"#lnk_s622","objective":"zx.meta"}}]
tellraw @s [{"text":"hit 实际伤害 = ","color":"gray"},{"score":{"name":"#lnk_hit22","objective":"zx.meta"}}]
tellraw @s [{"text":"zx.b22_link = ","color":"gray"},{"score":{"name":"@s","objective":"zx.b22_link"}}]
tellraw @s [{"text":"manacore 算出伤害 = ","color":"gray"},{"nbt":"r.damage","storage":"manacore:out"}]
tellraw @s [{"text":"storage beam.owner = ","color":"gray"},{"nbt":"beam.owner","storage":"zx:b22"}]
