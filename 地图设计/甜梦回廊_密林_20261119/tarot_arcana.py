"""Shared fight sampling, defensive settlements and weapon-facing Major Arcana."""
from tarot_floor import F,T,R,S,M,PLAYERS,j

A=T+"arc/"
ACTORS="@e[tag=ft.in_fight,distance=0..]"
ALIVE="@e[tag=ft.in_fight,distance=0..,nbt=!{Health:0f}]"
PICK="@e[tag=ft.target,distance=0..,limit=1]"
ENEMIES="@e[tag=sd.floor_enemy,distance=0..,nbt=!{Health:0f}]"
FIELDS="fallentarot:arc_field"
OBJECTIVES=("hp","id","side","focus","streak","last","sum","flag","ward","debt","due","token","delay",
            "x","y","z","dir","run","stop","zone","heat","ember","clock","last_hit")


def dispatch(card,path,side=None):
    compare=f"if score #card {M} matches {card}"
    if side is not None:
        compare+=f" if score #reverse {M} matches {side}"
    return f"execute {compare} run function {A}{path}"


def scoped():
    return f"if score #armed {M} matches 1 if score #card {M} matches 4..22 if entity @s[tag=ft.in_fight]"


def arcana(p):
    p.ft("arc/load",*(f"scoreboard objectives add ft.{obj} dummy" for obj in OBJECTIVES))
    p.asset("data/fallentarot/damage_type/aftershock.json",j({"message_id":"magic","scaling":"never","exhaustion":0}))
    for tag in ("bypasses_armor","bypasses_cooldown","bypasses_effects","bypasses_enchantments","bypasses_shield"):
        p.asset(f"data/minecraft/tags/damage_type/{tag}.json",j({"values":[T+"aftershock"]}))
    p.ft("arc/start",
        f"$execute positioned $(x).5 81 $(z).5 run function {A}begin")
    p.ft("arc/begin",
        *(f"scoreboard players set #{key} {M} 0" for key in ("age","ids","wheel","guard","slash","used")),
        f"data remove storage {FIELDS} center",
        "execute summon minecraft:marker run function fallentarot:arc/center",
        f"function {A}register",
        f"function {A}setup")
    p.ft("arc/center","tag @s add ft.field","tag @s add ft.center",
        f"data modify storage {FIELDS} center set from entity @s Pos")
    p.ft("arc/register",
        f"execute as {PLAYERS[:-1]},tag=!ft.in_fight,gamemode=!creative,gamemode=!spectator] at @s run function {A}join {{side:1}}",
        f"execute as {ENEMIES[:-1]},tag=!ft.in_fight] at @s run function {A}join {{side:2}}")
    p.ft("arc/join",
        "tag @s add ft.in_fight",
        "$scoreboard players set @s ft.side $(side)",
        f"scoreboard players add #ids {M} 1",
        f"scoreboard players operation @s ft.id = #ids {M}",
        *(f"scoreboard players set @s ft.{o} {n}" for o,n in {
            "flag":0,"ward":0,"debt":0,"due":0,"streak":0,"sum":0,"last":-60,"zone":0,
            "heat":0,"token":0,"delay":0,"ember":0,"dir":0,"run":0,"stop":0,"focus":0,"last_hit":-100
        }.items()),
        f"function {A}sync",
        f"function {A}sample_position",
        dispatch(8,"hierophant/ward"))
    p.ft("arc/sync","execute store result score @s ft.hp run data get entity @s Health 1000")
    p.ft("arc/sample_position",*(f"execute store result score @s ft.{axis} run data get entity @s Pos[{i}] 100"
          for i,axis in enumerate("xyz")))
    p.ft("arc/tick",
        f"scoreboard players add #age {M} 1",
        f"function {A}register",
        f"execute as {ACTORS[:-1]},nbt={{Health:0f}},tag=!ft.fallen_unit] at @s run function {A}death/notice",
        f"execute as {ALIVE} at @s run function {A}observe",
        f"execute as {ALIVE} at @s run function {A}actor_tick",
        f"execute at @e[type=marker,tag=ft.center,distance=0..,limit=1] run function {A}field_tick")
    p.ft("arc/observe",
        f"scoreboard players operation #loss {M} = @s ft.hp",
        f"function {A}sync",
        f"scoreboard players operation #loss {M} -= @s ft.hp",
        f"execute if score #loss {M} matches 1.. if data entity @s HurtTime run function {A}received")
    p.ft("arc/received",
        # HP deltas outside a hit (equipment swaps, cap changes) are not attacks.
        f"execute store result score #hurt {M} run data get entity @s HurtTime",
        f"execute unless score #hurt {M} matches 8.. run return 0",
        f"scoreboard players operation #victim {M} = @s ft.side",
        f"scoreboard players set #extra {M} 0",
        f"scoreboard players set #restore {M} 0",
        "tag @s add ft.target",
        dispatch(5,"priestess/receive",1),dispatch(7,"emperor/receive",0),
        dispatch(11,"hermit/receive"),dispatch(12,"wheel/receive"),
        dispatch(13,"justice/receive"),dispatch(16,"temperance/receive"),
        dispatch(19,"moon/receive",0),dispatch(20,"sun/receive",1),dispatch(21,"judgement/receive",1),
        f"execute on attacker if entity @s[tag=ft.in_fight] unless score @s ft.side = #victim {M} at @s run function {A}outgoing",
        f"execute if score #restore {M} matches 1.. run function {A}restore",
        f"execute if score #extra {M} matches 1.. run function {A}add_damage",
        "tag @s remove ft.target")
    p.ft("arc/outgoing",
        f"scoreboard players operation @s ft.sum += #loss {M}",
        dispatch(4,"magician/hit"),dispatch(5,"priestess/hit",0),dispatch(7,"emperor/attack",1),
        dispatch(9,"chariot/hit",0),dispatch(10,"strength/hit"),dispatch(12,"wheel/hit"),
        dispatch(13,"justice/hit"),dispatch(15,"death/hit",1),dispatch(17,"devil/hit"),
        dispatch(18,"star/hit",0),dispatch(20,"sun/hit",0),dispatch(21,"judgement/hit",0),
        f"scoreboard players operation @s ft.last = #age {M}")
    p.ft("arc/percent",
        f"scoreboard players operation #math {M} = #loss {M}",
        f"$scoreboard players set #percent {M} $(pct)",
        f"scoreboard players operation #math {M} *= #percent {M}",
        f"scoreboard players operation #math {M} /= #100 {M}",
        f"$scoreboard players operation #$(output) {M} += #math {M}")
    p.ft("arc/restore",
        f"scoreboard players operation #restore {M} < #loss {M}",
        f"execute if entity @s[type=minecraft:player] run return run function {A}restore_player",
        f"execute store result score #cap {M} run attribute @s minecraft:max_health get 1000",
        f"scoreboard players operation #restore {M} += @s ft.hp",
        f"scoreboard players operation #restore {M} < #cap {M}",
        f"execute store result entity @s Health float .001 run scoreboard players get #restore {M}",
        f"function {A}sync")
    p.ft("arc/restore_player",
        f"scoreboard players set #thousand {M} 1000",
        f"scoreboard players operation #floor_limit {M} = #loss {M}",
        f"scoreboard players remove #floor_limit {M} 1000",
        f"scoreboard players operation #restore {M} < #floor_limit {M}",
        f"execute unless score #restore {M} matches 1000.. run return 0",
        f"scoreboard players operation #restore {M} /= #thousand {M}",
        f"scoreboard players operation #heal_pt zx.meta = #restore {M}",
        "function fallendream:lib/heal")
    p.ft("arc/add_damage",
        f"execute store result storage {FIELDS} strike.hp double .001 run scoreboard players get #extra {M}",
        f"function {A}damage with storage {FIELDS} strike")
    p.ft("arc/damage",f"$damage @s $(hp) {T}aftershock",f"function {A}sync")
    p.ft("arc/actor_tick",
        dispatch(8,"hierophant/tick"),dispatch(9,"chariot/tick"),dispatch(11,"hermit/tick"),
        dispatch(17,"devil/tick"),dispatch(18,"star/track",1),dispatch(20,"sun/tick"),
        f"execute if score @s ft.due matches 1.. run scoreboard players remove @s ft.due 1",
        f"execute if score @s ft.debt matches 1.. if score @s ft.due matches 0 run function {A}settle")
    p.ft("arc/settle",
        f"scoreboard players operation #extra {M} = @s ft.debt",
        "scoreboard players set @s ft.debt 0",
        "scoreboard players set @s ft.due 0",
        f"function {A}add_damage")
    p.ft("arc/clear",
        f"execute if score #card {M} matches 16 as {ALIVE[:-1]},scores={{ft.debt=1..}}] run function {A}settle",
        f"execute if score #card {M} matches 17 if score #reverse {M} matches 1 "
        f"as {ALIVE[:-1]},scores={{ft.delay=1..,ft.token=1}}] at @s run function {A}devil/failed",
        f"execute as {ACTORS} run function {A}remove",
        "kill @e[tag=ft.field,distance=0..]")
    p.ft("arc/remove",*(f"tag @s remove {tag}" for tag in ("ft.in_fight","ft.fallen_unit","ft.target","ft.effects")),
        *(f"attribute @s minecraft:{stat} modifier remove fallentarot:field" for stat in
          ("gravity","jump_strength","movement_speed","attack_speed","knockback_resistance")))
    hit_cards(p)
    from tarot_field import fields
    fields(p)
    from tarot_motion import motion
    motion(p)


def hit_cards(p):
    def f(path,*rows):
        p.ft("arc/"+path,*rows)

    def pct(n,output="extra"):
        return f"function {A}percent {{pct:{n},output:\"{output}\"}}"

    f("priestess/hit",
      "execute if score @s ft.flag matches 1 run return 0","scoreboard players set @s ft.flag 1",
      f"effect give {PICK} minecraft:glowing 5 0 false")
    f("priestess/receive",
      f"execute if score @s ft.flag matches 0 run return run function {A}priestess/shade",
      "execute unless score @s ft.flag matches 1 run return 0","scoreboard players set @s ft.flag 2",pct(65,"restore"))
    f("priestess/shade","scoreboard players set @s ft.flag 1",
      f"function {A}field/shadow {{age:45,target:0}}")
    f("emperor/receive",f"execute if score @s ft.zone matches 1 run {pct(35,'restore')}")
    f("emperor/hit",f"execute if score @s ft.zone matches 1 run {pct(50)}")
    f("emperor/attack",f"function {A}emperor/hit",
      f"execute if score {PICK} ft.zone matches 1 at {PICK} facing entity @s feet as {PICK} run function {A}chariot/push")
    f("strength/hit",
      f"execute if score #reverse {M} matches 1 run return run function {A}strength/pause",
      f"execute unless score @s ft.focus = {PICK} ft.id run scoreboard players set @s ft.streak 0",
      f"scoreboard players operation @s ft.focus = {PICK} ft.id",
      *(f"execute if score @s ft.streak matches {i} run {pct(i*20)}" for i in range(1,4)),
      "execute unless score @s ft.streak matches 3.. run scoreboard players add @s ft.streak 1")
    f("strength/pause",f"scoreboard players operation #pause {M} = #age {M}",
      f"scoreboard players operation #pause {M} -= @s ft.last",f"execute if score #pause {M} matches 50.. run {pct(60)}")
    f("justice/receive", f"execute if score #reverse {M} matches 1 if score #loss {M} matches 5000.. run scoreboard players set @s ft.token 1",
      f"execute if score #reverse {M} matches 0 if score @s ft.token matches 1 run function {A}justice/penalty")
    f("justice/penalty","scoreboard players set @s ft.token 0",pct(45))
    f("justice/hit",f"execute if score #reverse {M} matches 1 if score @s ft.token matches 1 run function {A}justice/penalty",
      f"execute if score #reverse {M} matches 0 if score #loss {M} matches 5000.. run scoreboard players set @s ft.token 1")
    f("wheel/hit",
      f"execute if score #wheel {M} matches 0 if entity {PICK.replace('distance=0..','distance=..4')} run {pct(50)}",
      f"execute if score #wheel {M} matches 1 if entity {PICK.replace('distance=0..','distance=4.01..')} run {pct(50)}")
    f("wheel/receive",f"execute if score #wheel {M} matches 2 run {pct(35,'restore')}")
    f("moon/receive","execute unless score @s ft.token matches 1 run return 0","scoreboard players set @s ft.token 0",pct(60,"restore"))
    f("judgement/hit","execute unless score @s ft.token matches 1 run return 0","scoreboard players set @s ft.token 0",pct(75))
    f("judgement/receive","execute unless score @s ft.token matches 1 run return 0","scoreboard players set @s ft.token 0",pct(55))
    f("sun/receive",f"execute if score @s ft.heat matches 60.. run {pct(50)}")
    f("sun/hit",f"execute if score @s ft.zone matches 1 run scoreboard players set {PICK} ft.ember 40")
    f("death/hit",
      "execute unless score @s ft.token matches 1 run return 0","scoreboard players set @s ft.token 0",
      f"execute at {PICK} run function {A}field/hostile_burst {{radius:2.4,hp:7}}")
    f("star/hit",
      "execute unless score @s ft.token matches 1 run return 0","scoreboard players set @s ft.token 0",
      f"execute at {PICK} run function {A}field/hostile_burst {{radius:2.4,hp:6}}")
    f("temperance/receive",
      f"execute if score #reverse {M} matches 0 if score #loss {M} matches 5000.. run function {A}temperance/defer {{pct:50,time:45}}",
      f"execute if score #reverse {M} matches 1 if score #loss {M} matches 2000..4500 run function {A}temperance/defer {{pct:75,time:35}}")
    f("temperance/defer",
      f"execute if entity @s[tag=zx.nr_active] run return 0",
      f"$function {A}percent {{pct:$(pct),output:\"restore\"}}",
      f"execute if entity @s[type=minecraft:player] run function {A}temperance/player",
      f"execute unless score #restore {M} matches 1.. run return 0",
      f"scoreboard players operation @s ft.debt += #restore {M}",
      "$execute unless score @s ft.due matches 1.. run scoreboard players set @s ft.due $(time)")
    f("temperance/player",
      f"scoreboard players set #thousand {M} 1000",
      f"scoreboard players operation #limit {M} = #loss {M}",
      f"scoreboard players remove #limit {M} 1000",
      f"scoreboard players operation #restore {M} < #limit {M}",
      f"scoreboard players operation #restore {M} /= #thousand {M}",
      f"scoreboard players operation #restore {M} *= #thousand {M}")
    magician(p)


def magician(p):
    p.ft("arc/magician/hit",
        "execute unless score @s ft.side matches 2 run return 0",
        f"execute if score #reverse {M} matches 1 if score @s ft.flag matches 1 run return run function {A}magician/next",
        "execute unless score @s ft.flag matches 0 run return 0","scoreboard players set @s ft.flag 1",
        f"execute if score #reverse {M} matches 0 run function {A}magician/echo",
        f"execute if score #reverse {M} matches 1 run attribute @s minecraft:movement_speed modifier add fallentarot:field .35 add_multiplied_total")
    p.ft("arc/magician/next","scoreboard players set @s ft.flag 2",
         f'function {A}percent {{pct:50,output:"extra"}}')
    p.ft("arc/magician/echo",f"function {A}percent {{pct:50,output:\"extra\"}}",
        f"scoreboard players operation {PICK} ft.debt += #extra {M}",
        f"execute unless score {PICK} ft.due matches 1.. run scoreboard players set {PICK} ft.due 10",
        f"scoreboard players set #extra {M} 0")
    p.ft("arc/magician/cost",
        "scoreboard players set #ft_pct manacore.math 60",
        "scoreboard players operation #need manacore.math *= #ft_pct manacore.math",
        f"scoreboard players operation #need manacore.math /= #100 {M}")
    depends=f"{scoped()} if score #card {M} matches 4 if score #reverse {M} matches 0 if score @s ft.flag matches 0 if score @s ft.side matches 1"
    cost=f"execute {depends} unless data storage zx:work mp_p{{passive:1b}} if score #need manacore.math matches 1.. run function {A}magician/cost"
    # 2026-11-30：改成从源包读（而不是读构建目录里上一轮写出的副本），
    # 原写法在全新空目录里必然 FileNotFoundError。源里可能已有同样的钩子
    # （高层覆盖包会按 fm1..fm4 复制多份），所以只在缺失时才插，避免叠行。
    rows=p.read("manacore:internal/mana/consume")
    cut=next(i for i,row in enumerate(rows) if row.startswith("scoreboard players set #ok"))
    if cost not in rows:
        rows.insert(cut,cost)
    tail=(f"execute {depends} unless data storage zx:work mp_p{{passive:1b}} if score #need manacore.math matches 1.. "
          f"if data storage manacore:out r{{success:1b}} run scoreboard players set @s ft.flag 1")
    if tail not in rows:
        rows.append(tail)
    p.mc("manacore:internal/mana/consume",*rows)
    rows=p.read("manacore:internal/skill/check_mana")
    if cost not in rows:
        rows.insert(len(rows)-1,cost)
    p.mc("manacore:internal/skill/check_mana",*rows)
    p.around("manacore:internal/cooldown/start_go","#dur manacore.math matches ..0",
        f"execute {scoped()} if score #card {M} matches 4 if score #reverse {M} matches 1 if score @s ft.flag matches 0 if score @s ft.side matches 1 if score #dur manacore.math matches 1.. run function {A}magician/cooldown")
    p.ft("arc/magician/cooldown",
        "scoreboard players set #ft_factor manacore.math 60",
        "scoreboard players operation #dur manacore.math *= #ft_factor manacore.math",
        f"scoreboard players operation #dur manacore.math /= #100 {M}",
        "scoreboard players set @s ft.flag 1")
