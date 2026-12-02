execute unless score @s zx.j_orb matches 1.. run return 0
execute unless data storage zx:b22 debit_stack run data modify storage zx:b22 debit_stack set value []
data modify storage zx:b22 debit_stack append value {}
data modify storage zx:b22 debit_stack[-1].out set from storage manacore:out r
data modify storage zx:b22 debit_stack[-1].arg set from storage manacore:in arg
data modify storage zx:b22 debit_stack[-1].self set from storage zx:data self
scoreboard players operation #spent22 zx.meta = @s zx.j_orb
scoreboard players set #spent22 zx.meta 1
scoreboard players remove @s zx.j_orb 1
execute if score @s zx.job matches 1 if items entity @s armor.head *[custom_data~{zx:["return_sky"]}] run function fallendream:batch22/return_sky/debit
execute if score @s zx.job matches 1 if items entity @s armor.chest *[custom_data~{zx:["empty_case"]}] run function fallendream:batch22/empty_case/enter
execute if score @s zx.job matches 1 if items entity @s armor.legs *[custom_data~{zx:["plentitude"]}] run function fallendream:batch22/plentitude/debit
data modify storage manacore:out r set from storage zx:b22 debit_stack[-1].out
data modify storage manacore:in arg set from storage zx:b22 debit_stack[-1].arg
data modify storage zx:data self set from storage zx:b22 debit_stack[-1].self
data remove storage zx:b22 debit_stack[-1]
