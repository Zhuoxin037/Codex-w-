execute store result score #roll zx.meta run random value 1..2
execute if score #roll zx.meta matches 1 run effect give @s minecraft:slowness 1 4 true
execute if score #roll zx.meta matches 2 run effect give @s minecraft:levitation 1 0 true
