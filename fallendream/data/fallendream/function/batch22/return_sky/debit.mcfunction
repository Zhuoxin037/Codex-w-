function fallendream:batch22/return_sky/spend
scoreboard players remove #spent22 zx.meta 1
execute if score #spent22 zx.meta matches 1.. run function fallendream:batch22/return_sky/debit
