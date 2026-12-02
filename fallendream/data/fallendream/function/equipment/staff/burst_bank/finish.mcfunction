tag @s add zx.bb_own
# 先携带至中心附近，保留来自哪一侧，再做落点爆发与向外击退。
$execute store success score #s2_moved zx.meta run execute as @e[tag=zx.bb_path_$(uuid),distance=..64] at @s facing entity @a[tag=zx.bb_own,limit=1] feet rotated ~ 0 positioned as @a[tag=zx.bb_own,limit=1] positioned ^ ^ ^-0.1 run tp @s ~ ~ ~
execute if score #s2_moved zx.meta matches 1 at @s run function fallendream:equipment/armor/empty_cicada/moved

# ★ 落点「渊海」(2026-11-27 补) ★
#   文案:"落点冲击…同时使其中被本次突进带动、离落点最近的一个附加「渊海」"(基础)
#        "…使其中被本次突进带动的生物附加「渊海」"(超限: 全部)
#   ★ "被本次突进带动" = zx.bb_path_<uuid> 这一批(step 里给路径穿过的生物打的标)。
#   ★ 必须排在 land_dmg **之前** —— 那一下可能当场打死, 死了就挂不上标签了。
$execute if data storage zx:work bb{ol:0} at @s run function fallendream:tag/mark {target:"@e[tag=zx.bb_path_$(uuid),distance=..8,sort=nearest,limit=1]",mark:"yuanhai"}
$execute if data storage zx:work bb{ol:1} at @s run function fallendream:tag/mark {target:"@e[tag=zx.bb_path_$(uuid),distance=..8]",mark:"yuanhai"}

execute at @s run function fallendream:equipment/staff/burst_bank/land_dmg with storage zx:work bb
effect give @s minecraft:speed 2 1 true

# ★ 超限：激活水流地带（12 秒 = 240 刻，批 K8）★
#   【为什么在这里算到期】突进途中撒的点只是"痕迹"，从落地这一刻才开始计时 ——
#     文案是"之后在突进经过的位置留下水流…水流持续 12 秒"，起点就是落地。
execute if data storage zx:work bb{ol:1} run scoreboard players operation @s zx.bb_wt = #now manacore.meta
execute if data storage zx:work bb{ol:1} run scoreboard players add @s zx.bb_wt 240
playsound minecraft:entity.ravager.attack player @a ~ ~ ~ 0.9 1.1
particle minecraft:cloud ~ ~0.2 ~ 1.2 0.1 1.2 0.02 20 normal
tag @s remove zx.bb_own
$tag @e[tag=zx.bb_path_$(uuid)] remove zx.bb_path_$(uuid)
$kill @e[type=marker,tag=zx.bb_ctrl_$(uuid)]
