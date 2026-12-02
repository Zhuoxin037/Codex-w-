# ============================================================
# fallendream:equipment/sword/aftersound/form1 —— 余响: 登记一个 1 秒的术阵(超限窗口内补阵)
# ------------------------------------------------------------
# 【执行者】歌者本人(需要 zx:data self.uuid)
# 【满位就自然失败】formation/create 在 3 个槽位占满时返回 success:0, 这里不报错、
#   也不重试 —— 对应原文"若自身有空余术阵则……召唤"。
# ============================================================

data modify storage manacore:in arg set value {uuid:"",id:"fallendream:aftersound",type:"singer",duration_seconds:1.0}
data modify storage manacore:in arg.uuid set from storage zx:data self.uuid
function manacore:api/formation/create
execute if data storage manacore:out r{success:1b} at @s run particle minecraft:enchant ~ ~1 ~ 0.5 0.3 0.5 0.02 6 normal
