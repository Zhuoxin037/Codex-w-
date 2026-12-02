"""Move the teaching gallery into its own dimension."""
import json
from pathlib import Path

BUILD = Path(__file__).resolve().parents[2] / ".workbuddy/rogue_dream_lobby_20261123/build"
ADDON = BUILD / "datapacks/zz_sweetdream_floor/data"
FLOOR = ADDON / "sweetdream_floor/function"
DIM = "sweetdream:tutorial"
SKIP = ("setworldspawn", "gamerule", "weather", "time set", "difficulty", "forceload")


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def dimension():
    src = json.loads((ADDON / "sweetdream/dimension/training.json").read_text(encoding="utf-8"))
    src["generator"]["settings"]["biome"] = "minecraft:the_end"
    (ADDON / "sweetdream/dimension").mkdir(parents=True, exist_ok=True)
    (ADDON / "sweetdream/dimension/tutorial.json").write_text(
        json.dumps(src, ensure_ascii=False, indent=2), encoding="utf-8")


def structure():
    rows = []
    for line in (FLOOR / "lobby/structure.mcfunction").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if any(line.startswith(k) or f" {k}" in line[:40] for k in SKIP):
            continue
        if line.startswith(("kill ", "summon ")):
            continue
        rows.append(f"execute in {DIM} run {line}")
    parts = [rows[i:i + 190] for i in range(0, len(rows), 190)]
    for i, part in enumerate(parts):
        nxt = f"schedule function sweetdream_floor:tutorial/dimension/stage_{i + 1} 1t replace\n" \
            if i + 1 < len(parts) else ""
        write(FLOOR / f"tutorial/dimension/stage_{i}.mcfunction", part + ([nxt] if nxt else []))
    write(FLOOR / "tutorial/dimension/build.mcfunction", [
        f"execute if data storage sweetdream_floor:run {{tutorial_dim:1b}} run return 0",
        f"execute in {DIM} unless loaded -117 90 22 run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace",
        f"execute in {DIM} unless loaded -27 90 75 run return run schedule function sweetdream_floor:tutorial/dimension/build 1s replace",
        "function sweetdream_floor:tutorial/dimension/stage_0",
        "function sweetdream_floor:tutorial/stage/build",
        f"data modify storage sweetdream_floor:run tutorial_dim set value 1b",
        f"execute in {DIM} run forceload remove -120 16 -24 79",
    ])
    write(FLOOR / "tutorial/dimension/request.mcfunction", [
        "execute if data storage sweetdream_floor:run {tutorial_dim:1b} run return 0",
        "execute unless data storage sweetdream_floor:run {lobby:1b} run return run schedule function sweetdream_floor:tutorial/dimension/request 1s replace",
        f"execute in {DIM} run forceload add -120 16 -24 79",
        "schedule function sweetdream_floor:tutorial/dimension/build 1s replace",
    ])
    # 首次加载就准备，避免玩家第一次进入时空白。
    load = FLOOR / "load.mcfunction"
    body = load.read_text(encoding="utf-8")
    if "tutorial/dimension/request" not in body:
        body += "\nschedule function sweetdream_floor:tutorial/dimension/request 2s replace"
        load.write_text(body, encoding="utf-8")


def enter():
    path = FLOOR / "tutorial/enter.mcfunction"
    body = path.read_text(encoding="utf-8")
    body = body.replace(
        "execute in minecraft:overworld run tp @s -101.5 90 48.5 -90 0",
        f"execute in {DIM} run tp @s -101.5 90 48.5 -90 0")
    rows = body.splitlines()
    guard = ("execute unless data storage sweetdream_floor:run {tutorial_dim:1b} run return run "
             "function sweetdream_floor:tutorial/dimension/request")
    if guard not in rows:
        rows.insert(1, guard)
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")

    for name in ("tutorial/clear.mcfunction", "tutorial/stage/hold_chunks.mcfunction",
                 "tutorial/stage/release_chunks.mcfunction", "tutorial/stage/tick.mcfunction"):
        p = FLOOR / name
        text = p.read_text(encoding="utf-8")
        if name.endswith("enter.mcfunction"):
            continue
        text = text.replace("execute in minecraft:overworld", f"execute in {DIM}")
        p.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    dimension()
    structure()
    enter()
    print("tutorial dimension staged")
