# ============================================================
# fallendream:equipment/staff/stop_needle/give —— 给一件「停针」（史诗 · 法杖）
# ------------------------------------------------------------
# 【custom_data】
#   "stop_needle" -> 装备 id, 进度 / 被动判定靠它认人
#   ★ 判定一律写成 custom_data~{zx:["stop_needle"]}(部分匹配 + 独有标记)
#   ★ 语义标签 = custom_data.tags(词表/逐件表见 .workbuddy/_tags_data.py)
# 【描述构成】✦ 普攻 ｜ ✦ 主动技能
# 【底材】recovery_compass（未分档：这类装备的底物没有材质档）
#
# 【这个文件是生成的】改描述请改 .workbuddy/_gen_batch18.py 的 LORE、改标签请改
#   .workbuddy/_tags_data.py，然后重跑本生成器 + `python .workbuddy/lore_fmt.py --write`。
# 【外观】★ 尚未做 —— 所以**故意不挂 item_model**。挂上会指向不存在的
#   assets/fallendream/items/stop_needle.json ⇒ 紫黑方块且零日志（坑 195）。
#   补外观的顺序：_gen_late_icons.py 出贴图 -> _gen_late_rp.py 接线 -> 本文件 MODEL=True。
# ============================================================
give @s recovery_compass[item_name={text:"停针",bold:true,color:light_purple},lore=[{"text":"精器 · 法杖 · 通用","color":"aqua","bold":true,"italic":false},{"text":" ","italic":false},{"text":"✦ 普攻","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"60","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"伤害 ","color":"gray"},{"text":"自身最大魔力值 ×0.02","color":"yellow"}]},{"text":" ","italic":false},{"text":"✦ 主动技能","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"260","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"冷却 ","color":"gray"},{"text":"45 秒","color":"yellow"}]},{"text":" ","italic":false},{"text":"从自身 5 格内选中最多 5 个生物，优先","color":"gray","italic":false},{"text":"选有「白昼梦」的生物，再按距离选取。","color":"gray","italic":false},{"text":"选中至少 3 个时，使它们时停 2 秒，每","color":"gray","italic":false},{"text":"个目标使自身全部技能的冷却减少 2 秒，","color":"gray","italic":false},{"text":"最多减少 10 秒。少于 3 个时，自身只获","color":"gray","italic":false},{"text":"得 3 秒迅捷Ⅱ。","color":"gray","italic":false}],unbreakable={},custom_data={zx:["stop_needle","staff","itemreplace"],rarity:"t3",skill:"fallendream:stop_needle",tags:["timestop","cd_down","max_mana"]},consumable={animation:"none",consume_seconds:0,has_consume_particles:false,sound:"block.bamboo_wood_button.click_off"},tooltip_display={hidden_components:["unbreakable"]},max_stack_size=1]
