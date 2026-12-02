# ============================================================
# fallendream:equipment/sword/sacrifice/mark —— 牺牲: 给命中的那只附「噬心」(宏叶子)
# ------------------------------------------------------------
# 【谁调用它】sacrifice/hit(`with storage zx:victim context`)
# 【为什么单独一个文件】hit 是被 internal/attack/dispatch **无参**调用的;
#   宏行写在 hit 里拿不到参数会整段跳过(零日志, check 规则"调宏函数却忘了 with"
#   就是抓这个)。所以把唯一那行带 $(vx_uuid) 的挪到这个叶子, 由 hit 显式传参。
# 【宏参数】vx_uuid = 本次命中的生物 UUID 字符串(lib/victim 精确归属的产物)
# ============================================================

$execute if entity $(vx_uuid) run function fallendream:tag/mark {target:"$(vx_uuid)",mark:"shixin"}
