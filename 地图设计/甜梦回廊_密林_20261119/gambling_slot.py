"""Deploy the saved three-reel cabinet and bind it to the actual room wagers."""
import argparse
import base64
import io
from math import radians, sin, cos
from pathlib import Path

import numpy as np
from PIL import Image

from forge_smith import ROOT, WORLD, ItemOverlay, Scene, binding, j, matrices, read, sample, snbt

SOURCE = ROOT / "模型设计/赌博房_老虎机动画_20261129"
EDIT = SOURCE / "阶段二_无字面板与游戏接入"
EXPORT = SOURCE / "离线Java分部核验"
RP_NAMESPACE = "fallendream_npc"
MODEL = RP_NAMESPACE + ":slot_machine/"
TEX = "slot_machine_128.png"
PACK = "zzzzzzzzzzzzzzz_fallendream_gambling_slot"
N = "fallenslot:"
F = "sweetdream_floor:"
RUN = F + "run"
STATE = N + "run"
OBJ = "sl.frame"
SLOT = "sl.anchor"
PARTS = ("cabinet", "lever", *(f"reel_{i}" for i in range(3)), *(f"lamp_{i}" for i in range(3)))
POS = "~5.5 ~ ~-7.5"
STOP = (45, 57, 69)
DIMS = ("sweetdream:floor_1_forest", "sweetdream:floor_2_trial")
# Coin, leaf, shard, star.
SYMBOLS = ((40, 1), (70, 2), (90, 0), (100, 3))
SOURCE_PROJECT = "老虎机_三滚轮与拉杆.bbmodel"


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else (j(value) + "\n").encode("utf8"))


def strip_header():
    old = (SOURCE / "纹理" / TEX).read_bytes()
    pixels = np.array(Image.open(io.BytesIO(old)).convert("RGBA"))
    header = pixels[96:112, :64]
    glyph = np.all(header == [223, 193, 127, 255], axis=-1)
    assert glyph.any()
    header[glyph] = [58, 34, 36, 255]
    header[2, 2:62] = [110, 69, 47, 255]
    image = Image.fromarray(pixels, "RGBA")
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    new = buffer.getvalue()
    encoded = base64.b64encode(new).decode()
    for file in (SOURCE_PROJECT, "老虎机_整件Display调整.bbmodel", "老虎机_三滚轮与拉杆.ajblueprint"):
        project = read(SOURCE / file)
        for texture in project["textures"]:
            assert base64.b64decode(texture["source"].split(",", 1)[1]) == old
            texture.update(source="data:image/png;base64," + encoded,
                           path=str(EDIT / "纹理" / TEX), relative_path="纹理/" + TEX)
        save(EDIT / file, project)
    save(EDIT / "纹理" / TEX, new)
    return read(EDIT / SOURCE_PROJECT), new


def assets(rp, bb, texture):
    root = rp / "assets" / RP_NAMESPACE
    source = EXPORT / "assets" / RP_NAMESPACE
    parts = read(EXPORT / "分部变换.json")
    scene = Scene(bb)
    bind = scene.matrices()
    for name, mesh in parts.items():
        assert np.allclose(mesh["matrix"], bind[name])
    save(root / "textures/item/slot_machine" / TEX, texture)
    models = {}
    centers = {}

    def copied(name):
        mesh = parts[name]
        model = read(source / f"models/{mesh['model'].split(':', 1)[1]}.json")
        for key, ref in model["textures"].items():
            if ref == f"{RP_NAMESPACE}:item/slot_machine_128":
                model["textures"][key] = f"{RP_NAMESPACE}:item/slot_machine/slot_machine_128"
        return model

    for name in ("cabinet", "lever", "lamp_0"):
        save(root / f"models/slot_machine/blank_{name}.json", copied(name))
        save(root / f"items/slot_machine/blank_{name}.json",
             {"model": {"type": "minecraft:model", "model": MODEL + "blank_" + name}})
    for name in PARTS:
        if name.startswith("lamp_"):
            assert parts[name]["model"] == parts["lamp_0"]["model"]
        base = "lamp_0" if name.startswith("lamp_") else name
        models[name] = MODEL + "blank_" + base
        centers[name] = np.array(parts[name]["center"])

    # Each wheel is one composite item. Its eight fixed faces share the
    # wheel display's rotation instead of moving nine entities per wheel.
    composite = []
    reel = "reel_0"
    for index, name in enumerate((reel, *(f"{reel}_sector_{i}" for i in range(8)))):
        rest = np.linalg.inv(bind[reel]) @ bind[name]
        offset = rest[:3, :3] @ parts[name]["center"] + rest[:3, 3]
        angle = 0 if index == 0 else (index - 1) * 45
        mesh = copied(name)
        mesh["display"] = {"fixed": {"rotation": [angle, 0, 0], "translation": offset.round(8).tolist()}}
        ident = f"blank_wheel_{index}"
        save(root / f"models/slot_machine/{ident}.json", mesh)
        composite.append({"type": "minecraft:model", "model": MODEL + ident})
    save(root / "items/slot_machine/blank_wheel.json",
         {"model": {"type": "minecraft:composite", "models": composite}})
    for i in range(3):
        name = f"reel_{i}"
        for suffix in ("", *(f"_sector_{j}" for j in range(8))):
            assert parts[name + suffix]["model"] == parts[reel + suffix]["model"]
        models[name] = MODEL + "blank_wheel"
        centers[name] = np.zeros(3)
    return scene, models, centers


def selector(name):
    return f"@e[type=minecraft:item_display,tag=sl.part.{name},distance=..0.025,limit=1]"


def rotation(angle):
    co, si = cos(radians(angle)), sin(radians(angle))
    return np.array([[1., 0., 0.], [0., co, -si], [0., si, co]])


def animation(p, scene, bb, models, centers):
    clips = {a["name"]: a for a in bb["animations"]}
    assert clips["spin_win"]["length"] == clips["spin_miss"]["length"] == 4.8
    transforms = {}
    for name, clip in clips.items():
        transforms[name] = []
        for tick in range(97 if name != "idle" else 1):
            pose = sample(clip, tick / 20)
            world = matrices(scene, pose)
            transforms[name].append(({k: binding(world[k], centers[k]) for k in PARTS}, pose))
    load = [f"scoreboard objectives add {OBJ} dummy", f"scoreboard players set #sl_four {OBJ} 4"]
    for tick in range(1, 97):
        win, pose = transforms["spin_win"][tick]
        miss, _ = transforms["spin_miss"][tick]
        previous_win, _ = transforms["spin_win"][tick - 1]
        previous_miss, _ = transforms["spin_miss"][tick - 1]
        rows = []
        if win["lever"] != previous_win["lever"]:
            rows.append(f'data merge entity {selector("lever")} ' + snbt({
                "transformation": win["lever"], "start_interpolation": 0}))
        for i, stop in enumerate(STOP):
            wheel, lamp = f"reel_{i}", f"lamp_{i}"
            if tick <= stop:
                initial_angle = pose[wheel]["rotation"][0]
                final_angle = transforms["spin_win"][stop][1][wheel]["rotation"][0]
                progress = initial_angle / final_angle
                quats = []
                for old in range(4):
                    for new in range(4):
                        angle = -45 * old + initial_angle - 45 * ((new - old) % 8) * progress
                        m = np.eye(4)
                        m[:3, :3] = rotation(angle)
                        quats.append(binding(m, np.zeros(3))["left_rotation"])
                        if tick == stop:
                            assert np.allclose(rotation(angle), rotation(-45 * new))
                key = f"poses.t{tick}.r{i}"
                load.append(f"data modify storage {N}tables {key} set value {snbt(quats)}")
                rows.extend((
                    f"$data modify entity {selector(wheel)} transformation.left_rotation set from storage {N}tables {key}[$(r{i})]",
                    f"data merge entity {selector(wheel)} {{start_interpolation:0}}",
                ))
            for key, values, prev in ((1, win, previous_win), (0, miss, previous_miss)):
                if values[lamp]["scale"] != prev[lamp]["scale"]:
                    rows.append(f"execute if data entity @s data{{win:{key}b}} run data modify entity {selector(lamp)} transformation.scale set value {snbt(values[lamp]['scale'])}")
        p.mc(N + f"frames/{tick}", *rows)
    p.mc(N + "load", *load)
    idle, _ = transforms["idle"][0]
    spawn = []
    for name in PARTS:
        payload = {"Tags": ["sl.part", "sl.part." + name, "sd.floor_junction", "sd.floor_vendor"],
                   "item": {"id": "minecraft:paper", "count": 1, "components": {"minecraft:item_model": models[name]}},
                   "item_display": "fixed" if name.startswith("reel_") else "none", "billboard": "fixed",
                   "width": 3., "height": 3., "view_range": .8, "interpolation_duration": int(not name.startswith("lamp_")),
                   "transformation": idle[name]}
        spawn.append("summon minecraft:item_display ~ ~ ~ " + snbt(payload))
    return spawn


def room(p, spawn):
    p.mc(N + "attach",
         f'$execute if data storage zx:rogue floor.cells[{{cell:$(cell),kind:"gamble"}}] positioned $(x) 81 $(z) align xz positioned {POS} run function {N}ensure {{cell:$(cell)}}')
    key = F + "room/vendor/check"
    p.mc(key, f"$function {N}attach {{cell:$(cell),x:$(x),z:$(z)}}", *p.read(key))
    key = F + "room/info/gamble"
    rows = p.read(key)
    p.mc(key, f"function {N}attach with storage {RUN} inspected", *rows)
    p.mc(N + "ensure",
         f"$execute unless entity @e[type=minecraft:marker,tag={SLOT},distance=..0.025] run function {N}spawn {{cell:$(cell)}}")
    # Clear the old block-built machine, including upgrades to already furnished rooms.
    # The raised timber hood, benches, carpet and surrounding room remain in place.
    clear = (
        "fill ~-3 ~ ~-1 ~3 ~ ~1 minecraft:air replace minecraft:polished_blackstone_bricks",
        "fill ~-3 ~1 ~-1 ~3 ~2 ~ minecraft:air replace minecraft:stripped_dark_oak_log",
        "fill ~-3 ~3 ~-1 ~3 ~3 ~ minecraft:air replace minecraft:dark_oak_slab",
        "fill ~-3 ~1 ~-1 ~3 ~1 ~-1 minecraft:air replace minecraft:ochre_froglight",
        "fill ~-3 ~2 ~ ~3 ~2 ~ minecraft:air replace minecraft:waxed_exposed_cut_copper_stairs",
        *(f"fill ~-3 ~1 ~ ~3 ~1 ~ minecraft:air replace minecraft:{c}_stained_glass"
          for c in ("lime", "yellow", "light_blue")),
        "fill ~-3 ~1 ~1 ~3 ~1 ~1 minecraft:air replace minecraft:lever",
    )
    p.mc(N + "spawn", *clear,
         "kill @e[tag=sl.part,distance=..0.025]",
         "kill @e[tag=sl.click,distance=..1.3]",
         *spawn,
         f'$summon minecraft:marker ~ ~ ~ {{Tags:["{SLOT}","sd.floor_junction","sd.floor_vendor"],data:{{cell:$(cell),f0:0,f1:0,f2:0}}}}',
         '$summon minecraft:interaction ~ ~ ~.55 {Tags:["sl.click","sd.floor_junction","sd.floor_vendor","sd.vendor_cell.$(cell)"],width:1.65f,height:2.05f,response:1b}')
    p.asset("data/fallenslot/advancement/pull.json", j({
        "criteria": {"pull": {"trigger": "minecraft:player_interacted_with_entity",
                            "conditions": {"entity": {"type": "minecraft:interaction", "nbt": '{Tags:["sl.click"]}'}}}},
        "rewards": {"function": N + "pull"},
    }))
    p.mc(N + "pull",
         f"advancement revoke @s only {N}pull",
         "execute unless entity @s[tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,scores={sd.floor_death=0}] run return 0",
         "execute unless score #phase sd.floor matches 1 run return 0",
         f"function {F}room/read",
         'execute unless entity @e[type=minecraft:interaction,tag=sl.click,distance=..5] run return 0',
         f'execute if data storage {RUN} inspected{{kind:"gamble"}} run function {N}play with storage {RUN} inspected')


def wagering(p):
    old = p.read(F + "gamble/spin")
    stake_and_roll = old[:old.index(next(row for row in old if row.startswith("tellraw @s {nbt:")))]
    assert sum("/reel " in row for row in stake_and_roll) == 3
    p.mc(F + "gamble/spin", f"function {F}room/read",
         f'execute if data storage {RUN} inspected{{kind:"gamble"}} run function {N}play with storage {RUN} inspected')
    p.mc(N + "play",
         f"function {N}attach with storage {RUN} inspected",
         f'$execute positioned $(x) 81 $(z) align xz positioned {POS} run function {N}begin {{cell:$(cell)}}')
    p.mc(N + "pending",
         f"execute unless data storage {STATE} ticket run return 0",
         f"execute store result score #sl_serial {OBJ} run data get storage {STATE} ticket.serial",
         f"execute if score #sl_serial {OBJ} = #serial sd.floor run return 1",
         f"data remove storage {STATE} ticket", "return 0")
    p.mc(N + "busy", 'title @s actionbar {text:"等滚轮停稳",color:"gold"}', "return 1")
    p.mc(N + "begin",
         f"execute if function {N}pending run return run function {N}busy",
         f"execute if entity @e[type=minecraft:marker,tag=sl.running,distance=..0.025] run return run function {N}busy",
         f"execute unless entity @e[type=minecraft:marker,tag={SLOT},distance=..0.025] run return 0",
         *stake_and_roll,
         f'$data modify storage {STATE} ticket set value {{cell:$(cell),award:0,win:0b}}',
         f"data modify storage {STATE} ticket.owner set from entity @s UUID",
         f"data modify storage {STATE} ticket.line set from storage {RUN} slot_line",
         f"execute store result storage {STATE} ticket.serial int 1 run scoreboard players get #serial sd.floor",
         *(f'execute if dimension {dim} run data modify storage {STATE} ticket.dimension set value "{dim}"' for dim in DIMS),
         *(f"execute if score #reel0 sd.floor = #reel1 sd.floor if score #reel0 sd.floor = #reel2 sd.floor if score #reel0 sd.floor matches {code} run data modify storage {STATE} ticket.award set value {code}"
           for code, _ in SYMBOLS),
         f"execute unless data storage {STATE} ticket{{award:0}} run data modify storage {STATE} ticket.win set value 1b",
         *(f"execute if score #reel{i} sd.floor matches {code} run data modify storage {STATE} ticket.p{i} set value {symbol}"
           for i in range(3) for code, symbol in SYMBOLS),
         f"execute as @e[type=minecraft:marker,tag={SLOT},distance=..0.025,limit=1] run function {N}bind with storage {STATE} ticket",
         f"schedule function {N}settle {STOP[-1]}t replace")
    p.mc(N + "bind",
         f"data modify entity @s data.win set from storage {STATE} ticket.win",
         *(row for i in range(3) for row in (
             f"execute store result score @s {OBJ} run data get entity @s data.f{i}",
             f"scoreboard players operation @s {OBJ} *= #sl_four {OBJ}",
             f"$scoreboard players add @s {OBJ} $(p{i})",
             f"execute store result entity @s data.r{i} int 1 run scoreboard players get @s {OBJ}",
             f"$data modify entity @s data.f{i} set value $(p{i})")),
         f"scoreboard players set @s {OBJ} 0", "tag @s add sl.running")
    p.mc(N + "tick",
         *(f"execute in {dim} as @e[type=minecraft:marker,tag=sl.running,distance=0..] at @s run function {N}advance" for dim in DIMS))
    p.mc(N + "advance", f"scoreboard players add @s {OBJ} 1",
         f"execute store result entity @s data.frame int 1 run scoreboard players get @s {OBJ}",
         f"function {N}frame with entity @s data",
         f"execute if score @s {OBJ} matches 96.. run tag @s remove sl.running")
    p.mc(N + "frame", f"$function {N}frames/$(frame) with entity @s data")
    p.mc(N + "settle", f"execute unless function {N}pending run return 0",
         f"execute if score #phase sd.floor matches 0 run return run data remove storage {STATE} ticket",
         f"execute unless score #phase sd.floor matches 1 run return run schedule function {N}settle 1t replace",
         f"function {N}pay with storage {STATE} ticket")
    owner = '@a[nbt={UUID:$(owner)},tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,distance=0..,limit=1,scores={sd.floor_death=0}]'
    p.mc(N + "pay",
         f"$execute in $(dimension) if entity {owner} as {owner} at @s run return run function {N}reward with storage {STATE} ticket",
         "scoreboard players add #lumen sd.floor 1", f"data remove storage {STATE} ticket")
    p.mc(N + "reward",
         f"data modify storage {RUN} slot_line set from storage {STATE} ticket.line",
         f"data remove storage {STATE} ticket",
         f'$function {F}room/read_go {{cell:$(cell)}}',
         next(row for row in old if row.startswith("tellraw @s {nbt:")),
         next(row for row in old if row.startswith("playsound ")),
         f"$data modify storage {N}work award set value $(award)",
         *(f'execute if data storage {N}work {{award:{code}}} run return run function {reward}'
           for (code, _), reward in zip(SYMBOLS, (F+"gamble/lumen", F+"room/event/supply", F+"gamble/equipment", F+"gamble/offhand"))))
    # Keep the current room stable for the shared wager until the last wheel lands.
    key = "fallennav:exit/check"
    rows = p.read(key)
    p.mc(key, *rows[:2], f"execute if function {N}pending run return run function {N}busy", *rows[2:])
    key = F + "run/route"
    p.around(key, "unless score #phase sd.floor matches 1 run return 0",
             f"execute if function {N}pending run return run function {N}busy", after=True)


def stage(source, output, rp):
    bb, texture = strip_header()
    scene, models, centers = assets(rp, bb, texture)
    p = ItemOverlay(output / PACK, source)
    p.packs = sorted((entry for entry in source.iterdir() if entry.is_dir() and entry.name != PACK), reverse=True)
    p.asset("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 三滚轮老虎机"}}))
    for event in ("load", "tick"):
        p.asset(f"data/minecraft/tags/function/{event}.json", j({"values": [N + event]}))
    room(p, animation(p, scene, bb, models, centers))
    wagering(p)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--resource", type=Path, required=True)
    args = parser.parse_args()
    stage(WORLD / "datapacks", args.output, args.resource)
