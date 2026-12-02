scoreboard players set @s zx.b22_regtick 0
data modify storage zx:b22 prev_entry set from storage manacore:work entry
function fallendream:lib/uuid
data modify storage manacore:work entry set value {i:0}
data modify storage manacore:work entry.uuid set from storage zx:data self.uuid
tag @s add zx.b22_regen
function manacore:internal/mana/regen_driver with storage manacore:work entry
tag @s remove zx.b22_regen
# 兑现一次"提前 1 秒"的额度；6 秒没再受伤（hits 被清零）就不会继续提前
scoreboard players remove @s zx.b22_hits 1
data modify storage manacore:work entry set from storage zx:b22 prev_entry
execute if score @s zx.b22_low matches 160 if score #regen manacore.math matches 1.. run function fallendream:batch22/steadfast/heal
