"""Lobby dressing plus the world display name."""
import gzip
import json
from pathlib import Path

BUILD = Path(__file__).resolve().parents[2] / ".workbuddy/rogue_dream_lobby_20261123/build"
FLOOR = BUILD / "datapacks/zz_sweetdream_floor/data/sweetdream_floor/function"
NAME = "坠梦"


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def literal(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def decor():
    rows = [
        "execute if data storage sweetdream_floor:run {decor_20261123:1b} run return 0",
        "execute in minecraft:overworld unless loaded 257 78 15 run return run schedule function sweetdream_floor:lobby/decor_20261123 1s replace",
        "execute in minecraft:overworld run kill @e[type=minecraft:text_display,tag=sd.decor_dream,distance=0..]",
        "execute in minecraft:overworld run kill @e[type=minecraft:text_display,tag=sd.decor_guide,distance=0..]",
        'execute in minecraft:overworld run summon minecraft:text_display 257.5 82.7 15.5 '
        '{Tags:["sd.decor_dream"],billboard:"center",background:0,shadow:1b,view_range:0.9f,'
        'text:{"text":"坠 梦","color":"light_purple","bold":true},'
        'transformation:{translation:[0f,0f,0f],scale:[1.9f,1.9f,1.9f],left_rotation:[0f,0f,0f,1f],'
        'right_rotation:[0f,0f,0f,1f]}}',
        'execute in minecraft:overworld run summon minecraft:text_display 261.0 79.35 22.8 '
        '{Tags:["sd.decor_guide"],billboard:"center",background:1074792454,shadow:1b,view_range:0.55f,'
        'text:[{"text":"营地指引","color":"gold","bold":true},'
        '{"text":"\\n潜行踩铜砖 · 选择职业并准备","color":"white"},'
        '{"text":"\\n左侧小径 · 训练场","color":"aqua"},'
        '{"text":"\\n紫晶台潜行 · 演示室","color":"light_purple"}]}',
        "execute in minecraft:overworld if block 255 78 14 minecraft:air run setblock 255 78 14 minecraft:spruce_stairs[facing=east]",
        "execute in minecraft:overworld if block 255 78 15 minecraft:air run setblock 255 78 15 minecraft:spruce_stairs[facing=east]",
        "execute in minecraft:overworld if block 255 78 16 minecraft:air run setblock 255 78 16 minecraft:spruce_stairs[facing=east]",
        "execute in minecraft:overworld if block 254 79 15 minecraft:air run setblock 254 79 15 minecraft:lantern[hanging=true]",
        "data modify storage sweetdream_floor:run decor_20261123 set value 1b",
    ]
    write(FLOOR / "lobby/decor_20261123.mcfunction", rows)
    load = FLOOR / "load.mcfunction"
    body = load.read_text(encoding="utf-8")
    if "lobby/decor_20261123" not in body:
        body += "\nschedule function sweetdream_floor:lobby/decor_20261123 3s replace"
        load.write_text(body, encoding="utf-8")


def rename_world():
    path = BUILD / "level.dat"
    raw = gzip.decompress(path.read_bytes())
    key = b"LevelName"
    idx = raw.find(key)
    if idx < 0:
        raise SystemExit("LevelName missing")
    pos = idx + len(key)
    length = int.from_bytes(raw[pos:pos + 2], "big")
    if not 0 < length < 64:
        raise SystemExit(f"unexpected length {length}")
    value = raw[pos + 2:pos + 2 + length]
    print("old name:", value.decode("utf-8", "replace"))
    new = NAME.encode("utf-8")
    out = raw[:pos] + len(new).to_bytes(2, "big") + new + raw[pos + 2 + length:]
    path.write_bytes(gzip.compress(out, 9))


if __name__ == "__main__":
    decor()
    rename_world()
    print("decor + rename applied")
