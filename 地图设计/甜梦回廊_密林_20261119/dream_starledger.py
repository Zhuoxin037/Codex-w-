"""「星格」：局内随时查看本局天赋的小道具，不占任何装备槽。

设计口径（2026-11-29 用户要求）：
· 与观测镜同类：拿在手上右键即可，放主手或副手都行；用完 1 tick 后回到原手。
· 不占装备槽：底材是回响碎片，不会被任何装备/副手判定认成装备。
· 只在局内存在：进入对局（sd.floor_run + zx.rg_active）后自动补一个，
  退场（失去 sd.floor_run）时清掉，不会带出地图。
· 查看内容 = sweetdream_floor:astrology/list（本局已获得的人格/凡格/神格）。
"""
from argparse import ArgumentParser
from pathlib import Path
import io
import json

PACK = "zzzzzzzzzzzzzzzz_fallendream_starledger"
NS = "fallensheet:"
FLOOR = "sweetdream_floor:"
ACTIVE = "tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,scores={sd.floor_death=0}"
RUN = f"@a[{ACTIVE}]"
KEY = 'minecraft:echo_shard[minecraft:custom_data~{zx:["starledger"]}]'
LORE = [{"text": "右键查看本局天赋。", "color": "gray", "italic": False}]
ITEM = ("minecraft:echo_shard[minecraft:max_stack_size=1,"
        'minecraft:item_model="fallendream:starledger",'
        'minecraft:item_name={text:"星格",bold:true,color:"light_purple",italic:false},'
        f'minecraft:lore={json.dumps(LORE, ensure_ascii=False, separators=(",", ":"))},'
        'minecraft:custom_data={zx:["starledger"],fd_text:1b},'
        "minecraft:consumable={animation:\"none\",consume_seconds:0,"
        'has_consume_particles:false,sound:"block.bamboo_wood_button.click_off"}]')


def j(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def stage(world):
    root = Path(world) / "datapacks" / PACK
    def write(rel, text):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with io.open(path, "w", encoding="utf8", newline="\n") as f:
            f.write(text.rstrip("\n") + "\n")

    def mc(name, *rows):
        write("data/" + name.split(":", 1)[0] + "/function/"
              + name.split(":", 1)[1] + ".mcfunction", "\n".join(rows))

    write("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 星格"}}))
    for event in ("load", "tick"):
        write(f"data/minecraft/tags/function/{event}.json", j({"values": [NS + event]}))
    emit(mc, write)


def emit(mc, write):

    mc(NS + "load",
       "scoreboard objectives add fs.clock dummy",
       "scoreboard objectives add fs.slot dummy",
       "scoreboard players add #fs_clock fs.clock 0")
    # 每 20 tick 补一次、清一次。用 items 一次判定整组槽位，不逐格扫。
    mc(NS + "tick",
       "scoreboard players add #fs_clock fs.clock 1",
       "execute if score #fs_clock fs.clock matches 20.. run scoreboard players set #fs_clock fs.clock 0",
       "execute unless score #fs_clock fs.clock matches 0 run return 0",
       "function " + NS + "return",
       "execute as @a[tag=!sd.floor_run] run function " + NS + "strip",
       "execute as " + RUN + " run function " + NS + "ensure")
    mc(NS + "strip",
       f"clear @s {KEY}")
    mc(NS + "ensure",
       "execute if entity @s[tag=fs.pending] run return 0",
       *(f"execute if items entity @s {where} {KEY} run return 0"
         for where in ("hotbar.*", "inventory.*", "weapon.offhand")),
       "function " + NS + "give")
    mc(NS + "give", "give @s " + ITEM)
    mc(NS + "use",
       "advancement revoke @s only " + FLOOR + "item/starledger",
       f"execute unless entity @s[{ACTIVE}] run return 0",
       "tag @s remove fs.off",
       f"execute unless items entity @s weapon.mainhand {KEY} "
       f"if items entity @s weapon.offhand {KEY} run tag @s add fs.off",
       "execute store result score @s fs.slot run data get entity @s SelectedItemSlot",
       "function " + NS + "report",
       "tag @s add fs.pending",
       "schedule function " + NS + "return 1t")
    mc(NS + "report",
       'tellraw @s {text:"本局天赋",color:"light_purple"}',
       "function " + FLOOR + "astrology/list")
    mc(NS + "return",
       f"execute as @a[tag=fs.pending,{ACTIVE}] run function {NS}return_player",
       "tag @a[tag=fs.off] remove fs.off",
       "tag @a[tag=fs.pending] remove fs.pending")
    mc(NS + "return_player",
       "tag @s remove fs.pending",
       f"execute if entity @s[tag=fs.off] unless items entity @s weapon.offhand * run return run item replace entity @s weapon.offhand with {ITEM}",
       *(f"execute if entity @s[tag=!fs.off,scores={{fs.slot={slot}}}] unless items entity @s hotbar.{slot} * "
         f"run return run item replace entity @s hotbar.{slot} with {ITEM}" for slot in range(9)),
       f"function {NS}ensure")

    write("data/" + FLOOR.split(":", 1)[0] + "/advancement/item/starledger.json", j({
        "criteria": {"use": {"trigger": "minecraft:consume_item", "conditions": {
            "item": {"items": "minecraft:echo_shard",
                     "predicates": {"minecraft:custom_data": {"zx": ["starledger"]}}}}}},
        "rewards": {"function": NS + "use"}}))


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("world")
    stage(cli.parse_args().world)
    print("starledger staged")
