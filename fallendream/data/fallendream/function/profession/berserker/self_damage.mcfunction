$damage @s $(amount) fallendream:true_damage

# 侧锋(2026-12-02): 职业自伤之后记录"准星位置的那只生物"4 秒。
#   ★ 穿不穿侧锋都记(穿不穿是 on_hit 的事) —— 记一次很便宜, 省得两处判装备。
function fallendream:equipment/armor/side_edge/record
