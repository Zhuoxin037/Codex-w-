# ============================================================
# fallendream:equipment/axe/anion/chain —— 负离子: 带「渊海」的目标引出一道链雷
# ------------------------------------------------------------
# 【谁调用它】anion/cast ⑦.5（`as 带渊海的目标` 逐个调用）
# 【执行者】**被雷劈到的那只生物**（不是玩家）
# 【文案（2026-11-27 联动稿）】
#   "若目标附有「渊海」，且其 4 格内还有其他生物，则消耗其「渊海」，
#    并对其中最近的一个再释放一道闪电，造成相同的伤害。"
# 【★ 消耗的时机 ★】"且其 4 格内还有其他生物" 是消耗的前提 —— 4 格内没有别人
#   就不摘，免得白烧一个标签却什么也没换来。所以判断放在这里，不在 cast。
# 【★ 名字写进 zx.an_chain ★】链雷的实际落点/伤害由 cast 以**玩家身份**统一结算
#   （/damage 要 by 施法者才记击杀），这里只负责"点谁"。
# ============================================================

# ① 4 格内还有别的生物吗（distance=0.1..4 天然排除自己）
execute unless entity @e[type=!#fallendream:no_damage,distance=0.1..4] run return 0

# ② 点最近的那一只作为链雷落点
tag @e[type=!#fallendream:no_damage,distance=0.1..4,sort=nearest,limit=1] add zx.an_chain

# ③ 消耗「渊海」（走通用接口，修饰符一起撤）
function fallendream:tag/unmark {target:"@s",mark:"yuanhai"}

# ④ 表现：从这只身上抽一条电弧出去的观感
particle minecraft:electric_spark ~ ~1 ~ 0.5 0.6 0.5 0.05 10 normal
