"""Cabinet, map and localized assets for the floor feedback pack."""
import json
from random import Random

from PIL import Image, ImageDraw
from route_trial_art import glyph, panel_entries


def write_assets(root):
    for rel, blob in panel_entries("icon_item_room",glyph("item_room")):
        save(root/rel,blob)
    cabinet=root/"assets/fallenrooms/textures/item/folio.png"
    cabinet.parent.mkdir(parents=True,exist_ok=True)
    folio().save(cabinet)
    seen=root/"assets/fallenroute/textures/item/panel/seen.png"
    image=Image.new("RGBA",(32,32))
    d=ImageDraw.Draw(image)
    d.rectangle((2,2,29,29),fill=(45,103,98,52),outline="#446f65",width=3)
    d.line((5,5,26,5),fill="#89a890")
    d.line((5,5,5,26),fill="#89a890")
    seen.parent.mkdir(parents=True,exist_ok=True)
    image.save(seen)
    for locale, messages in (
        ("zh_cn",("%1$s 倒在梦境的重击下","%1$s 在与 %2$s 交战时倒下了","%1$s 被 %2$s 用 %3$s 击倒了")),
        ("en_us",("%1$s fell to a blow in the dream","%1$s fell while fighting %2$s","%1$s was slain by %2$s using %3$s")),
    ):
        save(root/f"assets/fallenfix/lang/{locale}.json",
             json.dumps({"death.attack.fallendream.forest_impact":messages[0],
                         "death.attack.fallendream.forest_impact.player":messages[1],
                         "death.attack.fallendream.forest_impact.item":messages[2],
                         "death.attack.mob.player":messages[1],
                         "death.attack.mob.item":messages[2]},
                        ensure_ascii=False,indent=2).encode("utf8"))


def save(path,blob):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(blob)


def folio():
    image=Image.new("RGBA",(256,121))
    d=ImageDraw.Draw(image)
    d.rectangle((6,6,249,114),fill="#33251c",outline="#241d15")
    d.rectangle((9,9,246,111),fill="#654a31")
    rng=Random(181)
    for row in range(11,110):
        y=row//12
        d.line((10,row,245,row),fill=rng.choice(("#654a31","#674c33","#61472f","#694e34")))
        if row%12==0:
            d.line((10,row,245,row),fill="#593c28")
            d.line((75+y%2*66,row+1,75+y%2*66,row+11),fill="#593c28")
    d.rectangle((12,10,243,12),fill="#896546")
    d.rectangle((12,107,243,110),fill="#483326")
    d.rectangle((15,40,240,102),fill="#37291e")
    for x in (38,96,160,218):
        d.rectangle((x-21,47,x+21,98),fill="#95724e")
        d.rectangle((x-20,48,x+20,96),outline="#402f24",width=2)
        d.rectangle((x-17,51,x+17,92),fill="#271f18")
        d.line((x-18,94,x+18,94),fill="#b18c63")
    d.rectangle((126,41,129,102),fill="#5d442d")
    return image.resize((512,242),Image.Resampling.NEAREST)
