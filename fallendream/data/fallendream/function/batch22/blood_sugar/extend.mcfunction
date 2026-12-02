$execute in minecraft:overworld run scoreboard players operation @e[tag=zx.nr_bonus,distance=0..,nbt={data:{owner:"$(uuid)"}}] zx.nr_due = #expiry zx.meta
$execute in minecraft:the_nether run scoreboard players operation @e[tag=zx.nr_bonus,distance=0..,nbt={data:{owner:"$(uuid)"}}] zx.nr_due = #expiry zx.meta
$execute in minecraft:the_end run scoreboard players operation @e[tag=zx.nr_bonus,distance=0..,nbt={data:{owner:"$(uuid)"}}] zx.nr_due = #expiry zx.meta
