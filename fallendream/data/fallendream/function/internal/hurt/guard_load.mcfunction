execute unless data storage zx:config obj_pguard run scoreboard objectives add zx.pguard dummy
execute unless data storage zx:config obj_pguard run data modify storage zx:config obj_pguard set value 1b
execute unless data storage zx:config obj_pa_lt run scoreboard objectives add zx.pa_lt dummy
execute unless data storage zx:config obj_pa_lt run data modify storage zx:config obj_pa_lt set value 1b
# A reload happens between attacks. Recover any event left open by the old rapid-hit guard.
data remove storage zx:combat events
