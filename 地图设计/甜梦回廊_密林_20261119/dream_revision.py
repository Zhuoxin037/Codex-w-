"""Build the shared service rooms and the current balance patch."""
from argparse import ArgumentParser
from pathlib import Path

from dream_items import ItemOverlay, j
from dream_service_rooms import rooms
from migrate_world_resources import ROOT, WORLD


PACK = "zzzzzzzzzzz_fallendream_revision"


def weapon(pack):
    folder = ROOT / "fallendream/data"
    names = ("equipment/staff/mana_crystal/attack", "equipment/staff/mana_crystal/give",
             "equipment/staff/mana_crystal/skill", "profession/mage/crystal_pulse")
    for name in names:
        fn = "fallendream:" + name
        pack.mc(fn, *(folder / pack.path(fn).removeprefix("data/")).read_text(encoding="utf8").splitlines())
    name = "fallendream:lore/base_dispatch"
    key = 'src{id:"mana_crystal"}'
    edited = (folder / pack.path(name).removeprefix("data/")).read_text(encoding="utf8").splitlines()
    lore = next(row for row in edited if key in row and " lore set value " in row)
    pack.mc(name, *(lore if key in row and " lore set value " in row else row for row in pack.read(name)))


def build(source, target, expand=False):
    pack = ItemOverlay(target, source)
    pack.packs = sorted((path for path in source.iterdir() if path.is_dir() and path.name != PACK
                         and path.name != "zzzzzzzzzzzz_fallendream_navigation"), reverse=True)
    pack.asset("pack.mcmeta", j({"pack": {"pack_format": 71, "description": "坠梦 · 功能房与平衡调整"}}))
    weapon(pack)
    rooms(pack)
    if expand:
        from dream_talent_revision import stage
        from dream_item_revision import items
        stage(pack)
        items(pack)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=WORLD / "datapacks")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expand", action="store_true")
    args = parser.parse_args()
    build(args.source, args.output, args.expand)
