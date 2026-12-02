# 沉溺忘川彼岸 · 残念期间的身周紫黑雾（配 darkness 用）
# 调用：execute at @s rotated ~ 0 run function fallendream:equip/fx/lethe_shore/vignette
# 做法：以眼睛高度为中心、半径 1.5 格的一圈暗紫 dust（两层，错开角度），
#   外层更淡更大 —— darkness 负责"压暗屏幕"，这一圈负责"紫"。
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^1.5000 ^1.1500 ^0.0000 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^1.2990 ^1.1500 ^0.7500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^0.7500 ^1.1500 ^1.2990 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^0.0000 ^1.1500 ^1.5000 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^-0.7500 ^1.1500 ^1.2990 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^-1.2990 ^1.1500 ^0.7500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^-1.5000 ^1.1500 ^0.0000 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^-1.2990 ^1.1500 ^-0.7500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^-0.7500 ^1.1500 ^-1.2990 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^0.0000 ^1.1500 ^-1.5000 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^0.7500 ^1.1500 ^-1.2990 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.30,0.10,0.42],scale:1.55} ^1.2990 ^1.1500 ^-0.7500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^1.6500 ^1.0500 ^0.6800 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^0.6800 ^1.0500 ^1.6500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^-0.6800 ^1.0500 ^1.6500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^-1.6500 ^1.0500 ^0.6800 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^-1.6500 ^1.0500 ^-0.6800 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^-0.6800 ^1.0500 ^-1.6500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^0.6800 ^1.0500 ^-1.6500 0.02 0.02 0.02 0 2 normal @a[distance=..24]
particle minecraft:dust{color:[0.16,0.05,0.24],scale:1.85} ^1.6500 ^1.0500 ^-0.6800 0.02 0.02 0.02 0 2 normal @a[distance=..24]
