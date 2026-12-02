function fallendream:profession/twin/locate
scoreboard players set @s zx.b22_link 0
effect give @s minecraft:slowness 2 3 true
execute in minecraft:overworld run effect give @e[tag=zx.j_anchor,limit=1,distance=0..] minecraft:slowness 2 3 true
execute in minecraft:the_nether run effect give @e[tag=zx.j_anchor,limit=1,distance=0..] minecraft:slowness 2 3 true
execute in minecraft:the_end run effect give @e[tag=zx.j_anchor,limit=1,distance=0..] minecraft:slowness 2 3 true
execute in minecraft:overworld run effect give @e[tag=zx.j_shadow,limit=1,distance=0..] minecraft:slowness 2 3 true
execute in minecraft:the_nether run effect give @e[tag=zx.j_shadow,limit=1,distance=0..] minecraft:slowness 2 3 true
execute in minecraft:the_end run effect give @e[tag=zx.j_shadow,limit=1,distance=0..] minecraft:slowness 2 3 true
function fallendream:lib/uuid
data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
function fallendream:batch22/link_thread/forget with storage zx:b22 player
