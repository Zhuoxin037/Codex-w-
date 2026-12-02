# ============================================================
# fallendream:overlimit/apply/blood_loss —— 右键用掉超限石去敲副手那件「失血」
# ------------------------------------------------------------
# 【谁调用它】进度 fallendream:overlimit/blood_loss(consume_item), 以玩家身份
# 【流程】①撤销进度 ②交给 station/api/apply(kind=overlimit, of=blood_loss)
#         ③成功 = 消耗成立; 失败 = 退材料 + 说明原因
# ============================================================

advancement revoke @s only fallendream:overlimit/blood_loss

data modify storage zx:work st set value {kind:"overlimit",id:"",cat:"",cat2:"",of:"blood_loss"}
function fallendream:station/api/apply

execute if data storage zx:out r{ok:1b} run tellraw @s [{"text":"✔ 失血已超限","color":"green"}]
execute if data storage zx:out r{ok:1b} run playsound minecraft:block.smithing_table.use player @s ~ ~ ~ 0.8 1.2
execute if data storage zx:out r{ok:0b} run function fallendream:overlimit/item/blood_loss
execute if data storage zx:out r{ok:0b} run function fallendream:overlimit/api/refuse
