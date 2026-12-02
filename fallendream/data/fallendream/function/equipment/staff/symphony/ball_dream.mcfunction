# ============================================================
# fallendream:equipment/staff/symphony/ball_dream —— 交响: 给命中者附「白昼梦」(宏)
# ------------------------------------------------------------
# 【谁调用它】symphony/ball_hit 第 ② 步(`with entity @s data`, @s = 法球)
# 【宏参数】u0..u3 = 球的释放者 UUID 四个整数(ball/fire 第 ② 步写好的)
# 【为什么要反查】tag/mark 的第 ① 步要拿 @s 判"施加者是不是玩家"来攒「回光」;
#   命中那一刻 @s 是法球, 直接调就变成"没有施加者"(回光永远攒不到)。
#   反查用 lib/u_by(计分项比 4 个整数, 零 NBT —— 反查玩家是卡顿第一因, 见其头部)。
# 【★ 每个用到它的命令前面都要重新灌一次入参 ★】lib/u_by 的约定: 中间任何嵌套
#   调用都可能改写 zx:work ub。这里只有一对, 灌一次就够。
# ============================================================

$data modify storage zx:work ub set value {u0:$(u0),u1:$(u1),u2:$(u2),u3:$(u3)}
function fallendream:lib/u_by
#   ★ 目标选择器里**不能写 distance=..N** —— 进到这一行时 @s 已经换成释放者玩家,
#     distance 会按"玩家到目标的距离"算, 而 zx.ball_hit 挂在命中点附近的生物身上。
#     选择器默认就在执行者所在维度里搜, 所以裸标签既不会跨维度、也不会漏。
execute as @a[tag=zx.ub,limit=1] run function fallendream:tag/mark {target:"@e[tag=zx.ball_hit]",mark:"dream"}
