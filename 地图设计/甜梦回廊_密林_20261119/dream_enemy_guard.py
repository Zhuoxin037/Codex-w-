"""Keep scripted hostile damage on the shared player protection path."""
from pathlib import Path
import json
import re


HELPER = "fallendream:internal/hurt/enemy_hit"
ONE = "fallendream:internal/damage/one"
STAG_IMPACT = "$execute if entity @s[tag=sd.stag.hit] run return run damage @s $(hp) sweetdream_floor:forest_impact"
DAMAGE = re.compile(r"(?:^\$?|(?<= run ))(?P<verb>damage) (?P<target>\S+) "
                    r"(?P<amount>\S+) (?P<type>\S+)(?P<tail>.*)$")
HOSTILE_TYPES = {
    "minecraft:mob_attack", "minecraft:mob_projectile", "minecraft:thorns",
    "fallendream:knight_blade", "fallendream:b_staff_magic",
    "sweetdream_floor:forest_impact", "fallenmine_mob:lava_hit",
}
PLAYER = "if entity @s[type=minecraft:player]"
ELIGIBLE = ('if data storage zx:work ob{src:"enemy"} unless data storage zx:work ob{fixed:1b} '
            'unless data storage zx:work ob{type:"fallendream:bulwark_self"}')
CHECK = (f'execute {PLAYER} if score @s zx.pguard matches 1.. {ELIGIBLE} run return 0')
SET = ("execute if data storage zx:work hit_success_stack[-1].result{ok:1b} "
       f"{PLAYER} {ELIGIBLE} run scoreboard players set @s zx.pguard 10")


def guarded_row(row, *, dedup=False):
    if row.lstrip().startswith("#"):
        return row
    row = original_damage(row)
    match = DAMAGE.search(row)
    if not match or match["type"] not in HOSTILE_TYPES:
        return row
    prefix = row[:match.start("verb")]
    if "as @e[tag=sd.floor_enemy," in prefix or "type=minecraft:villager" in match["target"]:
        return row
    args = ",".join(f"{key}:{json.dumps(match[key], ensure_ascii=False)}"
                    for key in ("target", "amount", "type", "tail"))
    return f'{prefix}function {HELPER} {{{args},dedup:"{int(dedup)}"}}'


def original_damage(row):
    """Allow the older Fool generator to read a protected damage command."""
    marker = f"function {HELPER} "
    prefix, sep, payload = row.partition(marker)
    if not sep or not payload.startswith("{") or not payload.endswith("}"):
        return row
    args = json.loads(re.sub(r'(\b(?:target|amount|type|tail|dedup)):(?=")', r'"\1":', payload, count=5))
    return f'{prefix}damage {args["target"]} {args["amount"]} {args["type"]}{args["tail"]}'


def guard_api(p):
    rows = p.read(ONE)
    if any("zx.pguard" in row for row in rows):
        assert CHECK in rows or any(row.startswith("execute ") and "zx.pguard=1.." in row for row in rows)
        return
    deal = rows.index("function fallendream:internal/damage/deal with storage zx:work a")
    start = next(i for i, row in enumerate(rows) if row.startswith("# ==="))
    rows.insert(deal+1, SET)
    rows.insert(start, CHECK)
    p.mc(ONE, *rows)


def direct_routes(p):
    routes = (
        ("fallendream", "boss"),
        ("sweetdream_floor", "combat/mobs"),
        ("fallenmine_mob", "direct"),
        ("fallenmine_mob", "shot"),
        ("fallenmine_mob", "bomb"),
        ("fallentarot", "fool/script/fallendream/boss"),
        ("fallentarot", "fool/script/sweetdream_floor/combat/mobs"),
    )
    for namespace, folder in routes:
        base = Path("data")/namespace/"function"
        candidates = {file.relative_to(pack/base).with_suffix("").as_posix()
                      for pack in (p.root, *p.packs) for file in (pack/base/folder).rglob("*.mcfunction")}
        for path in sorted(candidates):
            function = f"{namespace}:{path}"
            output = p.root/base/(path+".mcfunction")
            rows = output.read_text(encoding="utf8").splitlines() if output.is_file() else p.read(function)
            knight = path.startswith(("boss/knight/", "fool/script/fallendream/boss/knight/"))
            updated = [guarded_row(row, dedup=knight) for row in rows if row != STAG_IMPACT]
            if function == "sweetdream_floor:combat/mobs/deal_impact":
                updated.insert(0, STAG_IMPACT)
            if updated != rows:
                p.mc(function, *updated)
