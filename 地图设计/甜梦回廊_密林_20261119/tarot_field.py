"""Arena features, fallen tokens, stars, and position echoes."""
import math
from tarot_floor import T,M
from tarot_arcana import A,ACTORS,ALIVE,FIELDS,dispatch


ZONE_PIECES = {
    "empress": (6,"#b6e094","flowering_azalea",((-5,-4),(5,4))),
    "emperor": (7,"#dfb46d","chiseled_tuff",((-5,0),(5,0))),
    "hanged": (14,"#a9b9e5","amethyst_block",((-5,-4),(5,4))),
    "devil": (17,"#e46d85","crimson_nylium",((0,-5),(0,5))),
    "moon": (19,"#baa8eb","crying_obsidian",((-5,0),(5,0))),
    "sun": (20,"#f8c972","ochre_froglight",((0,-5),)),
}


def fields(p):
    def f(path,*rows):
        p.ft("arc/"+path,*rows)

    f("setup",*(dispatch(card,"field/build_"+name) for name,(card,*_) in ZONE_PIECES.items()))
    for name,(card,color,block,positions) in ZONE_PIECES.items():
        f("field/build_"+name,*(f"execute positioned ~{x} ~ ~{z} run function {A}field/place_{name}" for x,z in positions))
        f("field/place_"+name,
            'summon minecraft:marker ~ ~ ~ {Tags:["ft.field","ft.zone_marker"]}',
            f'summon minecraft:block_display ~ ~.09 ~ {{Tags:["ft.field","ft.zone_decor"],'
            f'block_state:{{Name:"minecraft:{block}"}},brightness:{{block:15,sky:15}},'
            'transformation:{translation:[-.34f,0f,-.34f],scale:[.68f,.32f,.68f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}')
        args=rgb(color)
        f("field/ring_"+name,
            *(f'particle minecraft:dust{{color:[{args}],scale:.9}} ~{math.cos(n*math.tau/12)*2.6:.3f} ~.09 '
              f'~{math.sin(n*math.tau/12)*2.6:.3f} 0 0 0 0 1 force @a[distance=..28]' for n in range(12)))
        f("field/ring_at_"+name,
            f"execute at @e[tag=ft.zone_marker,distance=0..] run function {A}field/ring_{name}")
    f("field_tick",
        *(f"execute if score #card {M} matches {card} run function {A}field/tick_{name}" for name,(card,*_) in ZONE_PIECES.items()),
        f"scoreboard players operation #spark {M} = #age {M}",f"scoreboard players set #eight {M} 8",
        f"scoreboard players operation #spark {M} %= #eight {M}",
        *(f"execute if score #spark {M} matches 0 if score #card {M} matches {card} run function {A}field/ring_at_{name}"
          for name,(card,*_) in ZONE_PIECES.items()),
        dispatch(12,"wheel/tick"),dispatch(15,"death/tick"),dispatch(18,"star/tick"),
        dispatch(21,"judgement/tick"),dispatch(22,"world/tick"),
        f"execute as @e[tag=ft.burst,distance=0..] at @s run function {A}field/burst_tick")
    f("field/zones",
        f"scoreboard players set {ALIVE} ft.zone 0",
        f"execute at @e[tag=ft.zone_marker,distance=0..] run scoreboard players set {ALIVE.replace('distance=0..','distance=..2.7')} ft.zone 1")
    f("field/tick_empress",
        f"execute if score #age {M} matches 70 if score #reverse {M} matches 0 at @e[tag=ft.zone_marker,distance=0..] run function {A}empress/heal",
        f"execute if score #reverse {M} matches 1 if score #age {M} matches 70.. run function {A}empress/hazard")
    f("empress/heal",
        "particle minecraft:heart ~ ~.7 ~ 1 .25 1 .05 16 force @a[distance=..30]",
        f"execute as {ALIVE.replace('distance=0..','distance=..2.7')} at @s run function {A}empress/heal_one")
    f("empress/heal_one",
        f"execute if entity @s[type=minecraft:player] run return run function {T}love/heal_player {{amount:5}}",
        f"execute store result score #enemy_hp {M} run data get entity @s Health 1000",
        f"execute store result score #enemy_max {M} run attribute @s minecraft:max_health get 1000",
        f"execute if score #enemy_hp {M} < #enemy_max {M} run function {T}love/heal_enemy {{amount:10000}}")
    f("empress/hazard",
        f"scoreboard players operation #flower {M} = #age {M}",
        f"scoreboard players set #flower_period {M} 35",
        f"scoreboard players operation #flower {M} %= #flower_period {M}",
        f"execute if score #flower {M} matches 0 at @e[tag=ft.zone_marker,distance=0..] run function {A}field/blast {{radius:2.7,hp:3}}")
    f("field/tick_emperor",f"function {A}field/zones",
      f"execute as {ALIVE} run function {A}emperor/knockback")
    f("emperor/knockback",
        "execute if score @s ft.zone matches 0 if entity @s[tag=ft.effects] run return run function fallentarot:arc/field/unzone",
        "execute unless score @s ft.zone matches 1 run return 0",
        "execute if entity @s[tag=ft.effects] run return 0","tag @s add ft.effects",
        f"execute if score #reverse {M} matches 0 run attribute @s minecraft:knockback_resistance modifier add fallentarot:field .65 add_value",
        f"execute if score #reverse {M} matches 1 run attribute @s minecraft:knockback_resistance modifier add fallentarot:field -.65 add_value")
    f("field/unzone","tag @s remove ft.effects",
      *(f"attribute @s minecraft:{kind} modifier remove fallentarot:field" for kind in ("knockback_resistance","gravity","jump_strength")))
    f("field/tick_hanged",f"function {A}field/zones",f"execute as {ALIVE} at @s run function {A}hanged/vertical")
    f("hanged/vertical",
        f"execute if score #reverse {M} matches 0 run return run function {A}hanged/lift",
        f"execute if score @s ft.zone matches 0 if entity @s[tag=ft.effects] run return run function {A}field/unzone",
        "execute unless score @s ft.zone matches 1 run return 0",
        "execute if entity @s[tag=ft.effects] run return 0","tag @s add ft.effects",
        "attribute @s minecraft:gravity modifier add fallentarot:field 1.1 add_multiplied_total",
        "attribute @s minecraft:jump_strength modifier add fallentarot:field -.90 add_multiplied_total")
    f("hanged/lift",
        "execute unless score @s ft.zone matches 1 run return 0",
        "execute if entity @s[tag=ft.effects] run return 0",
        "tag @s add ft.effects","effect give @s minecraft:levitation 1 1 true",
        "particle minecraft:reverse_portal ~ ~.2 ~ .3 .35 .3 .03 10 force @a[distance=..28]")
    f("field/tick_devil",f"function {A}field/zones",
        f"execute as {ALIVE[:-1]},scores={{ft.zone=1,ft.flag=0}}] at @s run function {A}devil/altar")
    f("devil/altar",
        f"execute store result score #altar_hp {M} run data get entity @s Health 1000",
        f"execute if score #reverse {M} matches 0 if score @s ft.side matches 1 if score #altar_hp {M} matches ..3000 run return 0",
        f"execute if score #reverse {M} matches 0 if score @s ft.side matches 2 if score #altar_hp {M} matches ..8000 run return 0",
        "scoreboard players set @s ft.flag 1","scoreboard players set @s ft.token 1",
        f"execute if score #reverse {M} matches 0 run function {A}devil/pay",
        f"execute if score #reverse {M} matches 1 run scoreboard players set @s ft.delay 80",
        "particle minecraft:flame ~ ~1 ~ .3 .4 .3 .035 12 force @a[distance=..28]")
    f("devil/pay",
        f"execute if score @s ft.side matches 1 run function {A}damage {{hp:3}}",
        f"execute if score @s ft.side matches 2 run function {A}damage {{hp:8}}")
    f("devil/tick",
        "execute unless score @s ft.delay matches 1.. run return 0","scoreboard players remove @s ft.delay 1",
        f"execute if score @s ft.delay matches 0 if score @s ft.token matches 1 run function {A}devil/failed")
    f("devil/failed","scoreboard players set @s ft.token 0",f"function {A}devil/pay")
    f("devil/hit","execute unless score @s ft.token matches 1 run return 0","scoreboard players set @s ft.token 0",
       "scoreboard players set @s ft.delay 0",f'function {A}percent {{pct:70,output:"extra"}}')
    f("field/tick_moon",f"function {A}field/zones",
        f"execute as {ALIVE[:-1]},scores={{ft.zone=1,ft.flag=0}}] at @s run function {A}moon/begin")
    f("moon/begin","scoreboard players set @s ft.flag 1",
        f"execute if score #reverse {M} matches 0 run scoreboard players set @s ft.token 1",
        f"execute if score #reverse {M} matches 0 run function {A}field/shadow {{age:100,target:0}}",
        f"execute if score #reverse {M} matches 1 if score @s ft.side matches 1 run function {A}field/shadow {{age:28,target:2}}",
        f"execute if score #reverse {M} matches 1 if score @s ft.side matches 2 run function {A}field/shadow {{age:28,target:1}}")
    f("field/tick_sun", f"function {A}field/zones",
        f"scoreboard players operation #sun_clock {M} = #age {M}",
        f"scoreboard players set #sun_period {M} 240",
        f"scoreboard players operation #sun_clock {M} %= #sun_period {M}",
        f"execute if score #sun_clock {M} matches 120 run function {A}sun/move {{z:5}}",
        f"execute if score #sun_clock {M} matches 0 run function {A}sun/move {{z:-5}}")
    f("sun/move",
        "$tp @e[tag=ft.zone_marker,distance=0..,limit=1] ~ ~ ~$(z)",
        "$tp @e[tag=ft.zone_decor,distance=0..,limit=1] ~ ~.09 ~$(z)")
    f("sun/tick",
        f"execute if score #reverse {M} matches 1 if score @s ft.zone matches 0 run scoreboard players set @s ft.heat 0",
        f"execute if score #reverse {M} matches 1 if score @s ft.zone matches 1 if score @s ft.heat matches ..59 run scoreboard players add @s ft.heat 1",
        "execute if score @s ft.heat matches 60 run particle minecraft:flame ~ ~1 ~ .15 .3 .15 .015 1 force @a[distance=..20]",
        "execute unless score @s ft.ember matches 1.. run return 0",
        "scoreboard players remove @s ft.ember 1",
        f"execute if score @s ft.ember matches 0 run function {A}sun/burn",
        f"execute if score @s ft.ember matches 20 run function {A}sun/burn")
    f("sun/burn",
        "particle minecraft:flame ~ ~1 ~ .23 .25 .23 .025 8 force @a[distance=..24]",
        f"function {A}damage {{hp:2}}")
    f("field/blast",
        f"$execute as {ALIVE.replace('distance=0..','distance=..$(radius)')} run function {A}damage {{hp:$(hp)}}",
        "particle minecraft:sweep_attack ~ ~.75 ~ .65 .4 .65 0 8 force @a[distance=..30]",
        "playsound minecraft:block.amethyst_block.break master @a[distance=..24] ~ ~ ~ .67 .8")
    f("field/hostile_burst",
        f"scoreboard players operation #side {M} = @s ft.side",
        f"$execute as {ALIVE.replace('distance=0..','distance=..$(radius)')} unless score @s ft.side = #side {M} run function {A}damage {{hp:$(hp)}}",
        "particle minecraft:end_rod ~ ~.75 ~ .57 .45 .57 .045 12 force @a[distance=..30]")
    f("field/shadow",
        'summon minecraft:item_display ~ ~1.1 ~ {Tags:["ft.field","ft.ghost"],item:{id:"minecraft:paper",count:1,'
        'components:{"minecraft:item_model":"fallentarot:back"}},billboard:"center",brightness:{block:15,sky:15},'
        'transformation:{translation:[0f,0f,0f],scale:[.42f,.65f,.42f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
        f"$execute summon minecraft:marker run function {A}field/burst_init {{age:$(age),target:$(target)}}")
    f("field/burst_init","tag @s add ft.field","tag @s add ft.burst",
        "$scoreboard players set @s ft.age $(age)","$scoreboard players set @s ft.side $(target)")
    f("field/burst_tick",
        "scoreboard players remove @s ft.age 1",
        "execute if score @s ft.age matches 1.. run particle minecraft:reverse_portal ~ ~.4 ~ .61 .3 .61 .02 3 force @a[distance=..28]",
        f"execute if score @s ft.age matches ..0 run function {A}field/burst_finish")
    f("field/burst_finish",
        f"execute if score @s ft.side matches 3 run function {A}field/blast {{radius:2.55,hp:6}}",
        *(f"execute if score @s ft.side matches {side} as {ALIVE[:-1].replace('distance=0..','distance=..2.55')},scores={{ft.side={side}}}] run function {A}damage {{hp:6}}" for side in (1,2)),
        "kill @e[tag=ft.ghost,distance=..1.35,sort=nearest,limit=1]","kill @s")
    tokens(p,f)
    finals(p,f)


def rgb(text):
    return ",".join(f"{int(text[i:i+2],16)/255:.3f}" for i in (1,3,5))


def tokens(p,f):
    f("death/notice","tag @s add ft.fallen_unit",
        f"execute if score #card {M} matches 12 if score #reverse {M} matches 1 run function {A}wheel/turn",
        f"execute if score #card {M} matches 15 if score #reverse {M} matches 0 run function {A}field/shadow {{age:18,target:3}}",
        f"execute if score #card {M} matches 15 if score #reverse {M} matches 1 run function {A}token/drop {{kind:1}}")
    f("death/tick",f"execute as @e[tag=ft.pickup,distance=0..] at @s run function {A}token/tick")
    f("star/tick",
        f"execute if score #age {M} matches 45 run function {A}token/drop {{kind:2}}",
        f"execute if score #age {M} matches 150 positioned ~5 ~ ~-4 run function {A}token/drop {{kind:2}}",
        f"execute as @e[tag=ft.pickup,distance=0..] at @s run function {A}token/tick")
    f("token/drop",f"$execute summon minecraft:marker run function {A}token/init {{kind:$(kind)}}")
    f("token/init","tag @s add ft.field","tag @s add ft.pickup","$scoreboard players set @s ft.flag $(kind)",
        "scoreboard players set @s ft.age 150")
    collector=ALIVE[:-1].replace("distance=0..","distance=..1.25")+",sort=nearest,limit=1,scores={ft.token=0,ft.delay=0}]"
    f("token/tick",
        "scoreboard players remove @s ft.age 1",
        "execute if score @s ft.age matches ..0 run return run kill @s",
        'execute if score @s ft.flag matches 1 run particle minecraft:dust{color:[.65,.48,.8],scale:1.3} ~ ~.55 ~ .18 .2 .18 0 5 force @a[distance=..30]',
        "execute if score @s ft.flag matches 2 run particle minecraft:end_rod ~ ~.58 ~ .18 .2 .18 .025 5 force @a[distance=..30]",
        f"execute if entity {collector} run function {A}token/collect")
    f("token/collect",
        f"execute unless score #card {M} matches 18 run scoreboard players set {collector} ft.token 1",
        f"execute if score #card {M} matches 18 if score #reverse {M} matches 0 run scoreboard players set {collector} ft.token 1",
        f"execute if score #card {M} matches 18 if score #reverse {M} matches 1 run scoreboard players set {collector} ft.delay 30",
        "playsound minecraft:entity.experience_orb.pickup master @a[distance=..20] ~ ~ ~ .7 .74",
        "kill @s")
    f("star/track",
        "execute unless score @s ft.delay matches 1.. run return 0",
        "scoreboard players remove @s ft.delay 1",
        "particle minecraft:end_rod ~ ~2.2 ~ .17 .17 .17 .018 2 force @a[distance=..26]",
        f"execute if score @s ft.delay matches 0 run function {A}field/shadow {{age:15,target:3}}")
    f("wheel/tick",
        f"execute if score #reverse {M} matches 1 run return 0",
        f"scoreboard players operation #wheel_clock {M} = #age {M}",
        f"scoreboard players set #wheel_len {M} 120",
        f"scoreboard players operation #wheel_clock {M} %= #wheel_len {M}",
        f"execute if score #wheel_clock {M} matches 0 run function {A}wheel/turn")
    f("wheel/turn",
        f"scoreboard players add #wheel {M} 1",
        f"execute if score #wheel {M} matches 3.. run scoreboard players set #wheel {M} 0",
        *(f'execute if score #wheel {M} matches {i} run title @a[tag=ft.in_fight,distance=0..] actionbar '
          f'{{text:"命运之轮 · {name}",color:"gold"}}' for i,name in enumerate(("近击","远击","护卫"))))


def finals(p,f):
    f("judgement/tick",f"execute if score #age {M} matches 400 run function {A}judgement/pick")
    rows=[]
    for side in (1,2):
        actors=f"{ALIVE[:-1]},scores={{ft.side={side},ft.sum=1..}}]"
        rows.extend((
            f"scoreboard players set #best_sum {M} 0",
            f"execute as {actors} run scoreboard players operation #best_sum {M} > @s ft.sum",
            f"scoreboard players set #best_id {M} 2147483647",
            f"execute as {actors} if score @s ft.sum = #best_sum {M} run scoreboard players operation #best_id {M} < @s ft.id",
            f"execute as {actors} if score @s ft.id = #best_id {M} at @s run function {A}judgement/mark",
        ))
    f("judgement/pick",*rows)
    f("judgement/mark","scoreboard players set @s ft.token 1",
        "effect give @s minecraft:glowing 5 0 false",
        "playsound minecraft:block.bell.use master @a[distance=..25] ~ ~ ~ .65 1.28")
    f("world/tick",
        f"execute if score #age {M} matches 120 as {ALIVE} at @s run function {A}world/record",
        f"execute if score #age {M} matches 240 if score #reverse {M} matches 0 as {ALIVE[:-1]},scores={{ft.flag=1}}] run function {A}world/return",
        f"execute if score #age {M} matches 240 run kill @e[tag=ft.world_icon,distance=0..]")
    f("world/record",f"function {A}sample_position","scoreboard players set @s ft.flag 1",
        'summon minecraft:item_display ~ ~.85 ~ {Tags:["ft.field","ft.world_icon"],billboard:"center",brightness:{block:15,sky:15},'
        'item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"fallentarot:world"}},'
        'transformation:{translation:[0f,0f,0f],scale:[.32f,.48f,.32f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}',
        f"execute if score #reverse {M} matches 1 run function {A}field/shadow {{age:120,target:3}}")
    f("world/return",
        *(f"execute store result storage {FIELDS} saved.{axis} double .01 run scoreboard players get @s ft.{axis}" for axis in "xyz"),
        f"function {A}world/land with storage {FIELDS} saved")
    f("world/land",
        '$execute positioned $(x) $(y) $(z) if block ~ ~ ~ #sweetdream_floor:room_air if block ~ ~1 ~ #sweetdream_floor:room_air '
        f'unless block ~ ~-1 ~ #sweetdream_floor:room_air run function {A}world/move')
    f("world/move",
        f"execute if entity @s[tag=sd.stag.body] run return run function {A}world/move_stag",
        "tp @s ~ ~ ~")
    f("world/move_stag",
        *(f"execute unless block ~{x} ~{y} ~{z} #sweetdream_floor:room_air run return 0"
          for x,z in ((-1,-1),(-1,1),(1,-1),(1,1),(0,0)) for y in (0,1,2)),
        "execute if entity @e[type=marker,tag=sd.stag.actor,distance=..42,limit=1] run tp @s ~ ~ ~",
        "tp @e[type=marker,tag=sd.stag.actor,distance=..42,limit=1] ~ ~ ~",
        "tp @e[type=item_display,tag=sd.stag.rig,distance=..42,limit=1] ~ ~ ~")
