scoreboard players operation #vis_star_end zx.meta = @s zx.weave_until
$execute as @e[type=#fallendream:living,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] run function fallendream:tag/weapon_link {score:"zx.icon_star",value:"#vis_star_end"}
