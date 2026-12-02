function fallendream:lib/max_health_score
$execute store result storage zx:jobs p."$(uuid)".twin.max double 0.001 run scoreboard players get #max_hp zx.meta
$data modify storage zx:jobs p."$(uuid)".twin.hp set from storage zx:jobs p."$(uuid)".twin.max
$data modify storage zx:jobs p."$(uuid)".twin.mana set from storage manacore:players "$(uuid)".stats.max_mana
