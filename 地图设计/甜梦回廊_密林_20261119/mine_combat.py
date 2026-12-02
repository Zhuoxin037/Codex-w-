"""Second-floor encounters for the seven mine creatures."""
from argparse import ArgumentParser
import math
from pathlib import Path

from dream_items import ItemOverlay, j
from migrate_world_resources import WORLD
from mine_architecture import DIM


PACK = "zzzzzzzzzzzzzzzzzz_fallendream_mine_combat"
N = "fallenmine_mob:"
F = "sweetdream_floor:"
AIR = "#" + F + "room_air"
ROCK = "#" + N + "wall_rock"
ACTIVE = "tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,gamemode=!spectator,scores={sd.floor_death=0}"
AUDIENCE = "@a[distance=..30]"
OBJECTIVES = ("fm.age", "fm.cool", "fm.roll", "fm.id", "fm.hit", "fm.damage",
              "fm.x", "fm.y", "fm.z", "fm.dx", "fm.dy", "fm.dz")
CREATURES = {
    # id: (points, entity, name, health, attack, speed, scale, head, chest, legs, boots)
    "stone": (1, "husk", "石头", 2, 8, .26, 1, "stone", None, None, None),
    "bog": (1, "husk", "沉沼", 50, 4, .145, 1, "andesite", "iron_chestplate", "iron_leggings", "gray_boots"),
    "wall": (2, "husk", "岩洞", 25, 3, .18, .63, None, None, None, None),
    "archer": (3, "skeleton", "沉岩射手", 25, 1, .20, 1, "cobbled_deepslate", "archer_chest", None, None),
    "thrower": (4, "husk", "掷岩手", 62, 10, .14, 1.10, "dripstone_block", "thrower_chest", None, None),
    "caged": (4, "husk", "受困者", 62, 1, .17, 1.08, "cobbled_deepslate", "gray_chest", "gray_legs", "gray_boots"),
    "unbound": (0, "husk", "受困者", 25, 8, .34, 1, None, None, None, None),
    "lava": (5, "husk", "“熔岩”", 100, 5, .10, 1.14, "magma_block", "lava_chest", None, None),
}

# Rows within each tier share a budget and avoid duplicates of the most
# durable native enemies. An elite can field one central lava creature.
TEAMS = {
    "normal": (
        ("wall", "archer", "bog", "stone"),
        ("thrower", "wall", "stone", "stone"),
        ("caged", "archer", "bog"),
        ("thrower", "archer", "bog", "stone"),
    ),
    "hard": (
        ("thrower", "wall", "archer", "bog"),
        ("lava", "caged", "stone"),
        ("caged", "thrower", "wall", "stone"),
        ("lava", "archer", "wall", "bog"),
    ),
    "elite": (
        ("lava", "thrower", "archer", "stone"),
        ("thrower", "caged", "archer", "wall"),
        ("lava", "caged", "wall", "bog", "stone"),
        ("lava", "thrower", "archer", "wall"),
    ),
}
ANCHORS = ((-4, -3), (4, 3), (-4, 3), (4, -3), (0, 5))
LANES = {
    "north": (0, -1),
    "east": (1, 0),
    "south": (0, 1),
    "west": (-1, 0),
}
WALL_ROCK = (
    "andesite", "basalt", "blackstone", "brown_terracotta", "calcite",
    "cobbled_deepslate", "deepslate", "dripstone_block", "granite",
    "mossy_cobblestone", "polished_basalt", "smooth_basalt", "stone", "tuff",
    "deepslate_iron_ore", "deepslate_copper_ore", "deepslate_redstone_ore",
)
WEAR = {
    "gray_boots": ('leather_boots', '{"minecraft:dyed_color":5855576}'),
    "gray_chest": ('leather_chestplate', '{"minecraft:dyed_color":4276548}'),
    "gray_legs": ('leather_leggings', '{"minecraft:dyed_color":5066061}'),
    "thrower_chest": ('leather_chestplate', '{"minecraft:dyed_color":7294513}'),
    "lava_chest": ('leather_chestplate', '{"minecraft:dyed_color":10176030}'),
    "archer_chest": ('iron_chestplate', '{"minecraft:enchantments":{"minecraft:projectile_protection":4}}'),
}


def near(distance, player_only=False):
    return f"@{'a' if player_only else 'p'}[{ACTIVE},distance=..{distance}]"


def equipment_item(item):
    if item in WEAR:
        base, components = WEAR[item]
        return f'{{id:"minecraft:{base}",count:1,components:{components}}}'
    return f'{{id:"minecraft:{item}",count:1}}'


def entity_nbt(kind, creatures=CREATURES):
    _, mob, name, health, attack, speed, scale, *gear = creatures[kind]
    attrs = {"max_health": health, "attack_damage": attack, "movement_speed": speed, "scale": scale}
    if kind in ("wall", "lava"):
        attrs["knockback_resistance"] = 1
    if kind in ("archer", "thrower"):
        attrs["follow_range"] = 28
    tags = f'Tags:["sd.floor_enemy","fm.actor","fm.{kind}"]'
    flags = ["PersistenceRequired:1b", "CanPickUpLoot:0b", 'DeathLootTable:"minecraft:empty"']
    if mob == "husk":
        flags.extend(("IsBaby:" + ("1b" if kind == "stone" else "0b"), "CanBreakDoors:0b"))
        attrs["spawn_reinforcements"] = 0
    if kind in ("stone", "wall", "archer", "caged", "lava", "unbound"):
        flags.append("NoAI:1b")
    if kind == "wall":
        flags.extend(("NoGravity:1b", "Silent:1b",
                      'active_effects:[{id:"minecraft:invisibility",amplifier:0,duration:-1,show_particles:0b,show_icon:0b}]'))
    items = [f"{slot}:{equipment_item(item)}" for slot, item in zip(("head", "chest", "legs", "feet"), gear) if item]
    if kind == "archer":
        items.append("mainhand:" + equipment_item("bow"))
    attributes = ",".join(f'{{id:"minecraft:{key}",base:{value}}}' for key, value in attrs.items())
    return ("{" + ",".join((tags, f'CustomName:{{text:{j(name)}}}', f"Health:{health}f",
                           *flags, f"attributes:[{attributes}]", "equipment:{" + ",".join(items) + "}")) + "}")


def install_hooks(p):
    p.asset("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 矿洞生物"}}))
    p.asset("data/minecraft/tags/function/load.json", j({"values": [N + "load"]}))
    p.asset("data/fallenmine_mob/tags/block/wall_rock.json", j({"values": ["minecraft:" + rock for rock in WALL_ROCK]}))
    for kind in ("true_hit", "lava_hit"):
        p.asset(f"data/fallenmine_mob/damage_type/{kind}.json",
                j({"message_id": "mob", "scaling": "never", "exhaustion": .1, "effects": "hurt"}))
    for tag in ("bypasses_armor", "bypasses_effects", "bypasses_enchantments", "bypasses_shield", "no_knockback"):
        p.asset(f"data/minecraft/tags/damage_type/{tag}.json",
                j({"replace": False, "values": [N + "true_hit", N + "lava_hit"]}))
    p.asset("data/minecraft/tags/damage_type/bypasses_cooldown.json",
            j({"replace": False, "values": [N + "true_hit"]}))
    p.asset("data/sweetdream_floor/tags/damage_type/enemy_hits.json",
            j({"replace": False, "values": [N + "lava_hit"]}))
    p.mob("load", *(f"scoreboard objectives add {name} dummy" for name in OBJECTIVES),
          "scoreboard players set #flight fm.roll 16", "scoreboard players set #arc fm.roll 34")
    p.mc(F + "combat/spawn", f"execute if dimension {DIM} run return run function {N}encounter/spawn",
         *p.read(F + "combat/spawn"))
    p.around(F + "combat/tick", "combat/mobs/tick",
             f"execute if dimension {DIM} run function {N}tick", after=True)
    key = F + "combat/tick"
    tick_file = p.root / p.path(key)
    rows = tick_file.read_text(encoding="utf8").splitlines()
    p.mc(key, *(row.replace(f"run function {F}combat/win",
                            f"unless entity @e[tag=fm.bomb,distance=0..] run function {F}combat/win")
                if f"run function {F}combat/win" in row else row for row in rows))
    p.mc(F + "combat/clean_trial", *p.read(F + "combat/clean_trial"),
         f"execute in {DIM} run function {N}cleanup")
    # On repeat encounters and D10 the outgoing actors are discarded without
    # spawning a second phase or setting off fresh bombs.
    p.mob("cleanup", "kill @e[tag=fm.effect,distance=0..]",
          "tag @a[tag=fm.lava_target,distance=0..] remove fm.lava_target")
    p.around(F + "combat/win", "combat/clear", f"execute if dimension {DIM} run function {N}cleanup")
    p.mob("tick",
          f"execute as @e[type=item_display,tag=fm.spider_skin,distance=0..] "
          f"unless function {N}wall/has_mount run kill @s",
          f"execute as @e[type=marker,tag=fm.watch,distance=0..] at @s run function {N}watch/tick",
          f"execute as @e[type=marker,tag=fm.shot,distance=0..] at @s run function {N}shot/tick",
          f"execute as @e[type=marker,tag=fm.bomb,distance=0..] at @s run function {N}bomb/tick",
          *(f"execute as @e[tag=fm.{kind},tag=!zx.freeze,tag=!zx.stop,distance=0..] at @s run function {N}{kind}/tick"
            for kind in ("stone", "wall", "archer", "thrower", "caged", "unbound", "lava")))


class MineOverlay(ItemOverlay):
    def mob(self, name, *rows):
        self.mc(N + name, *rows)


def encounter(p):
    p.mob("encounter/spawn", f"function {N}cleanup",
          f'execute if data storage {F}run current{{kind:"elite"}} run return run function {N}encounter/elite',
          f"execute if score #hard sd.floor matches 1 run return run function {N}encounter/hard",
          f"function {N}encounter/normal")
    for tier, teams in TEAMS.items():
        p.mob("encounter/" + tier, f"execute store result score #team fm.roll run random value 1..{len(teams)}",
              *(f"execute if score #team fm.roll matches {n} run function {N}encounter/{tier}_{n}"
                for n in range(1, len(teams)+1)))
        for n, team in enumerate(teams, 1):
            budget = sum(CREATURES[kind][0] for kind in team)
            rows = [f"scoreboard players set #mob_budget sd.floor {budget}",
                    f"data modify storage {F}run encounter_team set value {j(team)}"]
            anchors = iter(ANCHORS)
            for kind in team:
                if kind in ("lava", "wall"):
                    rows.append(f"function {N}spawn/{kind}")
                else:
                    x, z = next(anchors)
                    rows.append(f"execute positioned ~{x} ~ ~{z} run function {N}spawn/ground {{kind:\"{kind}\"}}")
            p.mob(f"encounter/{tier}_{n}", *rows)
    ground = [
        f'$execute positioned ~{x} ~ ~{z} if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} '
        f'unless block ~ ~-1 ~ {AIR} unless entity @e[tag=fm.actor,distance=..1.2] '
        f'run return run function {N}spawn/$(kind)'
        for x, z in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(0,2),(0,-2))
    ]
    # The candidate above retains the original kind while the fallback searches
    # the prepared combat arena around the authoritative room center.
    fallback = [
        f'$execute positioned $(x).5 81 $(z).5 positioned ~{x} ~ ~{z} if block ~ ~ ~ {AIR} '
        f'if block ~ ~1 ~ {AIR} unless block ~ ~-1 ~ {AIR} unless entity @e[tag=fm.actor,distance=..1.2] '
        f'run return run function {N}spawn/ground_finish'
        for x, z in (*ANCHORS, (-2,-2), (2,-2), (2,2), (-2,2))
    ]
    p.mob("spawn/ground", *ground,
          f'$data modify storage {N}work ground set value {{kind:"$(kind)"}}',
          f'function {N}spawn/ground_fallback with storage {F}run current')
    p.mob("spawn/ground_fallback", *fallback)
    p.mob("spawn/ground_finish", f"function {N}spawn/ground_dispatch with storage {N}work ground")
    p.mob("spawn/ground_dispatch", f"$function {N}spawn/$(kind)")
    for kind, (_, mob, *_) in CREATURES.items():
        if kind == "wall":
            continue
        rows = [f"summon {mob} ~ ~ ~ {entity_nbt(kind)}"]
        if kind in ("thrower", "caged"):
            rows.append(f"execute as @e[tag=fm.{kind},distance=..0.1,sort=nearest,limit=1] "
                        f"unless score @s fm.id matches 1.. at @s run function {N}watch/{kind}")
        p.mob("spawn/" + kind, *rows)


def spider_display(side):
    # The model's feet sit at y=4.75 in item coordinates. At scale 1.2,
    # they extend 0.244 blocks back from the carrier's center.
    angle = math.radians({"south": 0, "east": 90, "north": 180, "west": -90}[side]) / 2
    sin, cos = math.sin(angle), math.cos(angle)
    diagonal = math.sqrt(.5)
    rotation = ",".join(f"{value:.7f}f" for value in (-cos*diagonal, sin*diagonal, sin*diagonal, cos*diagonal))
    return ('{id:"minecraft:item_display",Tags:["fm.effect","fm.spider_skin"],billboard:"fixed",'
            'item_display:"fixed",width:1.9f,height:1.5f,teleport_duration:1,'
            'item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"fallendream:mine/wall_spider"}},'
            'transformation:{translation:[0f,-.64f,0f],scale:[1.2f,1.2f,1.2f],'
            f'left_rotation:[{rotation}],right_rotation:[0f,1f,0f,0f]}}}}')


def wall(p):
    p.mob("wall/has_mount", 'execute on vehicle if entity @s[tag=fm.wall,nbt=!{Health:0.0f}] run return 1',
          "return 0")
    p.mob("spawn/wall", "execute store result score #wall fm.roll run random value 0..3",
          *(f"execute if score #wall fm.roll matches {n} run return run function {N}wall/search/{side}"
            for n, side in enumerate(LANES)))
    for n, (side, (x, z)) in enumerate(LANES.items()):
        order = list(LANES)[n:] + list(LANES)[:n]
        clearance = (f"if block ~{x} ~ ~{z} {ROCK} if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} "
                     + " ".join(f"if block ~{sign*z*.89:.2f} ~ ~{sign*x*.89:.2f} {AIR}" for sign in (-1, 1)))
        p.mob("wall/search/" + side,
              *(f"execute if function {N}wall/candidates/{direction} run return 1" for direction in order),
              f'execute positioned ~-3 ~ ~-4 run function {N}spawn/ground {{kind:"bog"}}',
              f'execute positioned ~3 ~ ~-4 run function {N}spawn/ground {{kind:"stone"}}')
        checks = []
        for depth in (11,12,10,9,13,14,8,15,7,6):
            for a in (-5,5,-3,3,-7,7,-1,1):
                px, pz = x*depth + z*a, z*depth + x*a
                checks.append(f"execute positioned ~{px} ~1 ~{pz} {clearance} "
                              f"unless entity @e[tag=fm.wall,distance=..3] run return run function {N}wall/place/{side}")
        p.mob("wall/candidates/" + side, *checks, "return 0")
        carrier = entity_nbt("wall").replace('"fm.wall"]', f'"fm.wall","fm.wall_{side}"]')
        p.mob("wall/place/" + side,
              f'summon husk ~{x*.245:.3f} ~ ~{z*.245:.3f} {carrier[:-1]},Passengers:[{spider_display(side)}]}}',
              "return 1")
        p.mob("wall/move/" + side,
              *(f"execute if score @s fm.roll matches {step} positioned ~{step*z*.14:.2f} ~ ~{step*x*.14:.2f} "
                f"{clearance} run tp @s ~ ~ ~"
                for step in (-1, 1)))
    p.mob("wall/tick", "scoreboard players add @s fm.age 1",
          "execute if score @s fm.age matches 1 store result score @s fm.roll run random value -1..1",
          "execute if score @s fm.age matches 21 store result score @s fm.roll run random value -1..1",
          "execute if score @s fm.age matches 41 store result score @s fm.roll run random value -1..1",
          *(f"execute if entity @s[tag=fm.wall_{side}] run function {N}wall/move/{side}" for side in LANES),
          f"execute if score @s fm.age matches 60.. if entity {near(28)} run function {N}wall/fire")
    p.mob("wall/fire", "scoreboard players set @s fm.age 0",
          f'function {N}shot/launch {{kind:"wall"}}')


def build(output, source):
    p = MineOverlay(output, source)
    p.packs = sorted((pack for pack in source.iterdir() if pack.is_dir() and pack.name != PACK), reverse=True)
    install_hooks(p)
    encounter(p)
    wall(p)
    from mine_attacks import stage
    stage(p)
    from dream_enemy_guard import guarded_row
    for path in ("direct/damage", "bomb/damage", "shot/hit_archer", "shot/hit_wall", "shot/hit_lava"):
        file = p.root / p.path(N+path)
        p.mob(path, *(guarded_row(row) for row in file.read_text(encoding="utf8").splitlines()))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD / "datapacks")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.output, args.source)
