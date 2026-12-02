data modify storage zx:work ub set from entity @s data
function fallendream:lib/u_by
scoreboard players set #phase_enh zx.meta 0
execute as @a[tag=zx.ub,scores={zx.job=4},distance=0..,limit=1] if score @s zx.wp_until > #now manacore.meta run scoreboard players set #phase_enh zx.meta 1
execute unless entity @a[tag=zx.ub,scores={zx.job=4},distance=0..,limit=1] run return 0
# ⑤ 隔世期间**第一次**触发双印: 让原目标(此刻的 @s)附「白昼梦」
#   ★ 门禁两条: ① 在隔世状态里(#phase_enh=1); ② 这个玩家这一轮还没给过(zx.wp_dmed)。
#     用玩家 tag 而不是新建计分项 —— 不需要进 core/load 与 N06 清账清单。
#   ★ 挂标签时 @s 必须还是**目标**, 所以 mark 排在"切玩家打标记"之前。
scoreboard players set #wp_dm zx.meta 0
execute if score #phase_enh zx.meta matches 1 unless entity @a[tag=zx.ub,scores={zx.job=4},tag=zx.wp_dmed,distance=0..,limit=1] run scoreboard players set #wp_dm zx.meta 1
execute if score #wp_dm zx.meta matches 1 run function fallendream:tag/mark {target:"@s",mark:"dream"}
execute if score #wp_dm zx.meta matches 1 as @a[tag=zx.ub,scores={zx.job=4},distance=0..,limit=1] run tag @s add zx.wp_dmed
scoreboard players set @s zx.wp_red 0
scoreboard players set @s zx.wp_white 0
scoreboard players operation @s zx.wp_gate = #now manacore.meta
execute if score #phase_enh zx.meta matches 0 run scoreboard players add @s zx.wp_gate 40
execute if score #phase_enh zx.meta matches 1 run scoreboard players add @s zx.wp_gate 20
data modify storage zx:work phase4 set from entity @s data
execute as @a[tag=zx.ub,scores={zx.job=4},distance=0..,limit=1] positioned ~ ~ ~ run function fallendream:equipment/staff/world_parting/pending_new
