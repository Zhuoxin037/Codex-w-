# ⓪ 首次对该目标完成守护兑现 -> 让造成伤害的那只附「白昼梦」
#   文案:"首次对该目标完成守护兑现时，使该生物附加「白昼梦」。"
#   ★ "首次"按**本次契印**算: 攻击者身上的 zx.cr_dm 记着"上次给它挂白昼梦的那份契印的
#     到期刻" —— marker 的 zx.cr_until 每份契印都不同, 相等就说明这份已经给过。
#   ★ 执行者 @s 是契印 marker(带 zx.cr_until); attacker 由 body_has_mark 用
#     `execute on attacker` 打上了 zx.cr_attacker, 这里直接按标签找。
#   ★ 玩家/非活体由 tag/mark 自己挡掉, 不必在这里重复判。
scoreboard players set #cr_first zx.meta 1
scoreboard players set #cr_old zx.meta 0
execute store result score #cr_old zx.meta run scoreboard players get @e[tag=zx.cr_attacker,distance=0..,limit=1] zx.cr_dm
execute if score #cr_old zx.meta = @s zx.cr_until run scoreboard players set #cr_first zx.meta 0
execute if score #cr_first zx.meta matches 1 run scoreboard players operation @e[tag=zx.cr_attacker,distance=0..,limit=1] zx.cr_dm = @s zx.cr_until
execute if score #cr_first zx.meta matches 1 at @e[tag=zx.cr_attacker,distance=0..,limit=1] run function fallendream:tag/mark {target:"@e[tag=zx.cr_attacker,distance=0..,limit=1]",mark:"dream"}

# 超限标志(2026-12-02): 让下面的 body_refund/player_refund 知道按 80% 返还
scoreboard players set #cr_olv zx.meta 0
execute if data entity @s data{ol:1b} run scoreboard players set #cr_olv zx.meta 1

scoreboard players remove @s zx.cr_layers 1
data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
scoreboard players set #jero_pct zx.meta 60
execute if entity @a[tag=zx.ub,scores={zx.j_aw=1},distance=0..,limit=1] run scoreboard players set #jero_pct zx.meta 70
execute as @e[tag=zx.cr_attacker,distance=0..,limit=1] at @s run function fallendream:profession/twin/erode
execute as @e[tag=zx.cr_attacker,distance=0..,limit=1] at @s if entity @s run function fallendream:profession/twin/erode
execute as @e[tag=zx.cr_body,type=!minecraft:player,distance=0..,limit=1] at @s run function fallendream:equipment/sword/contract_rift/body_refund
execute as @a[tag=zx.cr_body,distance=0..,limit=1] at @s run function fallendream:equipment/sword/contract_rift/player_refund
