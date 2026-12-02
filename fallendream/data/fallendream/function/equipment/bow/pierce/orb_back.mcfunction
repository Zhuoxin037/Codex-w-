# ============================================================
# fallendream:equipment/bow/pierce/orb_back —— 穿孔：消耗「噬心」并返还本次的法球
# ------------------------------------------------------------
# 【谁调用它】pierce/one ③.5（执行者仍是射手玩家）
# 【文案（2026-11-27 联动稿）】
#   "箭矢命中第一个附有「噬心」的生物时，消耗其「噬心」，返还本次消耗的法球。"
# 【★ 为什么在这里收门控 ★】一轮只能兑现一次 —— 走廊里后面还有带噬心的也不返第二颗。
#   #pi_orb 由 fire ④ 复位、这里置 1。
# 【★ 法球增减要走 eagle_hat 的两个钩子 ★】法球是被"鹰帽"这类装备监听的资源，
#   直接改 zx.j_orb 会漏掉那些按数量联动的被动（shot ③ 扣球时也是这么成对调的）。
# ============================================================

scoreboard players set #pi_orb zx.meta 1

# ① 返还 1 个普通法球
function fallendream:equipment/armor/eagle_hat/orb_before
scoreboard players add @s zx.j_orb 1
function fallendream:equipment/armor/eagle_hat/orb_after

# ② 消耗掉那只的「噬心」（走廊里当前结算的那只）
execute as @e[tag=zx.pi_cur,distance=0..,limit=1] run function fallendream:tag/unmark {target:"@s",mark:"shixin"}

# ③ 表现：箭头回吸一下
particle minecraft:enchant ~ ~1 ~ 0.5 0.5 0.5 0.1 12 normal
playsound minecraft:entity.experience_orb.pickup player @a ~ ~ ~ 0.7 1.5
