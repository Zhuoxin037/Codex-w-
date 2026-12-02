"""Mine attacks, collision checks and the two death-triggered transitions."""

from mine_combat import ACTIVE, AIR, AUDIENCE, CREATURES, N, near


def block_dust(block):
    return f"minecraft:block{{block_state:{{Name:\"minecraft:{block}\"}}}}"


def ring(radius, y, dust, sides=16):
    from math import cos, pi, sin
    return [
        f"particle {dust} ~{radius*cos(i*2*pi/sides):.3f} ~{y} ~{radius*sin(i*2*pi/sides):.3f} 0 0 0 0 1 normal"
        for i in range(sides)
    ]


def walkers(p):
    clear = f"if block ~ ~ ~ {AIR} if block ~ ~1 ~ {AIR} unless block ~ ~-1 ~ {AIR}"
    p.mob("step", f"$execute rotated ~ 0 positioned ^ ^ ^$(distance) {clear} run tp @s ~ ~ ~ ~ 0")
    p.mob("stone/tick",
          f"execute if entity @s[tag=fm.leap] run return run function {N}stone/leap",
          f"execute unless entity {near(2.7)} run scoreboard players set @s fm.age 0",
          f"execute if entity {near(2.7)} run scoreboard players add @s fm.age 1",
          f"execute if score @s fm.age matches 1 run playsound minecraft:block.stone.hit hostile {AUDIENCE} ~ ~ ~ .72 1.55",
          f"execute if score @s fm.age matches 1.. run particle {block_dust('stone')} ~ ~.6 ~ .12 .15 .12 .15 3 normal",
          f"execute if score @s fm.age matches 20.. facing entity {near(2.7)} feet rotated ~ 0 run return run function {N}stone/start",
          f"execute unless entity {near(1.1)} if entity {near(28)} facing entity {near(28)} feet "
          f'run function {N}step {{distance:".24"}}')
    p.mob("stone/start", "tp @s ~ ~ ~ ~ 0", "tag @s add fm.leap", "scoreboard players set @s fm.age 0",
          f"playsound minecraft:entity.slime.jump_small hostile {AUDIENCE} ~ ~ ~ .85 .9")
    p.mob("stone/leap",
          "scoreboard players add @s fm.age 1",
          f"execute positioned ~ ~-.32 ~ if entity {near(1)} run return run function {N}stone/impact",
          f"execute if score @s fm.age matches 8.. run return run function {N}stone/break",
          f"execute rotated ~ 0 positioned ^ ^ ^.5 unless block ~ ~ ~ {AIR} run return run function {N}stone/break",
          f"execute rotated ~ 0 positioned ^ ^ ^.5 unless block ~ ~1 ~ {AIR} run return run function {N}stone/break",
          "execute if score @s fm.age matches 1..3 rotated ~ 0 run tp @s ^ ^.22 ^.5 ~ 0",
          "execute if score @s fm.age matches 4 rotated ~ 0 run tp @s ^ ^ ^.48 ~ 0",
          "execute if score @s fm.age matches 5..7 rotated ~ 0 run tp @s ^ ^-.18 ^.46 ~ 0",
          f"particle {block_dust('stone')} ~ ~.55 ~ .17 .08 .17 .12 6 normal")
    p.mob("stone/impact",
          f"execute positioned ~ ~-.32 ~ run function {N}direct/regular {{reach:1}}",
          f"function {N}stone/break")
    p.mob("stone/break", f"particle {block_dust('stone')} ~ ~.55 ~ .3 .25 .3 .15 23 normal",
          f"playsound minecraft:block.stone.break hostile {AUDIENCE} ~ ~ ~ .95 1.36", "kill @s")
    p.mob("direct/regular",
          f'execute store result storage {N}work impact.amount double .001 run attribute @s minecraft:attack_damage get 1000',
          f'$data modify storage {N}work impact.reach set value $(reach)',
          f"function {N}direct/damage with storage {N}work impact")
    p.mob("direct/damage", "scoreboard players set @s fm.hit 0",
          f"$execute store success score @s fm.hit run damage {near('$(reach)')} $(amount) minecraft:mob_attack by @s")
    p.mob("caged/tick",
          "scoreboard players add @s fm.age 1",
          "execute if score @s fm.cool matches 1.. run scoreboard players remove @s fm.cool 1",
          f"execute if score @s fm.age matches 1 run function {N}caged/turn",
          f"execute if score @s fm.age matches 30.. run scoreboard players set @s fm.age 0",
          f"execute if score @s fm.age matches 1..22 run function {N}step {{distance:\".12\"}}",
          f'execute unless score @s fm.cool matches 1.. if entity {near(1.1)} run function {N}caged/touch')
    p.mob("caged/turn", "execute store result score #yaw fm.roll run random value -180..179",
          f"execute store result storage {N}work wander.yaw int 1 run scoreboard players get #yaw fm.roll",
          f"function {N}caged/face with storage {N}work wander")
    p.mob("caged/face", "$tp @s ~ ~ ~ $(yaw) 0")
    p.mob("caged/touch", "scoreboard players set @s fm.cool 18", f'function {N}direct/regular {{reach:1.1}}')
    p.mob("unbound/tick",
          "execute if score @s fm.cool matches 1.. run scoreboard players remove @s fm.cool 1",
          f"execute unless score @s fm.cool matches 1.. if entity {near(1.42)} run function {N}unbound/bite",
          f"execute unless entity {near(1.05)} if entity {near(28)} facing entity {near(28)} feet "
          f'run function {N}step {{distance:".31"}}')
    p.mob("unbound/bite", "scoreboard players set @s fm.cool 18",
          f'function {N}direct/regular {{reach:1.42}}',
          f"execute if score @s fm.hit matches 1 run damage {near(1.42)} 1 {N}true_hit by @s")


def watch(p):
    for kind in ("caged", "thrower"):
        p.mob("watch/" + kind, "scoreboard players add #id fm.id 1",
              "scoreboard players operation @s fm.id = #id fm.id",
              f"execute summon marker run function {N}watch/register {{kind:\"{kind}\"}}")
    p.mob("watch/register", "tag @s add fm.effect", "tag @s add fm.watch",
          "$tag @s add fm.watch_$(kind)", "scoreboard players operation @s fm.id = #id fm.id")
    p.mob("watch/tick", "scoreboard players operation #watch fm.id = @s fm.id",
          "tag @s add fm.observing", "scoreboard players set #alive fm.roll 0",
          f"execute as @e[tag=fm.actor,scores={{fm.id=1..}},distance=0..] if score @s fm.id = #watch fm.id "
          f"at @s run function {N}watch/save",
          "tag @s remove fm.observing",
          "execute if score #alive fm.roll matches 1 run return 0",
          f"execute if entity @s[tag=fm.watch_caged] run function {N}watch/release",
          f"execute if entity @s[tag=fm.watch_thrower] run function {N}watch/scatter",
          "kill @s")
    p.mob("watch/save", "tp @e[type=marker,tag=fm.observing,distance=0..,limit=1] ~ ~ ~",
          "scoreboard players set #alive fm.roll 1")
    p.mob("watch/release", f"playsound minecraft:block.deepslate.break hostile {AUDIENCE} ~ ~ ~ 1 .65",
          f"particle {block_dust('cobbled_deepslate')} ~ ~.8 ~ .55 .65 .55 .35 40 normal",
          f"function {N}spawn/unbound")
    p.mob("watch/scatter", "execute store result score #scatter fm.roll run random value 3..6",
          "execute store result score #turn fm.roll run random value 0..359",
          f"execute store result storage {N}work scatter.yaw int 1 run scoreboard players get #turn fm.roll",
          f"function {N}bomb/scatter with storage {N}work scatter")


def barreled_shots(p):
    lava_target = f"@p[{ACTIVE},tag=fm.lava_target,distance=..28]"
    p.mob("archer/tick", "scoreboard players add @s fm.age 1",
          f"execute if score @s fm.age matches 35.. if entity {near(22)} facing entity {near(22)} eyes "
          "rotated ~ 0 run tp @s ~ ~ ~ ~ 0",
          f"execute if score @s fm.age matches 35 run playsound minecraft:item.crossbow.loading_start hostile {AUDIENCE} ~ ~ ~ .72 .8",
          f"execute if score @s fm.age matches 52.. if entity {near(22)} run function {N}archer/fire")
    p.mob("archer/fire", "scoreboard players set @s fm.age 0",
          f"playsound minecraft:entity.skeleton.shoot hostile {AUDIENCE} ~ ~ ~ .9 .95",
          f'function {N}shot/launch {{kind:"archer"}}')
    p.mob("lava/tick", "scoreboard players add @s fm.age 1",
          f"execute if score @s fm.age matches 70 if entity {near(28)} run function {N}lava/aim",
          "execute if score @s fm.age matches 70..87 run particle minecraft:flame ~ ~1.55 ~ .52 .55 .52 .01 9 normal",
          *(f"execute if score @s fm.age matches {tick} if entity {lava_target} "
            f'run function {N}lava/fire' for tick in range(88, 113, 4)),
          f"execute if score @s fm.age matches 115.. run function {N}lava/rest")
    p.mob("lava/aim", "tag @a[tag=fm.lava_target,distance=0..] remove fm.lava_target",
          f"tag {near(28)} add fm.lava_target",
          f"playsound minecraft:block.lava.pop hostile {AUDIENCE} ~ ~ ~ 1 .65")
    p.mob("lava/fire", "execute store result score #attack fm.damage run attribute @s minecraft:attack_damage get 1000",
          f"execute positioned ~ ~1 ~ facing entity {lava_target} eyes summon marker "
          f'run function {N}shot/register {{kind:"lava"}}')
    p.mob("lava/rest", "tag @a[tag=fm.lava_target,distance=0..] remove fm.lava_target",
          "scoreboard players set @s fm.age 0")
    p.mob("shot/launch",
          "execute store result score #attack fm.damage run attribute @s minecraft:attack_damage get 1000",
          f"$execute positioned ~ ~1 ~ facing entity {near(28)} eyes summon marker run function {N}shot/register {{kind:\"$(kind)\"}}")
    p.mob("shot/register", "tag @s add fm.effect", "tag @s add fm.shot",
          "$tag @s add fm.shot_$(kind)", "tp @s ~ ~ ~ ~ ~",
          "scoreboard players operation @s fm.damage = #attack fm.damage",
          f'$function {N}shot/name_$(kind)')
    for kind in ("archer", "wall", "lava"):
        name = CREATURES[kind][2]
        p.mob("shot/name_" + kind, f'data merge entity @s {{CustomName:{{text:"{name}"}}}}')
    p.mob("shot/tick", "scoreboard players add @s fm.age 1",
          "execute if score @s fm.age matches 36.. run return run kill @s",
          f"execute if entity @s[tag=fm.shot_lava] run return run function {N}shot/lava",
          f"execute if entity @s[tag=fm.shot_archer] run return run function {N}shot/archer",
          f"function {N}shot/wall")
    for kind, distance, trail in (
        ("lava", .53, "minecraft:flame"),
        ("archer", .72, "minecraft:crit"),
        ("wall", .50, block_dust("tuff")),
    ):
        p.mob("shot/" + kind,
              f"execute positioned ^ ^ ^{distance/2} unless block ~ ~ ~ {AIR} run return run kill @s",
              f"execute positioned ^ ^ ^{distance} unless block ~ ~ ~ {AIR} run return run kill @s",
              f"execute positioned ^ ^ ^{distance/2} positioned ~ ~-1 ~ if entity {near(.83)} "
              f'run return run function {N}shot/impact {{kind:"{kind}"}}',
              f"execute positioned ^ ^ ^{distance} positioned ~ ~-1 ~ if entity {near(.83)} "
              f'run return run function {N}shot/impact {{kind:"{kind}"}}',
              f"particle {trail} ~ ~ ~ .06 .06 .06 .02 4 normal",
              f"tp @s ^ ^ ^{distance}")
    p.mob("shot/impact",
          f"execute store result storage {N}work shot.amount double .001 run scoreboard players get @s fm.damage",
          f"$function {N}shot/hit_$(kind) with storage {N}work shot", "kill @s")
    for kind in ("archer", "wall", "lava"):
        damage = N + "lava_hit" if kind == "lava" else "minecraft:mob_projectile"
        if kind == "archer":
            p.mob("shot/hit_archer",
                  f"$execute store success score @s fm.hit run damage {near(.83)} $(amount) {damage} by @s",
                  f"execute if score @s fm.hit matches 1 run effect give {near(.83)} minecraft:slowness 1 4 true")
        else:
            p.mob("shot/hit_" + kind, f"$damage {near(.83)} $(amount) {damage} by @s")


def bombs(p):
    axis = tuple(enumerate("xyz"))
    origin = [
        f"execute store result score #source fm.{coord} run data get entity @s Pos[{i}] 1000"
        for i, coord in axis
    ]
    p.mob("bomb/origin", *origin, "scoreboard players add #source fm.y 1150")
    p.mob("thrower/tick", "scoreboard players add @s fm.age 1",
          f"execute if score @s fm.age matches 80.. if entity {near(24)} run function {N}thrower/fire")
    p.mob("thrower/fire",
          "scoreboard players set @s fm.age 0",
          "execute store result score #attack fm.damage run attribute @s minecraft:attack_damage get 1000",
          f"function {N}bomb/origin",
          f"playsound minecraft:entity.snowball.throw hostile {AUDIENCE} ~ ~ ~ 1 .65",
          f"execute at {near(24)} positioned ~ ~.16 ~ summon marker run function {N}bomb/register {{kind:\"aimed\"}}")
    p.mob("bomb/scatter_origin", *origin, "scoreboard players add #source fm.y 500")
    p.mob("bomb/scatter",
          "scoreboard players set #attack fm.damage 10000",
          f"function {N}bomb/scatter_origin",
          *(f"$execute if score #scatter fm.roll matches {n}.. rotated $(yaw) 0 rotated ~{angle} 0 "
            f"positioned ^ ^.16 ^{reach} summon marker run function {N}bomb/register {{kind:\"scatter\"}}"
            for n, angle, reach in ((1,0,2.5),(2,120,2.9),(3,240,2.7),(4,60,3.4),(5,180,3.5),(6,300,3.2))),
          f"playsound minecraft:block.deepslate.break hostile {AUDIENCE} ~ ~ ~ 1 .58")
    warning = "minecraft:dust{color:[0.94,0.44,0.15],scale:0.85}"
    p.mob("bomb/register", "tag @s add fm.effect", "tag @s add fm.bomb",
          "$tag @s add fm.bomb_$(kind)", "scoreboard players operation @s fm.damage = #attack fm.damage",
          'data merge entity @s {CustomName:{text:"掷岩手"}}',
          f"execute if block ~ ~ ~ {AIR} unless block ~ ~-.25 ~ {AIR} run function {N}bomb/ring",
          *(command for i, coord in axis for command in (
              f"execute store result score @s fm.d{coord} run data get entity @s Pos[{i}] 1000",
              f"scoreboard players operation @s fm.d{coord} -= #source fm.{coord}",
              f"scoreboard players operation @s fm.{coord} = #source fm.{coord}",
              f"scoreboard players operation #next fm.{coord} = #source fm.{coord}",
          )),
          f"function {N}bomb/position")
    p.mob("bomb/position",
          *(f"execute store result storage {N}work point.{coord} double .001 run scoreboard players get #next fm.{coord}"
            for _, coord in axis),
          f"function {N}bomb/move with storage {N}work point")
    p.mob("bomb/move",
          f"$execute positioned $(x) $(y) $(z) if block ~ ~ ~ {AIR} run return run tp @s ~ ~ ~",
          "tag @s add fm.falling")
    p.mob("bomb/flight",
          *(command for _, coord in axis for command in (
              f"scoreboard players operation #next fm.{coord} = @s fm.d{coord}",
              f"scoreboard players operation #next fm.{coord} *= @s fm.age",
              f"scoreboard players operation #next fm.{coord} /= #flight fm.roll",
              f"scoreboard players operation #next fm.{coord} += @s fm.{coord}",
          )),
          "scoreboard players operation #height fm.roll = #flight fm.roll",
          "scoreboard players operation #height fm.roll -= @s fm.age",
          "scoreboard players operation #height fm.roll *= @s fm.age",
          "scoreboard players operation #height fm.roll *= #arc fm.roll",
          "scoreboard players operation #next fm.y += #height fm.roll",
          f"function {N}bomb/position")
    p.mob("bomb/tick", "scoreboard players add @s fm.age 1",
          f"execute if score @s fm.age matches 45.. run return run function {N}bomb/burst",
          f"execute if entity @s[tag=fm.landed] run return run function {N}bomb/fuse",
          f"particle {block_dust('cobbled_deepslate')} ~ ~ ~ .12 .12 .12 .02 6 normal",
          f"execute if score @s fm.age matches ..16 unless entity @s[tag=fm.falling] run return run function {N}bomb/flight",
          f"execute unless block ~ ~-.3 ~ {AIR} run return run function {N}bomb/land",
          "tp @s ~ ~-.28 ~")
    p.mob("bomb/land", "tag @s add fm.landed", "scoreboard players set @s fm.cool 10",
          f"playsound minecraft:block.stone.place hostile {AUDIENCE} ~ ~ ~ .85 .7",
          f"function {N}bomb/ring")
    p.mob("bomb/ring", *ring(2.6, .07, warning))
    p.mob("bomb/fuse", "scoreboard players remove @s fm.cool 1",
          "particle minecraft:smoke ~ ~.25 ~ .09 .12 .09 .01 4 normal",
          f"execute if score @s fm.cool matches 6 run function {N}bomb/ring",
          f"execute if score @s fm.cool matches ..0 run function {N}bomb/burst")
    p.mob("bomb/burst",
          f"playsound minecraft:entity.generic.explode hostile {AUDIENCE} ~ ~ ~ .88 1.16",
          "particle minecraft:explosion ~ ~.55 ~ .4 .2 .4 .12 2 normal",
          f"particle {block_dust('cobbled_deepslate')} ~ ~.3 ~ .9 .5 .9 .1 30 normal",
          f"execute store result storage {N}work bomb.amount double .001 run scoreboard players get @s fm.damage",
          f"function {N}bomb/damage with storage {N}work bomb", "kill @s")
    p.mob("bomb/damage",
          f"$execute as {near(2.6, True)} run damage @s $(amount) minecraft:mob_attack by "
          "@e[type=marker,tag=fm.bomb,distance=..0.01,limit=1]",
          f"$execute if entity @s[tag=fm.bomb_scatter] as @e[tag=sd.floor_enemy,distance=..2.6] "
          "run damage @s $(amount) minecraft:mob_attack")


def stage(p):
    walkers(p)
    watch(p)
    barreled_shots(p)
    bombs(p)
