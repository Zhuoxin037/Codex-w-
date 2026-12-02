$execute unless entity @a[nbt={UUID:[I;$(u0),$(u1),$(u2),$(u3)]},scores={zx.job=4,zx.j_host_t=1..},limit=1] run return 0
$scoreboard players operation #vis_host_time zx.meta = @a[nbt={UUID:[I;$(u0),$(u1),$(u2),$(u3)]},limit=1] zx.j_host_t
$execute as @e[type=#fallendream:living,tag=zx.j_host,distance=0..,nbt={UUID:[I;$(t0),$(t1),$(t2),$(t3)]},limit=1] run function fallendream:tag/weapon_link {score:"zx.icon_host",value:"#vis_host_time"}
