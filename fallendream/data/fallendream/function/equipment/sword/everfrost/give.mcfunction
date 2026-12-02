# ============================================================
# fallendream:equipment/sword/everfrost/give —— 给一件「永霜」（剑）
# ------------------------------------------------------------
# 【custom_data】
#   "everfrost" -> 装备 id, 进度 / 被动判定靠它认人
#   ★ 判定一律写成 custom_data~{zx:["everfrost"]}(部分匹配 + 独有标记)
#   ★ 语义标签 = custom_data.tags(批 A; 词表/逐件表见 .workbuddy/_tags_data.py)
# 【数值要和 cast 对上】魔力 200 / 冷却 30 秒 / 冰冻半径 5 / 最多 8 个 / 3 秒 /
#   结束伤害 ×0.1（吃**当前剩余魔力值**, 不是上限）。
#
# 【这个文件是生成的】改描述/数值请改 .workbuddy/_gen_batch6.py 再重跑,
#   然后跑 `python .workbuddy/lore_fmt.py --write` 让规范器重新折行。
# ============================================================
give @s diamond_sword[item_model="fallendream:everfrost",item_name={text:"永霜",bold:true,color:aqua},lore=[{"text":"精器 · 剑 · 通用","color":"aqua","bold":true,"italic":false},{"text":" ","italic":false},{"text":"✦ 主动技能","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"200","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"冷却 ","color":"gray"},{"text":"30 秒","color":"yellow"}]},{"text":" ","italic":false},{"text":"选中自身 5 格内的 8 个生物，先使其中","color":"gray","italic":false},{"text":"离自身最近的一个附加「渊海」，再冰冻","color":"gray","italic":false},{"text":"选中的生物 3 秒。冰冻结束后，对这些生","color":"gray","italic":false},{"text":"物造成自身当前剩余魔力值 ×0.1 的伤害。","color":"gray","italic":false}],unbreakable={},custom_data={zx:["everfrost","sword","itemreplace"],rarity:"t3",skill:"fallendream:everfrost",tags:["cur_mana","freeze","debuff"]},consumable={animation:"none",consume_seconds:0,has_consume_particles:false,sound:"block.bamboo_wood_button.click_off"},tooltip_display={hidden_components:["unbreakable"]}]
