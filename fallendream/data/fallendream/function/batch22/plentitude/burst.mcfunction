scoreboard players set @s zx.b22_full 0
function fallendream:batch22/plentitude/update_cd
function fallendream:lib/uuid
data modify storage zx:b22 burst.owner set from storage zx:data self.uuid
execute store result storage zx:b22 burst.amount double 0.0002 run data get entity @s Health 1000
function fallendream:batch22/plentitude/hit with storage zx:b22 burst
