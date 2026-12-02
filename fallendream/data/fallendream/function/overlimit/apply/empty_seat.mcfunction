# ============================================================
# fallendream:overlimit/apply/empty_seat —— 右键用掉超限石去敲副手那件「虚位」
# ------------------------------------------------------------
# 【谁调用它】进度 fallendream:overlimit/empty_seat(consume_item), 以玩家身份
# 【流程】①撤销进度 ②交给 station/api/apply(kind=overlimit, of=empty_seat)
#         ③成功 = 消耗成立; 失败 = 退材料 + 说明原因
# ============================================================

advancement revoke @s only fallendream:overlimit/empty_seat

data modify storage zx:work st set value {kind:"overlimit",id:"",cat:"",cat2:"",of:"empty_seat"}
function fallendream:station/api/apply

execute if data storage zx:out r{ok:1b} run tellraw @s [{"text":"✔ 虚位已超限","color":"green"}]
execute if data storage zx:out r{ok:1b} run playsound minecraft:block.smithing_table.use player @s ~ ~ ~ 0.8 1.2
execute if data storage zx:out r{ok:0b} run function fallendream:overlimit/item/empty_seat
execute if data storage zx:out r{ok:0b} run function fallendream:overlimit/api/refuse
