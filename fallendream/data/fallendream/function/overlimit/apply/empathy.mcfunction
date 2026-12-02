# ============================================================
# fallendream:overlimit/apply/empathy —— 右键用掉超限石去敲副手那件「共感」
# ------------------------------------------------------------
# 【谁调用它】进度 fallendream:overlimit/empathy(consume_item), 以玩家身份
# 【流程】①撤销进度 ②交给 station/api/apply(kind=overlimit, of=empathy)
#         ③成功 = 消耗成立; 失败 = 退材料 + 说明原因
# ============================================================

advancement revoke @s only fallendream:overlimit/empathy

data modify storage zx:work st set value {kind:"overlimit",id:"",cat:"",cat2:"",of:"empathy"}
function fallendream:station/api/apply

execute if data storage zx:out r{ok:1b} run tellraw @s [{"text":"✔ 共感已超限","color":"green"}]
execute if data storage zx:out r{ok:1b} run playsound minecraft:block.smithing_table.use player @s ~ ~ ~ 0.8 1.2
execute if data storage zx:out r{ok:0b} run function fallendream:overlimit/item/empathy
execute if data storage zx:out r{ok:0b} run function fallendream:overlimit/api/refuse
