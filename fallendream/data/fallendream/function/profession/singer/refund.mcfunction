scoreboard players set #j_duet_refund zx.meta 0
scoreboard players operation #j_duet_refund zx.meta = @s zx.j_duet_n
data modify storage zx:b22 depart set from entity @s Pos
execute if data entity @s data.depart run data modify storage zx:b22 depart set from entity @s data.depart
execute as @a[tag=zx.ub,scores={zx.job=3},limit=1] if items entity @s armor.chest *[custom_data~{zx:["inscription"]}] run function fallendream:batch22/inscription/before
execute at @a[tag=zx.ub,limit=1] as @a[distance=..3] run function fallendream:profession/singer/refund_player
data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
execute as @a[tag=zx.ub,scores={zx.job=3},limit=1] if items entity @s armor.legs *[custom_data~{zx:["quiet_song"]}] at @s run function fallendream:batch22/quiet_song/refund
data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
execute as @a[tag=zx.ub,scores={zx.job=3},limit=1] if items entity @s armor.chest *[custom_data~{zx:["inscription"]}] run function fallendream:batch22/inscription/after
# 让拍(2026-12-02): 主动收回(回收时 zx.j_life ≥ 1) -> 续命 + 返魔。
#   ★ 必须排在 kill 之前: 后面要用 @s 的 j_life 和 data.u0..u3。
function fallendream:equipment/armor/beat_on/on_recall
kill @s
