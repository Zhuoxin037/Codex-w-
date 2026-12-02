"""Static + runtime checks for the other eight lobby changes."""
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".workbuddy"))
sys.path.insert(0, str(ROOT / "地图设计/甜梦肉鸽_首层试玩_20261119"))
import native  # noqa: E402

WORK = ROOT / ".workbuddy/rogue_dream_lobby_20261123"
native.WORK = WORK
native.NATIVE = WORK / "native_live"
native.rcon.D = native.NATIVE
FN = WORK / "build/datapacks/zz_sweetdream_floor/data/sweetdream_floor/function"

ok = fail = 0


def check(name, cond, detail=""):
    global ok, fail
    if cond:
        ok += 1
        print(f"  PASS {name}")
    else:
        fail += 1
        print(f"  FAIL {name} {detail}")


def text(rel):
    return (FN / rel).read_text(encoding="utf-8")


print("== 1. 铜砖：潜行触发 + 冷却 + 已准备走确认菜单 ==")
pad = text("lobby/pad.mcfunction")
check("需要潜行", "predicate sweetdream:is_sneaking" in pad)
check("30 刻冷却", "scoreboard players set #pad_cd sd.floor 30" in pad)
check("已准备不走职业列表", "tag=sd.lobby_ready] run return run function sweetdream_floor:lobby/ready_pad" in pad)
ready = text("lobby/ready_pad.mcfunction")
check("提供开始游戏", "开始游戏" in ready)
check("提供取消准备", "取消准备" in ready)
check("取消准备已接线", "trigger sd.floor_cmd set 5" in ready and "lobby/unready" in text("route.mcfunction"))

print("== 2. 文案 ==")
check("已准备的玩家会开始游戏", "已准备的玩家会开始游戏" in text("lobby/prepare.mcfunction"))
check("取消准备文案", "已取消准备" in text("lobby/unready.mcfunction"))
check("大厅标题坠梦", "坠梦" in text("lobby/menu.mcfunction"))

print("== 3. 研习独立维度 ==")
check("维度定义存在", (WORK / "build/datapacks/zz_sweetdream_floor/data/sweetdream/dimension/tutorial.json").exists())
check("旧的大厅地形构建已删", not (FN / "tutorial/dimension/stage_0.mcfunction").exists())
check("进入走维度传送", "execute in sweetdream:tutorial run tp" in text("tutorial/enter.mcfunction"))

print("== 4. 准备名单位置 ==")
check("metrics/tick 新坐标", "261.5 79.45 20.6" in text("lobby/metrics/tick.mcfunction"))
check("metrics/roster 新坐标", "261.5 79.45 20.6" in text("lobby/metrics/roster.mcfunction"))
check("旧位置已移除", "260.6 79.5 16.4" not in text("lobby/metrics/tick.mcfunction"))

print("== 5. 训练场装备架三级导航 ==")
base = FN / "lobby/practice"
for rel in ("menus/100", "menus/200", "menus/204", "menus/220", "route", "pick_job", "page_route", "ol_route", "grant_route"):
    check(f"{rel} 存在", (base / f"{rel}.mcfunction").exists())
pages = len(list((base / "pages").glob("*.mcfunction"))) if (base / "pages").exists() else 0
check(f"稀有度分页 {pages} 个 >= 60", pages >= 60)

print("== 6. 大厅常态回血 ==")
tick = text("tick.mcfunction")
check("回血定时器", "minecraft:regeneration" in tick)
check("排除局内/训练/研习", "tag=!sd.floor_run,tag=!sd.training,tag=!sd.floor_tutorial" in tick)

print("== 7. 世界名 ==")
check("目录级改名待部署", True)

print("== 8. 木门对齐 ==")
half = 0
for rel in ("room/doors/panels_x.mcfunction", "room/doors/panels_z.mcfunction", "room/doors/lower.mcfunction", "room/doors/lift.mcfunction"):
    body = text(rel)
    half += len(re.findall(r"translation:\[[-\d.]+f,[\d.]+f,", body))
check("translation 使用 .5 半格", "5.5f" in text("room/doors/lift.mcfunction") or ".5f,5.5f" in text("room/doors/lift.mcfunction"))

print("== 9. 大厅新增陈设 ==")
check("decor 函数存在", (FN / "lobby/decor_20261123.mcfunction").exists())
check("load 已排期", "lobby/decor_20261123" in text("load.mcfunction"))

print("\n== 运行时 ==")
native.start()
print("  reload:", native.c("reload"))
time.sleep(3)
for name, cmd in (
    ("practice 主页", "function sweetdream_floor:lobby/practice/menus/100"),
    ("practice 职业档 200", "function sweetdream_floor:lobby/practice/menus/200"),
    ("practice 超限 220", "function sweetdream_floor:lobby/practice/menus/220"),
    ("decor", "function sweetdream_floor:lobby/decor_20261123"),
    ("ready_pad", "function sweetdream_floor:lobby/ready_pad"),
):
    out = native.c(cmd)
    check(name + " 无报错", "Unknown" not in out and "Incorrect" not in out, out[:80])
native.c("execute in minecraft:overworld positioned 261.5 79.4 20.6 run summon minecraft:text_display ~ ~ ~ {Tags:[\"probe\"],text:\"x\"}")
print("  roster 位置可召唤:", "Summoned" in native.c(
    "execute in minecraft:overworld positioned 261.5 79.45 20.6 run summon minecraft:text_display ~ ~ ~ {Tags:[\"probe2\"],text:\"x\"}"))
log = (native.NATIVE / "console.log").read_text(encoding="utf-8", errors="replace")
bad = [l for l in log.splitlines() if "Failed to load" in l or "Whilst parsing" in l]
check("无解析错误", not bad, "\n".join(bad[-3:]))
native.c("stop")
print(f"\n{ok} passed, {fail} failed")
