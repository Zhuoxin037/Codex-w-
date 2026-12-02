# 拾星 「星点」每秒视觉  【执行者】星体 item_display
# item_display 是静态模型，没有 tick 能力；靠这里每秒补一层光柱 + 金色星尘，
# 让星点在远处/夜里也能一眼看到（原来只有一个 marker，肉眼零可见）。
particle minecraft:end_rod ~ ~ ~ 0.06 0.4 0.06 0.012 4 normal
particle minecraft:dust{color:[1.0,0.86,0.45],scale:0.7} ~ ~ ~ 0.3 0.35 0.3 0.0 8 normal
