"""Build the scoped second-floor gameplay pack against the installed map."""

from argparse import ArgumentParser
from pathlib import Path

from dream_items import ItemOverlay, j
from migrate_world_resources import MASTER, WORLD
import mine_events
import mine_routes
from mine_routes import DIM, F, G, M, RUN, STATE, put


PACK = "zzzzzzzzzzzzzzzzzzzzzzz_fallendream_mine_play"
ICON = Path("assets/fallenroute")
ICON_FILES = (
    ICON/"items/panel/icon_mineyard.json",
    ICON/"models/item/panel/icon_mineyard.json",
    ICON/"textures/item/panel/icon_mineyard.png",
)


def stage(source, output, ordered_packs=None):
    p = ItemOverlay(output, source)
    p.packs = [pack for pack in (ordered_packs or p.packs) if pack.name != PACK]
    p.asset("pack.mcmeta", j({"pack":{"pack_format":71,"description":"坠梦 · 矿洞巷道与事件"}}))
    p.asset("data/minecraft/tags/function/tick.json", j({"values":[M+"cart/tick"]}))
    p.mc("fallenroute:floor/name/mineyard", 'title @s actionbar {text:"矿场",color:"dark_aqua"}')
    mine_routes.graph(p)
    mine_routes.collapse(p)
    mine_routes.gates_and_maps(p)
    mine_routes.cart(p)
    mine_events.stage(p)
    path=F+"room/arrive"
    rows=(p.root/p.path(path)).read_text(encoding="utf8").splitlines()
    p.mc(path,
         *rows[:4],
         f'execute if dimension {DIM} if data storage {RUN} inspected{{kind:"mineyard"}} run function {M}cart/ensure with storage {RUN} inspected',
         *rows[4:])
    put(p,"cart/ensure",f"$execute positioned $(x) 80 $(z) align xyz run function {M}cart/place")
    # Remove old carts during isolated generation. Do this before the new
    # floor rooms are furnished and their vehicles are placed.
    p.mc(G+"gen/clear",
         f'execute if dimension {DIM} run kill @e[type=minecraft:minecart,tag=sd.mine_cart,distance=0..]',
         *p.read(G+"gen/clear"))
    for function in ("run/exit","run/stale"):
        path=F+function
        p.mc(path,"tag @s remove sd.mine_menu","tag @s remove sd.mine_bypass","tag @s remove sd.mine_paying",*p.read(path))


def resources():
    from PIL import Image, ImageDraw

    item, model, texture = (MASTER/path for path in ICON_FILES)
    for path in (item,model,texture):
        path.parent.mkdir(parents=True,exist_ok=True)
    item.write_text(j({"model":{"type":"minecraft:model","model":"fallenroute:item/panel/icon_mineyard"}})+"\n",
                    encoding="utf8")
    old = model.with_name("icon_forge.json").read_text(encoding="utf8")
    model.write_text(old.replace("icon_forge","icon_mineyard"),encoding="utf8")
    source=texture.with_name("icon_forge.png")
    with Image.open(source) as prior:
        size=prior.size
    art=Image.new("RGBA",(16,16))
    d=ImageDraw.Draw(art)
    d.polygon([(1,5),(14,5),(14,8),(12,12),(11,12),(11,14),(9,14),(9,13),
               (6,13),(6,14),(4,14),(4,12),(3,12),(1,8)],fill="#30251f")
    d.polygon([(2,7),(13,7),(11,11),(4,11)],fill="#686765")
    d.line((2,6,13,6),fill="#b4afa0",width=1)
    d.line((3,8,12,8),fill="#8b877c",width=1)
    d.line((5,11,10,11),fill="#514b44",width=1)
    d.rectangle((4,12,5,13),fill="#a98056")
    d.rectangle((10,12,11,13),fill="#a98056")
    d.polygon([(5,5),(6,3),(8,3),(9,5)],fill="#a47a57")
    d.polygon([(8,5),(10,2),(12,3),(13,5)],fill="#bd9a6a")
    art.resize(size,Image.Resampling.NEAREST).save(texture)


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path,default=WORLD/"datapacks")
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--resources",action="store_true")
    options=parser.parse_args()
    stage(options.source,options.output)
    if options.resources:
        resources()
