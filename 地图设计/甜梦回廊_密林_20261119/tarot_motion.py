"""Ward and movement rules used by Hierophant, Chariot, and Hermit."""
from tarot_floor import M,T
from tarot_arcana import A,ALIVE,PICK


WARD_EFFECTS=("slowness","weakness","poison","wither","blindness","darkness","mining_fatigue","hunger","nausea")


def motion(p):
    def f(path,*rows):
        p.ft("arc/"+path,*rows)
    f("hierophant/ward","scoreboard players set @s ft.flag 1")
    f("hierophant/tick","execute unless score @s ft.flag matches 1 run return 0",
        *(f'execute if data entity @s active_effects[{{id:"minecraft:{name}"}}] '
          f'run return run function {A}hierophant/consume {{effect:"{name}"}}' for name in WARD_EFFECTS))
    f("hierophant/consume",
        "scoreboard players set @s ft.flag 0",
        "$effect clear @s minecraft:$(effect)",
        f"scoreboard players operation #protected {M} = @s ft.side",
        f"$execute if score #reverse {M} matches 1 on attacker if entity @s[tag=ft.in_fight] "
        f"unless score @s ft.side = #protected {M} run effect give @s minecraft:$(effect) 3 0 true",
        "particle minecraft:enchant ~ ~1 ~ .31 .45 .31 .3 18 force @a[distance=..25]")
    f("hermit/tick",
        f"scoreboard players operation #hermit_side {M} = @s ft.side",
        f"scoreboard players set #near {M} 0",
        f"execute as {ALIVE.replace('distance=0..','distance=..6')} unless score @s ft.side = #hermit_side {M} "
        f"run scoreboard players set #near {M} 1",
        f"execute if score #reverse {M} = #near {M} run return run function {A}hermit/charge",
        "scoreboard players set @s ft.ward 0","scoreboard players set @s ft.run 0")
    f("hermit/charge",
        "execute if score @s ft.ward matches 4000.. run return 0",
        "scoreboard players add @s ft.run 1",
        f"execute if score @s ft.run matches 25.. run function {A}hermit/store")
    f("hermit/store","scoreboard players set @s ft.run 0","scoreboard players add @s ft.ward 1000",
      'particle minecraft:dust{color:[.59,.76,.69],scale:.83} ~ ~1 ~ .16 .24 .16 0 4 force @a[distance=..23]')
    f("hermit/receive",
        "execute unless score @s ft.ward matches 1.. run return 0",
        f"scoreboard players operation #restore {M} = @s ft.ward",
        f"scoreboard players operation #restore {M} < #loss {M}",
        f"scoreboard players operation @s ft.ward -= #restore {M}")
    chariot(p,f)


def chariot(p,f):
    f("chariot/tick",
        *(line for axis in ("x","z") for line in (
            f"scoreboard players operation #d{axis} {M} = @s ft.{axis}",
            f"execute store result score @s ft.{axis} run data get entity @s Pos[{0 if axis=='x' else 2}] 100",
            f"scoreboard players operation #d{axis} {M} -= @s ft.{axis}",
            f"scoreboard players operation #m{axis} {M} = #d{axis} {M}",
            f"scoreboard players operation #m{axis} {M} *= #d{axis} {M}")),
        f"execute if score #mx {M} matches ..35 if score #mz {M} matches ..35 run return run function {A}chariot/stop",
        f"execute if score #mx {M} matches 2500.. run return run function {A}chariot/reset",
        f"execute if score #mz {M} matches 2500.. run return run function {A}chariot/reset",
        "scoreboard players set @s ft.stop 0",
        f"scoreboard players set #heading {M} 0",
        *(f"execute {compare} if score #d{axis} {M} matches {sign} run scoreboard players set #heading {M} {i}"
          for i,(axis,sign,compare) in enumerate((
              ("x","1..",f"if score #mx {M} >= #mz {M}"),("x","..-1",f"if score #mx {M} >= #mz {M}"),
              ("z","1..",f"if score #mz {M} > #mx {M}"),("z","..-1",f"if score #mz {M} > #mx {M}")),1)),
        f"execute unless score @s ft.dir = #heading {M} run function {A}chariot/reset",
        f"scoreboard players operation @s ft.dir = #heading {M}",
        "execute unless score @s ft.run matches 18.. run scoreboard players add @s ft.run 1",
        f"execute if score @s ft.run matches 18 if score @s ft.token matches 0 run function {A}chariot/arm")
    f("chariot/reset","scoreboard players set @s ft.run 0","scoreboard players set @s ft.token 0")
    f("chariot/arm","scoreboard players set @s ft.token 1",
        "particle minecraft:crit ~ ~.45 ~ .3 .23 .3 .1 12 force @a[distance=..28]")
    f("chariot/stop",
        "execute unless score @s ft.stop matches 3.. run scoreboard players add @s ft.stop 1",
        "execute unless score @s ft.stop matches 3.. run return 0",
        "scoreboard players set @s ft.run 0",
        f"execute if score #reverse {M} matches 1 if score @s ft.token matches 1 run function {A}chariot/shock")
    f("chariot/hit",
        "execute unless score @s ft.token matches 1 run return 0",
        f"execute unless entity {PICK.replace('distance=0..','distance=..4')} run return 0",
        "scoreboard players set @s ft.token 0","scoreboard players set @s ft.run 0",
        f"execute at {PICK} facing entity @s feet as {PICK} run function {A}chariot/push")
    f("chariot/shock",
        "scoreboard players set @s ft.token 0","tag @s add ft.rush_source",
        f"scoreboard players operation #rush_side {M} = @s ft.side",
        f"execute as {ALIVE.replace('distance=0..','distance=..3.4')} unless score @s ft.side = #rush_side {M} "
        f"at @s facing entity @e[tag=ft.rush_source,distance=..5,limit=1] feet run function {A}chariot/push",
        "tag @s remove ft.rush_source","particle minecraft:sweep_attack ~ ~.7 ~ .6 .4 .6 .02 10 force @a[distance=..28]")
    f("chariot/push",
        f"execute positioned ^ ^ ^-.75 if block ~ ~ ~ #sweetdream_floor:room_air "
        f"if block ~ ~1 ~ #sweetdream_floor:room_air positioned ^ ^ ^-.75 "
        f"if block ~ ~ ~ #sweetdream_floor:room_air if block ~ ~1 ~ #sweetdream_floor:room_air "
        f"unless block ~ ~-1 ~ #sweetdream_floor:room_air if entity @e[tag=ft.center,distance=..12,limit=1] run tp @s ~ ~ ~")
