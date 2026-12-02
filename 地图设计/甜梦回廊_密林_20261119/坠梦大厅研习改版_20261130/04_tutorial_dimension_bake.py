"""Rewrite tutorial dimension plumbing: bake the room into sweetdream:tutorial, clear the hall copy."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NS = ROOT / ".workbuddy/rogue_dream_lobby_20261123/build/datapacks/zz_sweetdream_floor/data/sweetdream_floor/function"


def write(rel, body):
    p = NS / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body.rstrip() + "\n", encoding="utf-8")
    print("wrote", rel)


# 房间实际包围盒（自区域文件实测）：墙 x-111/-79、z32/64，地板 y89，顶 y104
SRC = "-111 89 32 -79 104 64"
BUNKER = "600 -40 0"
BUNKER_END = "632 -25 32"

write("tutorial/dimension/request.mcfunction", """
# 首次载入时把演示室烘焙进独立维度；完成后 tutorial_dim 置位，之后直接跳过。
execute if data storage sweetdream_floor:run {tutorial_dim:1b} run return 0
execute in minecraft:overworld run forceload add -111 32 -79 64
execute in minecraft:overworld run forceload add 600 0 632 32
execute in sweetdream:tutorial run forceload add -111 32 -79 64
schedule function sweetdream_floor:tutorial/dimension/build 1s replace
""")

write("tutorial/dimension/build.mcfunction", f"""
# 1. 等三处区块就绪（主世界房间、主世界隐藏源、教学维度目标）
execute if data storage sweetdream_floor:run {{tutorial_dim:1b}} run return 0
execute in minecraft:overworld unless loaded -111 89 32 run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace
execute in minecraft:overworld unless loaded -79 104 64 run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace
execute in minecraft:overworld unless loaded {BUNKER_END} run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace
execute in sweetdream:tutorial unless loaded -111 89 32 run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace
execute in sweetdream:tutorial unless loaded -79 104 64 run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace

# 2. 把大厅里的原件留存到主世界地下（y=-40，玩家到不了），作为重建源
execute unless data storage sweetdream_floor:run {{edu_src:1b}} in minecraft:overworld run clone {SRC} {BUNKER} replace force
execute unless data storage sweetdream_floor:run {{edu_src:1b}} run data modify storage sweetdream_floor:run edu_src set value 1b

# 3. 建进教学维度
clone from minecraft:overworld {BUNKER} {BUNKER_END} to sweetdream:tutorial -111 89 32 replace force

# 4. 补齐大厅里原本敞开的东、西立面与顶棚
execute in sweetdream:tutorial run fill -111 93 32 -111 103 64 minecraft:tinted_glass
execute in sweetdream:tutorial run fill -79 93 32 -79 103 64 minecraft:tinted_glass
execute in sweetdream:tutorial run fill -111 104 32 -79 104 64 minecraft:tinted_glass

# 5. 清掉大厅里的这一份，地面还原成苔藓
execute in minecraft:overworld run fill -111 90 32 -79 103 64 minecraft:air
execute in minecraft:overworld run fill -111 89 32 -79 89 64 minecraft:moss_block
execute in minecraft:overworld run kill @e[type=minecraft:text_display,tag=sd.edu_layout]

# 6. 讲台、按钮与提示牌
execute in sweetdream:tutorial positioned -99 90 48 run function sweetdream_floor:tutorial/stage/build

data modify storage sweetdream_floor:run tutorial_dim set value 1b
execute in minecraft:overworld run forceload remove -111 32 -79 64
execute in minecraft:overworld run forceload remove 600 0 632 32
execute in sweetdream:tutorial run forceload remove -111 32 -79 64
""")

for i in range(4):
    p = NS / f"tutorial/dimension/stage_{i}.mcfunction"
    if p.exists():
        p.unlink()
        print("removed", p.name)
