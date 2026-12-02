function fallendream:lib/uuid
data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
scoreboard players operation #due22 zx.meta = #now manacore.meta
scoreboard players add #due22 zx.meta 30
function fallendream:batch22/quick_stride/save with storage zx:b22 player
scoreboard players set @s zx.b22_stride 1
