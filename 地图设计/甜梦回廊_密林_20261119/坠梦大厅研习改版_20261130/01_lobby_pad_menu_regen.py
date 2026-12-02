"""Apply lobby, text, regen, roster and door fixes to the staged save copy."""
import json
from pathlib import Path

BUILD = Path(__file__).resolve().parents[2] / ".workbuddy/rogue_dream_lobby_20261123/build"
FUNC = BUILD / "datapacks/zz_sweetdream_floor/data/sweetdream_floor/function"
NAME = "坠梦"
PAD = "minecraft:waxed_oxidized_cut_copper"


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def edit(path, *pairs):
    body = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in body:
            raise SystemExit(f"missing in {path.name}: {old[:80]}")
        body = body.replace(old, new)
    path.write_text(body, encoding="utf-8")


def click(label, code, color="gold"):
    return {"text": f"[{label}]", "color": color,
            "click_event": {"action": "run_command",
                            "command": f"/trigger sd.floor_cmd set {code}"}}


def raw(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def soft(path, old, new=None):
    if new is None:
        old, new = old
    body = path.read_text(encoding="utf-8")
    if new in body:
        return
    if old not in body:
        raise SystemExit(f"missing in {path.name}: {old[:60]}")
    path.write_text(body.replace(old, new), encoding="utf-8")


def lobby():
    # 1) 铜砖：潜行才弹菜单，已准备时只给开始/取消；冷却避免连刷。
    write(FUNC / "lobby/pad.mcfunction", [
        "tag @s add sd.floor_pad",
        "execute unless predicate sweetdream:is_sneaking run return 0",
        "execute unless score #pad_cd sd.floor matches 0 run return 0",
        "scoreboard players set #pad_cd sd.floor 30",
        "execute if entity @s[tag=sd.lobby_ready] run return run function sweetdream_floor:lobby/ready_pad",
        "function sweetdream_floor:lobby/menu",
    ])
    write(FUNC / "lobby/ready_pad.mcfunction", [
        f"tellraw @s {{\"text\":\"已准备。按开始游戏带所有人出发，或取消准备。\",\"color\":\"green\"}}",
        "tellraw @s " + raw([click("开始游戏", 4), {"text": "    "}, click("取消准备", 5, "gray")]),
    ])
    write(FUNC / "lobby/menu.mcfunction", [
        "tellraw @s " + raw([{"text": f"{NAME}   ", "color": "aqua", "bold": True},
                             click("甜梦研习", 2, "light_purple")]),
        "execute unless entity @s[x=251,y=76,z=10,dx=14,dy=7,dz=12] run return run "
        "tellraw @s {\"text\":\"潜行踩上篝火旁的铜砖打开菜单；小径右侧通往训练场。\",\"color\":\"gray\"}",
        "tellraw @s {\"text\":\"选择职业即完成准备。潜行踩铜砖可再次确认。\",\"color\":\"gold\"}",
        "tellraw @s " + raw([p for i, job in enumerate(("我", "魔导士", "狂徒", "歌者", "同生"), 10)
                             for p in (click(job, i), {"text": "  "})]),
    ])
    write(FUNC / "lobby/prepare.mcfunction", [
        "execute unless dimension minecraft:overworld run return 0",
        "execute unless entity @s[x=251,y=76,z=10,dx=14,dy=7,dz=12] run return run "
        "tellraw @s {\"text\":\"请到篝火旁选择职业。\",\"color\":\"gray\"}",
        "scoreboard players operation @s sd.lobby_job = #input sd.floor",
        "tag @s add sd.lobby_ready",
        "tellraw @s {\"text\":\"已准备。已准备的玩家会开始游戏；潜行踩铜砖可再确认或取消。\",\"color\":\"green\"}",
        "tellraw @s " + raw([click("开始游戏", 4), {"text": "    "}, click("取消准备", 5, "gray")]),
    ])
    write(FUNC / "lobby/unready.mcfunction", [
        "tag @s remove sd.lobby_ready",
        "tellraw @s {\"text\":\"已取消准备。潜行踩铜砖可重新选择职业。\",\"color\":\"gray\"}",
    ])
    soft(FUNC / "lobby/camp.mcfunction", "请到篝火旁准备入梦。", "请到篝火旁准备。")
    # 2) 教学维度不被当成“离开大厅”踢回；铜砖冷却与大厅回血放进主 tick。
    soft(FUNC / "lobby/player_tick.mcfunction",
         ("execute unless dimension minecraft:overworld run return run function sweetdream_floor:lobby/back",
          "execute unless dimension minecraft:overworld unless dimension sweetdream:tutorial "
          "run return run function sweetdream_floor:lobby/back"))
    soft(FUNC / "tick.mcfunction",
         ("execute in minecraft:overworld run function sweetdream_floor:lobby/metrics/tick",
          "execute in minecraft:overworld run function sweetdream_floor:lobby/metrics/tick\n"
          "execute if score #pad_cd sd.floor matches 1.. run scoreboard players remove #pad_cd sd.floor 1\n"
          "scoreboard players add #lobby_regen sd.floor 1\n"
          "execute if score #lobby_regen sd.floor matches 40.. run scoreboard players set #lobby_regen sd.floor 0\n"
          "execute if score #lobby_regen sd.floor matches 0 run effect give "
          "@a[tag=!sd.floor_run,tag=!sd.training,tag=!sd.floor_tutorial] minecraft:regeneration 3 1 true"))
    # 3) 准备名单挪到营地南侧空地。
    old_pos = "positioned 260.6 79.5 16.4"
    new_pos = "positioned 261.5 79.45 20.6"
    path = FUNC / "lobby/metrics/tick.mcfunction"
    if old_pos in path.read_text(encoding="utf-8"):
        edit(path, (old_pos, new_pos))
    edit(FUNC / "lobby/metrics/roster.mcfunction",
         ("summon minecraft:text_display 260.6 79.5 16.4",
          "summon minecraft:text_display 261.5 79.45 20.6"))
    write(FUNC / "lobby/metrics/roster_move.mcfunction", [
        "execute positioned 260.6 79.5 16.4 run kill @e[type=minecraft:text_display,tag=sd.camp_roster,distance=..1]",
        "data modify storage sweetdream_floor:lobby_metrics roster_moved set value 1b",
    ])
    edit(FUNC / "lobby/metrics/tick.mcfunction",
         ("scoreboard players add #roster_poll sd.lobby_stats 1",
          "execute unless data storage sweetdream_floor:lobby_metrics {roster_moved:1b} "
          "run function sweetdream_floor:lobby/metrics/roster_move\n"
          "scoreboard players add #roster_poll sd.lobby_stats 1"))


def doors():
    # block_display 以实体位置为方块中心；补 0.5 让门板与门洞方块对齐。
    for name in ("panels_x", "panels_z"):
        path = FUNC / f"room/doors/{name}.mcfunction"
        rows = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("summon minecraft:block_display"):
                rows.append(line)
                continue
            head, _, tail = line.partition("transformation:{translation:[")
            tx, ty, tz = tail.split("]", 1)[0].split(",")
            rest = tail.split("]", 1)[1]
            def bump(v):
                value = float(v.rstrip("f"))
                return f"{value if value % 1 else value + 0.5:.1f}f"
            rows.append(f"{head}transformation:{{translation:[{bump(tx)},{bump(ty)},{bump(tz)}]{rest}")
        write(path, rows)
    for name in ("lower", "lift"):
        path = FUNC / f"room/doors/{name}.mcfunction"
        body = path.read_text(encoding="utf-8")
        if name == "lower":
            for i in range(5):
                body = body.replace(f"translation[1] set value {i}.0f",
                                    f"translation[1] set value {i}.5f")
        else:
            body = body.replace("translation:[0.0f,5.0f,0.0f]", "translation:[0.0f,5.5f,0.0f]")
        path.write_text(body, encoding="utf-8")


def labels():
    # 大厅标牌：开始游戏加上潜行提示。
    path = FUNC / "lobby/expansion/build_loaded.mcfunction"
    edit(path,
         ('text:{"text":"开始游戏","color":"gold","bold":true}',
          'text:{"text":"开始游戏 · 潜行","color":"gold","bold":true}'))


if __name__ == "__main__":
    lobby()
    doors()
    labels()
    print("core patches applied")
