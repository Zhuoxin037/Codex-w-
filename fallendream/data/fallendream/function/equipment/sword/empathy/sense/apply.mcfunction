# ============================================================
# fallendream:equipment/sword/empathy/sense/apply —— 给本轮反击名单全体附「感官」
# ------------------------------------------------------------
# 【谁调用它】profession/twin/reflect(圈好 zx.j_ref 之后、打伤害之前)
# 【★ 必须排在打伤害之前 ★】反击可能把目标打死, 死了就挂不上「感官」了。
# ============================================================

execute as @e[tag=zx.j_ref,distance=0..] run function fallendream:equipment/sword/empathy/sense/apply_one
