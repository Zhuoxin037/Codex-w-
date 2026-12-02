function fallendream:batch22/quiet_song/regen
scoreboard players operation #saved_duet zx.meta = #j_duet_refund zx.meta
scoreboard players set #j_duet_refund zx.meta 6
function fallendream:profession/singer/refund_heal
scoreboard players operation #j_duet_refund zx.meta = #saved_duet zx.meta
