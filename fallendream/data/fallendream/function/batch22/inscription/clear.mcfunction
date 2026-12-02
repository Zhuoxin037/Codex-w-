scoreboard players reset @s zx.b22_recend
scoreboard players reset @s zx.b22_record
scoreboard players reset @s zx.b22_pre

function fallendream:lib/uuid
data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
function fallendream:batch22/inscription/forget with storage zx:b22 player
