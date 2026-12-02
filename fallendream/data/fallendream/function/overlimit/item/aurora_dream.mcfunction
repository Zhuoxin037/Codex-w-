# ============================================================
# fallendream:overlimit/item/aurora_dream —— 给一块「超限·极光与幻梦」
# ------------------------------------------------------------
# 【custom_data】ol_aurora_dream : 进度 advancement/overlimit/aurora_dream 靠它认"右键用掉了哪块"。
# 【底座】recovery_compass + custom_model_data 144(编号表见 assets/minecraft/items/recovery_compass.json)。
# 【★ 2026-12-02 重建 ★】这 8 块在 11-20 的 99 件裁决里被整批删掉, 现按用户
#   11-19 亲写手稿恢复; 描述正文 = 手稿原文, 未改一个字。
# ============================================================

give @s recovery_compass[max_stack_size=1,item_name={text:"超限·极光与幻梦",bold:true,color:light_purple},custom_model_data={floats:[144.0f]},lore=[{"text":"✦ 超限石","color":"gold","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"适用于 ","color":"gray"},{"text":"极光与幻梦","color":"blue"},{"text":"   ·   ","color":"dark_gray"},{"text":"前置 ","color":"gray"},{"text":"尚未超限","color":"aqua"}]},{"text":" ","italic":false},{"text":"敲入后极光与幻梦更名为「超限·极光与幻","color":"gray","italic":false},{"text":"梦」，基础属性变为：","color":"gray","italic":false},{"text":" ","italic":false},{"text":"✦ 主动技能","color":"gray","bold":true,"italic":false},{"text":"","italic":false,"extra":[{"text":"魔力 ","color":"gray"},{"text":"800","color":"aqua"},{"text":"   ·   ","color":"dark_gray"},{"text":"冷却 ","color":"gray"},{"text":"150 秒","color":"yellow"}]},{"text":"使用后时停自身 8 格内全部附有","color":"gray","italic":false},{"text":"「白昼梦」效果的生物，持续 12 秒。期","color":"gray","italic":false},{"text":"间对每对本武器时停的生物造成 3 次伤害","color":"gray","italic":false},{"text":"则使其时停时间 +1 秒，且其受到一次相","color":"gray","italic":false},{"text":"当于自身最大魔力值 ×0.12 点固定真实伤","color":"gray","italic":false},{"text":"害，最多触发 8 次。","color":"gray","italic":false}],custom_data={zx:["ol_aurora_dream"]},consumable={animation:"none",consume_seconds:0,has_consume_particles:false,sound:"block.bamboo_wood_button.click_off"}]
