# In multiplayer, show the highest remaining layer count, breaking ties by the longer timer.
scoreboard players operation #vis_link_time zx.meta = @s zx.cr_until
scoreboard players operation #vis_link_time zx.meta -= #now manacore.meta
scoreboard players operation #vis_link_order zx.meta = @s zx.cr_layers
scoreboard players operation #vis_link_order zx.meta *= #vis_oath_unit zx.meta
scoreboard players operation #vis_link_order zx.meta += #vis_link_time zx.meta
$execute as @e[type=#fallendream:living,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] run function fallendream:tag/weapon_link {score:"zx.icon_oath",value:"#vis_link_order"}
