scoreboard players set @s zx.b22_link 1
scoreboard players set #lnk_ray22 zx.meta 1
function fallendream:lib/uuid
data modify storage zx:b22 beam.owner set from storage zx:data self.uuid
function fallendream:batch22/link_thread/prune with storage zx:b22 beam
scoreboard players set #ray22 zx.meta 0
function fallendream:batch22/link_thread/sample
tag @e[tag=zx.b22_tip,distance=..12] remove zx.b22_tip
execute as @e[tag=zx.b22_touch,distance=..13] run function fallendream:batch22/link_thread/contact
# 结算完了再把"本拍碰过的"转成"上一拍碰过的", 供 target 去重。顺序反了会把本拍全挡掉。
tag @e[tag=zx.b22_prev,distance=..16] remove zx.b22_prev
tag @e[tag=zx.b22_touch,distance=..13] add zx.b22_prev
tag @e[tag=zx.b22_touch,distance=..13] remove zx.b22_touch
function fallendream:batch22/link_thread/finish with storage zx:b22 beam
