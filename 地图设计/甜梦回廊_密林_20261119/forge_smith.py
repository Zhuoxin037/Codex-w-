"""Bind the saved forge scene to the map's existing vendor interaction."""
from argparse import ArgumentParser
from pathlib import Path
import shutil
import sys

import numpy as np

from dream_items import ItemOverlay, j
from migrate_world_resources import WORLD

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".workbuddy"))
from b_staff_cast_refit_20261120 import matrices, sample
from b_staff_runtime_assets_20261121 import quaternion, snbt
from build_forest_stag_static_20261123 import Scene

MASTER = ROOT / "模型设计/铸造坊商人_铁砧敲剑_20261129/阶段二_锻造锤与敲击火花"
EXPORTED = MASTER / "离线Java分部核验"
PACK = "zzzzzzzzzzzzzz_fallendream_forge_smith"
NS = "forgesmith:"
F = "sweetdream_floor:"
PART = "fs.part"
RIG = "fs.root"
COUNTER = "fs.frame"
STORAGE = NS + "anim"
ANCHOR = "~5.5 ~ ~-5.3125"
ANY_ANCHOR = "distance=..0.025"
W = np.diag([-1.0, 1.0, -1.0])


def read(path):
    import json
    return json.loads(path.read_text(encoding="utf-8-sig"))


def binding(m, center):
    linear = W @ m[:3, :3]
    scale = np.linalg.norm(linear, axis=0)
    rotation = linear / scale
    assert np.max(np.abs(rotation.T @ rotation - np.eye(3))) < 1e-6
    return {
        "translation": (W @ (m[:3, 3] + m[:3, :3] @ center) / 16).round(7).tolist(),
        "scale": np.where(scale > 1e-6, scale, 0).round(7).tolist(),
        "left_rotation": quaternion(rotation),
        # Java 1.21.5 applies another PI yaw in its item-display renderer.
        "right_rotation": [0., 1., 0., 0.],
    }


def animation(rp):
    bb = read(MASTER / "铸匠_锻造锤与火花_循环.bbmodel")
    clip, = (a for a in bb["animations"] if a["name"] == "forge_sword_loop")
    scene = Scene(bb)
    parts = read(EXPORTED / "分部变换.json")
    bind = scene.matrices()
    assert set(parts) == set(scene.element_bone.values())
    # The room's existing anvil is the same vanilla mesh. Align it to the
    # saved anvil position and use the actual block for collision.
    assert np.allclose(parts.pop("anvil")["matrix"], bind["anvil"])
    assets = EXPORTED / "assets/fallendream_npc"
    texture = Path("textures/item/forge/smith_forging_128.png")
    for rel in {
        texture,
        *(Path(f"{category}/{part['model'].split(':', 1)[1]}.json")
          for part in parts.values() for category in ("models", "items")),
    }:
        target = rp / "assets/fallendream_npc" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(assets / rel, target)
    configs = [matrices(scene, sample(clip, i / 20)) for i in range(round(clip["length"] * 20) + 1)]
    assert len(configs) == 57
    for name, part in parts.items():
        # Guard against running stale rigid exports with an edited mother file.
        local = read(assets / f"models/{part['model'].split(':', 1)[1]}.json")
        source = [e for e in bb["elements"] if scene.element_bone[e["uuid"]] == name]
        assert len(source) == len(local["elements"])
        for element, cube in zip(source, local["elements"]):
            for key in ("from", "to"):
                expected = np.array(element[key]) - bind[name][:3, 3] - part["local_center"] + 8
                assert np.allclose(expected, cube[key]), (name, key)
            for side, face in cube["faces"].items():
                assert np.allclose(face["uv"], np.array(element["faces"][side]["uv"]) / 8)
        assert np.allclose(configs[0][name], configs[-1][name], atol=1e-7), name
    frames = [{name: binding(cfg[name], part["local_center"]) for name, part in parts.items()}
              for cfg in configs[:-1]]
    assert [sum(name.startswith("forge_spark") and any(t["scale"]) for name, t in frames[i].items())
            for i in (10, 11, 24, 25, 41, 42)] == [0, 8, 0, 8, 0, 10]
    return parts, frames


def runtime(p, parts, frames):
    def mc(path, *rows):
        p.mc(NS + path, *rows)

    mc("load", f"scoreboard objectives add {COUNTER} dummy")
    mc("tick", *(
        f"execute in sweetdream:{dimension} as @e[type=minecraft:marker,tag={RIG},distance=0..] at @s "
        f"if entity @a[tag=sd.floor_run,tag=zx.rg_active,distance=..24] run function {NS}advance"
        for dimension in ("floor_1_forest", "floor_2_trial")))
    mc("advance",
       f"scoreboard players add @s {COUNTER} 1",
       f"execute if score @s {COUNTER} matches {len(frames)}.. run scoreboard players set @s {COUNTER} 0",
       f"execute store result storage {STORAGE} step.frame int 1 run scoreboard players get @s {COUNTER}",
       f"function {NS}frame with storage {STORAGE} step")
    mc("frame", f"$function {NS}frames/$(frame)")
    for index, frame in enumerate(frames):
        prev = frames[index - 1]
        rows = []
        for part, change in frame.items():
            if change == prev[part]:
                continue
            appeared = bool(any(change["scale"])) != bool(any(prev[part]["scale"]))
            payload = {"transformation": change, "start_interpolation": 0,
                       "interpolation_duration": int(not appeared)}
            selector = f"@e[type=minecraft:item_display,tag=fs.part.{part},{ANY_ANCHOR},limit=1]"
            rows.append(f"data merge entity {selector} {snbt(payload)}")
        mc(f"frames/{index}", *rows)
    displays = []
    for name, source in parts.items():
        model = source["model"]
        payload = {
            "Tags": [PART, "fs.part." + name, "sd.floor_vendor"],
            "item": {"id": "minecraft:paper", "count": 1, "components": {"minecraft:item_model": model}},
            "item_display": "none", "billboard": "fixed", "interpolation_duration": 1,
            "width": 5., "height": 4., "view_range": .8,
            "transformation": frames[0][name],
        }
        displays.append(f"summon minecraft:item_display ~ ~ ~ {snbt(payload)}")

    mc("ensure",
       f"$execute unless entity @e[type=minecraft:marker,tag={RIG},{ANY_ANCHOR}] run return run function {NS}spawn {{cell:$(cell)}}",
       f"$execute unless entity @e[type=minecraft:interaction,tag=sd.vendor_cell.$(cell),tag=fs.click,{ANY_ANCHOR}] run function {NS}hitbox {{cell:$(cell)}}")
    mc("spawn",
       f"$kill @e[type=minecraft:villager,tag=sd.floor_vendor,tag=sd.vendor_cell.$(cell),distance=..18]",
       f"$kill @e[type=minecraft:interaction,tag=sd.floor_vendor_hitbox,tag=sd.vendor_cell.$(cell),distance=..18]",
       f"kill @e[type=minecraft:item_display,tag={PART},{ANY_ANCHOR}]",
       "execute if block ~-.5 ~ ~.4 minecraft:anvil run setblock ~-.5 ~ ~.4 minecraft:anvil[facing=north]",
       f"$function {NS}hitbox {{cell:$(cell)}}",
       *displays,
       f'execute summon minecraft:marker run function {NS}init')
    mc("init", f"tag @s add {RIG}", "tag @s add sd.floor_vendor", f"scoreboard players set @s {COUNTER} 0")
    mc("hitbox",
       '$summon minecraft:interaction ~ ~ ~ {Tags:["sd.floor_vendor_hitbox","sd.vendor_cell.$(cell)","fs.click"],width:1.25f,height:2.18f,response:1b}')


def stage(source, output, rp):
    p = ItemOverlay(output, source)
    p.packs = sorted((entry for entry in source.iterdir() if entry.is_dir() and entry.name != PACK), reverse=True)
    p.asset("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 铸匠"}}))
    for event in ("load", "tick"):
        p.asset(f"data/minecraft/tags/function/{event}.json", j({"values": [NS + event]}))
    runtime(p, *animation(rp))
    path = F + "room/vendor/check"
    p.mc(path, *(
        f'$execute if data storage zx:rogue floor.cells[{{cell:$(cell),kind:"forge"}}] positioned $(x) 81 $(z) align xz positioned {ANCHOR} run return run function {NS}ensure {{cell:$(cell)}}'
        if 'kind:"forge"' in row else row for row in p.read(path)))
    path = F + "room/info/forge"
    p.mc(path,
         f'execute if data storage {F}run inspected{{kind:"forge"}} run function {F}room/vendor/check with storage {F}run inspected',
         *p.read(path))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--resource", type=Path, required=True)
    args = parser.parse_args()
    stage(WORLD / "datapacks", args.output / PACK, args.resource)
