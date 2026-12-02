# ============================================================
# fallendream:equip/fx/lethe_shore/vig_on —— 「残念」屏罩: 在眼前生成一层紫黑压边
# ------------------------------------------------------------
# 【谁调用它】equip/fx/lethe_shore/vig_keep(发现屏罩丢了就补一个)
# 【执行者】玩家   【位置】眼睛高度
# 【★ 为什么用 text_display 而不是 item_display ★】
#   · see_through:1b 关掉深度测试 ⇒ 墙/生物挡不住这块"贴在眼前的画"。
#   · 文字着色器对 alpha=0 直接 discard ⇒ 中心透明区**不写深度**;
#     半透明方块层会写深度, 一旦写进去, 之后画的粒子(技能特效)会被整片裁掉
#     —— 那会变成"满屏空掉", 不是压边。
# 【字形】资源包 fallendream:vignette 的 U+E200, 贴图 512x288(16:9)。
# 【尺寸口径】text_display 按 0.025 格/字体像素 渲染(本包 tag/icon 同一口径) ⇒
#   288 px * 0.025 = 7.2 格/scale1。要在眼前 0.5 格处铺满 70° 视野(高 0.7002 格)
#   => scale = 0.0973, 再留 8% 余量取 0.105, 免得转视角时边缘露底。
#   ★ 玩家改过 FOV(默认 70)时这个余量会偏大/偏小: FOV 越大, 压边越往里收(仍可见)。
# 【垂直补偿】字形整体画在基线之上(288 px) ⇒ 视觉中心比实体原点高 3.6 格*scale
#   ⇒ translation.y = -0.37 拉回视野正中。
# 【teleport_duration】0 = 每刻硬贴, 不做插值(插值会慢半拍, 转视角时看得出飘)。
# ============================================================
execute at @s anchored eyes run summon minecraft:text_display ^ ^ ^0.5 {Tags:["zx.lt_vig"],billboard:"center",see_through:1b,shadow:0b,background:0,default_background:0b,line_width:1000,view_range:1.0f,teleport_duration:0,brightness:{block:15,sky:15},transformation:{translation:[0.0f,-0.37f,0.0f],scale:[0.105f,0.105f,0.105f],left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f]},text:{text:"",font:"fallendream:vignette"}}
