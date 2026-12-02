execute store result score #base22 zx.meta run data get entity @s Health 1000
execute if entity @s[tag=zx.heal_p] store result score #base22 zx.meta run attribute @s minecraft:max_health get 1000
execute if entity @s[tag=zx.heal_on] store result score #base22 zx.meta run attribute @s minecraft:max_health get 1000
scoreboard players operation #jhpnew zx.meta = #base22 zx.meta
scoreboard players operation #jhpnew zx.meta += #heal22 zx.meta
function fallendream:profession/twin/set_health
