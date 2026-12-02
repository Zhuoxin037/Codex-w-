# ============================================================
# fallendream:debug/ol_clean —— 清掉背包里的"幽灵超限"物品
# ------------------------------------------------------------
# 【背景】zx:config 是存档级持久化的命令存储。overlimit/def/load 删掉的 oldef
#   条目不会从存档里消失(2026-11-29 已在那边加了 data remove 自愈), 但**之前已经
#   敲出来**的物品还在背包里, 名字/描述写在自己的 NBT 上, 数据包管不到。
#   这批 id = 11-20 裁掉的 99 条 AI 提案(苍蓝星 / 绵长无尽的祝福 / 迟暮 ...)。
# 【用法】/function fallendream:debug/ol_clean   (一次性清理, 不上调试菜单)
# 【范围】/clear 扫主背包 + 盔甲 + 副手, **不含末影箱**。末影箱里若有, 请手动丢。
# 【安全】只按 custom_data.ol 精确匹配这 99 个 id, 不会误删正常装备。
# ============================================================

scoreboard players set #olc_n zx.meta 0
scoreboard players set #olc_t zx.meta 0
execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"ablation"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"ablation"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"aftersound"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"aftersound"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"aurora_dream"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"aurora_dream"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"azure_star"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"azure_star"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"backlight"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"backlight"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"blind_candle"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"blind_candle"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"blood_loss"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"blood_loss"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"borrow_fire"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"borrow_fire"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"bright_candle"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"bright_candle"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"broken_page"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"broken_page"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"bulwark"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"bulwark"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"burst_dawn"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"burst_dawn"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"candle_step"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"candle_step"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"chase_deer"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"chase_deer"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"chorus"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"chorus"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"cloudtrail"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"cloudtrail"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"contract_rift"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"contract_rift"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"crescent"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"crescent"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"delusion"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"delusion"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"dongtu"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"dongtu"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"ebb_tide"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"ebb_tide"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"eight_tail"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"eight_tail"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"ember"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"ember"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"empathy"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"empathy"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"empty_pillow"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"empty_pillow"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"empty_seat"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"empty_seat"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"eternity"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"eternity"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"exalted"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"exalted"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"falling_deep"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"falling_deep"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"final_revelation"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"final_revelation"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"foresight"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"foresight"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"frost_step"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"frost_step"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"glimmer"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"glimmer"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"grace_axe"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"grace_axe"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"grave_tablet"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"grave_tablet"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"gu_poison"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"gu_poison"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"gyre"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"gyre"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"heart_vein"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"heart_vein"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"hex_belt"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"hex_belt"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"huilan"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"huilan"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"hush"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"hush"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"illusion"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"illusion"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"immolate"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"immolate"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"indwell"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"indwell"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"iridescent"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"iridescent"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"late_court"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"late_court"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"late_dusk"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"late_dusk"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"lethe_shore"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"lethe_shore"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"lianshi"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"lianshi"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"liaoyuan"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"liaoyuan"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"lightless_sea"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"lightless_sea"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"lone_walk"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"lone_walk"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"long_blessing"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"long_blessing"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"long_night"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"long_night"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"long_wish"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"long_wish"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"lucid_dream"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"lucid_dream"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"lucid_illusion"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"lucid_illusion"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"mana_crystal"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"mana_crystal"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"mana_helm"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"mana_helm"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"mana_plate"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"mana_plate"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"mirage"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"mirage"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"mirrored_scene"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"mirrored_scene"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"night_bind"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"night_bind"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"no_return"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"no_return"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"oath_victory"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"oath_victory"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"other_shore"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"other_shore"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"palette"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"palette"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"profile"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"profile"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"pyre"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"pyre"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"rainbow"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"rainbow"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"refrain"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"refrain"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"remelt"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"remelt"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"renew_fire"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"renew_fire"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"sacred_relic"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"sacred_relic"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"sacrifice"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"sacrifice"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"sail"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"sail"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"self_mind"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"self_mind"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"skyfire"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"skyfire"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"stance"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"stance"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"star_burial"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"star_burial"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"star_weave"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"star_weave"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"stop_needle"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"stop_needle"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"styx_walk"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"styx_walk"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"sunken_weight"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"sunken_weight"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"surge_ebb"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"surge_ebb"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"throe"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"throe"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"thunderclap"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"thunderclap"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"tide_fold"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"tide_fold"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"tiejili"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"tiejili"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"triad"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"triad"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"twilight"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"twilight"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"verdict"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"verdict"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"wake_bell"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"wake_bell"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"wind_ontheground"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"wind_ontheground"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"withered_garden"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"withered_garden"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"world_parting"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"world_parting"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"wound_stack"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"wound_stack"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"wound_stitch"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"wound_stitch"}]

execute store result score #olc_t zx.meta run clear @s *[minecraft:custom_data~{ol:"zhuzu"}] 0
scoreboard players operation #olc_n zx.meta += #olc_t zx.meta
execute if score #olc_t zx.meta matches 1.. run clear @s *[minecraft:custom_data~{ol:"zhuzu"}]

execute if score #olc_n zx.meta matches 0 run tellraw @s [{"text":"背包里没有幽灵超限物品。","color":"gray"}]
execute if score #olc_n zx.meta matches 1.. run tellraw @s [{"text":"已清除 ","color":"green"},{"text":"幽灵超限物品 ×","color":"gray"},{"score":{"name":"#olc_n","objective":"zx.meta"},"color":"yellow"}]
