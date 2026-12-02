function fallendream:batch22/link_thread/clear
function fallendream:profession/mage/resistance_end
execute if score @s zx.job matches 1 if score @s zx.j_reborn matches 1.. run effect clear @s minecraft:absorption
function fallendream:profession/cleanup_owned
execute if score @s zx.j_form matches 1 run function fallendream:profession/twin/return
function fallendream:profession/twin/clean
function fallendream:equipment/axe/no_return/cancel
function fallendream:profession/berserker/clear
function fallendream:equipment/sword/wound_stitch/expire
scoreboard players set @s zx.wp_until 0
scoreboard players set @s zx.wp_switch 0
scoreboard players set @s zx.j_orb 0
scoreboard players set @s zx.ge_x 0
scoreboard players set @s zx.ge_end 0
scoreboard players set @s zx.j_prop 0
scoreboard players set @s zx.j_cr_t 0
scoreboard players set @s zx.j_cr_n 0
scoreboard players set @s zx.j_im_n 0
scoreboard players set @s zx.j_pick 0
scoreboard players set @s zx.j_pain -1
scoreboard players set @s zx.j_bloom 0
scoreboard players set @s zx.j_sorrow 0
scoreboard players set @s zx.j_book_t -1
scoreboard players set @s zx.j_sor_t -1
scoreboard players set @s zx.j_il_t 0
scoreboard players set @s zx.j_reborn -1
scoreboard players set @s zx.j_form 0
scoreboard players set @s zx.j_empath 0
tag @s remove zx.j_twin_live

function fallendream:lib/uuid
data modify storage zx:work jchoice.uuid set from storage zx:data self.uuid
function fallendream:profession/mage/choice_clean with storage zx:work jchoice
attribute @s minecraft:max_absorption modifier remove fallendream:prophecy_absorption
function fallendream:profession/twin/unguard

scoreboard players set @s zx.j_host_t -1
scoreboard players set @s zx.j_pick 0

scoreboard players set @s zx.j_pain_n 0
scoreboard players set @s zx.j_sor_t -1

scoreboard players set @s zx.j_hd_book 0
scoreboard players set @s zx.j_hd_sor 0
function fallendream:batch21/cleanup

execute if entity @s[tag=zx.b22_gold_band] run function fallendream:batch22/gold_band/off

execute if entity @s[tag=zx.b22_blood_sugar] run function fallendream:batch22/blood_sugar/off

execute if entity @s[tag=zx.b22_steadfast] run function fallendream:batch22/steadfast/off

function fallendream:batch22/empty_case/clear

function fallendream:batch22/return_sky/clear

function fallendream:batch22/quick_stride/clear

function fallendream:batch22/plentitude/clear

function fallendream:batch22/inscription/clear

execute if entity @s[tag=zx.b22_fate] run function fallendream:batch22/shared_fate/off


function fallendream:batch22/steadfast/clear

scoreboard players reset @s zx.b22_stridecd

scoreboard players reset @s zx.b22_empty_cd

scoreboard players reset @s zx.b22_res_end

function fallendream:lib/uuid
data modify storage zx:b22 player.uuid set from storage zx:data self.uuid
function fallendream:batch22/forget with storage zx:b22 player
