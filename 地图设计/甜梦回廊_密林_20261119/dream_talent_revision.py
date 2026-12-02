"""Additional run talents and their eligibility in astrology and boss rewards."""
from forest_talents import TALENTS, IDS
from forest_economy import button, literal


F = "sweetdream_floor:"
N = "fallenrev:"
A = F + "astrology/"
R = F + "reward/"
RUN = F + "run"
STATE = N + "talent"
ACTIVE = "tag=sd.floor_run,tag=zx.rg_active,tag=!sd.rejoin_pending,scores={sd.floor_death=0}"
HP = "minecraft:max_health"


# Each catalog row is followed by the slot in which it may appear and an optional job.
ADDED = (
    (110,"spell_refund","回音","使用主动技能后，返还 8% 本次消耗的魔力值。",0,None),
    (111,"melee_mana","纳息","满蓄力近战命中生物后，恢复 1 魔力值。",0,None),
    (112,"first_market","歇脚","本局首次进入商店时，恢复 20% 生命值。",0,None),
    (113,"mana_flat","余裕","本局魔力值上限 +20。",0,None),
    (114,"armor_flat","护身","本局护甲值 +1。",0,None),
    (115,"pocket_shards","零钱","获得 2 梦屑。",0,None),
    (116,"clean_win","完胜","战斗房内基础攻击力 +1。未受伤赢下该房间时，永久保留这 1 点。",0,None),
    (117,"twin_guard","换身","切换形态时，当前形态获得 3 点临时生命值。",0,4),
    (118,"dash_guard","护步","使用位移技能时，获得 1 秒抗性提升Ⅲ。",0,None),
    (120,"card_recover","转运","获得新塔罗牌时，恢复 50% 魔力和生命，武器剩余冷却减半。",1,None),
    (121,"hp_percent","长生","本局生命上限 +15%。",1,None),
    (122,"mana_percent","扩海","本局魔力值上限 +15%。",1,None),
    (123,"mana_extra","泉眼","每次恢复魔力额外回复 1 点。",1,None),
    (124,"orb_cap","容星","法球上限 +1。",1,1),
    (125,"formation_mana","归阵","召唤术阵时，恢复 3% 魔力值。",1,None),
    (130,"hit_mana","索魔","满蓄力近战命中生物后，恢复 2% 魔力值。当前魔力低于一半时，额外恢复 1%。",2,None),
    (131,"wake","醒梦","觉醒当前职业。",2,None),
    (132,"combat_regen","自愈","战斗房内每秒额外恢复 1% 魔力和 2% 生命。",2,None),
    (133,"cooldown","瞬息","技能冷却时间缩短 30%。",2,None),
    (134,"large_belt","行囊","可额外携带 3 个道具。",2,None),
)


def eligible(key, job=None):
    condition = f"unless entity @s[tag=sd.astro.{key}]"
    if job is not None:
        condition += f" if score @s zx.job matches {job}" if isinstance(job, int) else f" {job}"
    return condition


def stage(p):
    starts = {
        "mana_flat": f"function {A}cap_sync",
        "mana_percent": f"function {A}cap_sync",
        "armor_flat": "attribute @s minecraft:armor modifier add fallenrev:talent_armor 1 add_value",
        "hp_percent": f"function {N}talent/hp_grant",
        "pocket_shards": "scoreboard players add #lumen sd.floor 2",
        "wake": "function fallendream:profession/awaken",
    }
    display = []
    pool = []
    personal = []
    gods = [(IDS[key],key,name,description,None) for key,name,description in TALENTS[2]]
    for id_,key,name,description,rank,job in ADDED:
        if key == "wake":
            job = "if score @s zx.job matches 1..4 unless score @s zx.j_aw matches 1"
        can = eligible(key, job)
        line = f'tellraw @s {{text:"{("人格","凡格","神格")[rank]} · {name}  {description}",color:"{("white","aqua","light_purple")[rank]}"}}'
        rows = [f"execute {can} run tag @s add sd.astro.{key}",
                f"execute unless entity @s[tag=sd.astro.{key}] run return 0", line]
        if key in starts:
            rows.append(starts[key])
        # Guard grants explicitly so repeated direct calls never pay a second time.
        p.mc(A+f"grant_{id_}", f"execute if entity @s[tag=sd.astro.{key}] run return 0", *rows)
        display.append(f"execute if entity @s[tag=sd.astro.{key}] run {line}")
        pool.append(f"execute {can} run data modify storage {RUN} astro_pool append value {{id:{id_},weight:{(280,125,25)[rank]}}}")
        if rank==0:
            personal.append((can,id_))
        if rank==2:
            gods.append((id_,key,name,description,job))

    p.mc(A+"list", *p.read(A+"list"), *display)
    p.around(A+"claim", f"unless data storage {RUN} astro_pool[0]", *pool)
    p.mc(A+"personal_count", *p.read(A+"personal_count"),
         *(f"execute {can} run scoreboard players add #personal_left sd.floor 1" for can,_ in personal))
    p.around(A+"personal_pick", f"unless data storage {RUN} astro_pool[0]",
             *(f"execute {can} run data modify storage {RUN} astro_pool append value {{id:{i},weight:1}}" for can,i in personal))
    status = F+"room/status"
    p.mc(status, *(row.replace("tag=!sd.astro.mana]", "tag=!sd.astro.mana,"+
                               ",".join(f"tag=!sd.astro.{key}" for _,key,*_ in ADDED)+"]") for row in p.read(status)))
    rewards(p, gods)
    effects(p)


def rewards(p,gods):
    p.mc(R+"god_offer", f"data modify storage {STATE} gods set value []",
         *(f"execute {eligible(key,job)} run data modify storage {STATE} gods append value {{id:{id_}}}"
           for id_,key,_,_,job in gods),
         *(f"function {N}talent/god_roll {{slot:{i}}}" for i in range(3)))
    p.mc(N+"talent/god_roll",
         "$scoreboard players set @s frv.god$(slot) 0",
         f"execute unless data storage {STATE} gods[0] run return 0",
         f"execute store result score #length frv.math run data get storage {STATE} gods",
         "scoreboard players remove #length frv.math 1",
         f"execute store result storage {STATE} roll.max int 1 run scoreboard players get #length frv.math",
         f"$data modify storage {STATE} roll.slot set value $(slot)",
         f"function {N}talent/god_index with storage {STATE} roll")
    p.mc(N+"talent/god_index",
         f"$execute store result storage {STATE} roll.index int 1 run random value 0..$(max) fallendream:rogue",
         f"function {N}talent/god_take with storage {STATE} roll")
    p.mc(N+"talent/god_take",
         f"$execute store result score @s frv.god$(slot) run data get storage {STATE} gods[$(index)].id",
         f"$data remove storage {STATE} gods[$(index)]")
    show = [row for row in p.read(R+"god_show") if "sd.astro." not in row]
    select = [row for row in p.read(R+"god") if "#input sd.floor matches " not in row]
    for slot in range(3):
        for id_,key,name,desc,job in gods:
            can = eligible(key,job)
            cmd = literal([button(name,40+slot,"light_purple"),{"text":"  "+desc,"color":"gray"}])
            show.append(f"execute if score @s frv.god{slot} matches {id_} {can} run tellraw @s {cmd}")
        select.insert(-1,f"execute if score #input sd.floor matches {40+slot} if score @s frv.god{slot} matches 1.. run return run function {N}talent/god_select_{slot}")
        p.mc(N+f"talent/god_select_{slot}",
             f"execute store result storage {STATE} roll.id int 1 run scoreboard players get @s frv.god{slot}",
             f"function {N}talent/god_finish with storage {STATE} roll")
    show.append(f"execute if score @s frv.god0 matches 0 run function {N}talent/god_done")
    p.mc(N+"talent/god_done",
         "scoreboard players operation @s sd.god_floor = #god_floor sd.floor",
         "playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 1 1.2",
         f"function {R}god_tick")
    p.mc(N+"talent/god_finish", f"$function {A}grant_$(id)", f"function {N}talent/god_done")
    p.mc(R+"god_show", *show)
    p.mc(R+"god", *select)
    p.mc(R+"god_check", *(row for row in p.read(R+"god_check") if "sd.astro." not in row))


def effects(p):
    p.asset("data/minecraft/tags/function/load.json", '{"values":["fallenrev:talent/load"]}')
    p.mc(N+"talent/load", *(f"scoreboard objectives add {o} dummy" for o in
         ("frv.math","frv.god0","frv.god1","frv.god2","frv.paid","frv.paid_at","frv.clean")),
         "scoreboard players set #100 frv.math 100")
    stats(p)
    hooks(p)


def stats(p):
    p.mc(N+"talent/hp_grant",
         "attribute @s minecraft:max_health modifier add fallenrev:talent_hp 0.15 add_multiplied_total",
         f"function {A}health_stat")
    reset = p.read(A+"reset")
    reset[0:0] = [
        "execute if entity @s[tag=sd.astro.armor_flat] run attribute @s minecraft:armor modifier remove fallenrev:talent_armor",
        "execute if entity @s[tag=sd.astro.hp_percent] run attribute @s minecraft:max_health modifier remove fallenrev:talent_hp",
        "execute if entity @s[tag=sd.astro.clean_win] run function fallenrev:talent/clean_reset",
        *(f"tag @s remove sd.astro.{key}" for _,key,*_ in ADDED),
        "tag @s remove frv.market_seen", "tag @s remove frv.clean_ready",
        "scoreboard players reset @s frv.clean",
    ]
    p.mc(A+"reset",*reset)
    sync = p.read(A+"cap_sync")
    p.mc(A+"cap_sync",
         f"execute if entity @s[tag=sd.astro.mana_flat,tag=!sd.astro.mana] run function {A}mana_cap",
         f"execute if entity @s[tag=sd.astro.mana_percent,tag=!sd.astro.mana,tag=!sd.astro.mana_flat] run function {A}mana_cap",
         *sync,
         f"execute if entity @s[tag=sd.astro.hp_percent] run function {A}health_stat")
    p.around(A+"mana_cap", "run function sweetdream_floor:astrology/cap_percent",
             "execute if entity @s[tag=sd.astro.mana_flat] run scoreboard players add #talent_cap sd.floor 2000",
             "execute if entity @s[tag=sd.astro.mana_flat] run scoreboard players add #talent_base sd.floor 2000",
             "execute if entity @s[tag=sd.astro.mana_percent] run function fallenrev:talent/cap15")
    health = p.read(A+"health_stat")
    index = next(i for i,row in enumerate(health) if "run function sweetdream_floor:astrology/cap_percent" in row)
    health[index:index+1] = ["scoreboard players operation #health_base frv.math = #talent_base sd.floor", health[index],
                             "execute if entity @s[tag=sd.astro.hp_percent] run function fallenrev:talent/health15"]
    p.mc(A+"health_stat",*health)
    p.mc(N+"talent/health15",
         "execute if entity @s[tag=sd.astro.heart] run scoreboard players operation #health_base frv.math += #talent_base sd.floor",
         "scoreboard players operation #talent_base sd.floor = #health_base frv.math",
         f"function {N}talent/cap15")
    p.mc(N+"talent/cap15", "scoreboard players operation #change frv.math = #talent_base sd.floor",
         "scoreboard players set #15 frv.math 15",
         "scoreboard players operation #change frv.math *= #15 frv.math",
         "scoreboard players operation #change frv.math /= #100 frv.math",
         "scoreboard players operation #talent_cap sd.floor += #change frv.math")
    name="fallendream:profession/mage/tally"
    p.mc(name,*p.read(name),"execute if entity @s[tag=sd.astro.orb_cap] run scoreboard players add #jcap zx.meta 1")


def hooks(p):
    for event, handler in (("cooldown_start", "cast"), ("formation_create", "formation"), ("mana_regen", "regen")):
        p.asset(f"data/manacore/tags/function/event/{event}.json", f'{{"values":["{N}talent/{handler}"]}}')
    p.around("fallendream:lib/mana/pay", "unless data storage manacore:out r{success:1b} run return 0",
             "execute if entity @s[tag=sd.astro.spell_refund] if data storage manacore:out r{success:1b} run function fallenrev:talent/paid")
    p.mc(N+"talent/paid", "scoreboard players set @s frv.paid 0",
         "execute store result score @s frv.paid run data get storage manacore:in arg.value 1000",
         "scoreboard players operation @s frv.paid_at = #now manacore.meta")
    p.mc(N+"talent/cast",
         f"execute if entity @s[{ACTIVE},tag=sd.astro.dash_guard] if data storage manacore:ctx skill run function {N}talent/dash_guard with storage manacore:ctx",
         f"execute unless entity @s[{ACTIVE},tag=sd.astro.spell_refund] run return 0",
         "execute unless score @s frv.paid_at = #now manacore.meta run return 0",
         "execute unless score @s frv.paid matches 1.. run return 0",
         f"execute if data storage manacore:ctx skill run function {N}talent/refund_skill with storage manacore:ctx")
    p.mc(N+"talent/dash_guard",
         '$execute if items entity @s weapon.mainhand *[minecraft:custom_data~{skill:"$(skill)",tags:["dash"]}] run effect give @s minecraft:resistance 1 2 true',
         '$execute if items entity @s weapon.offhand *[minecraft:custom_data~{skill:"$(skill)",tags:["dash"]}] run effect give @s minecraft:resistance 1 2 true')
    p.mc(N+"talent/refund_skill",
         '$execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{skill:"$(skill)"}] unless items entity @s weapon.offhand *[minecraft:custom_data~{skill:"$(skill)"}] run return 0',
         f"execute store result storage {STATE} refill.value double 0.00008 run scoreboard players get @s frv.paid",
         "scoreboard players set @s frv.paid 0",
         f"function {N}talent/save_mana",
         f"function {F}run/mana with storage {STATE} refill",
         f"function {N}talent/restore_mana")
    cache = (("in","arg"), ("work","a"), ("out","r"), ("ctx","uuid"), ("ctx","skill"), ("ctx","reason"))
    p.mc(N+"talent/save_mana", f"data modify storage {STATE} hold set value {{}}",
         *(f"data modify storage {STATE} hold.{key} set from storage manacore:{ns} {key}" for ns,key in cache))
    p.mc(N+"talent/restore_mana",
         *(row for ns,key in cache for row in (f"data remove storage manacore:{ns} {key}",
             f"execute if data storage {STATE} hold.{key} run data modify storage manacore:{ns} {key} set from storage {STATE} hold.{key}")))
    p.mc(N+"talent/formation",
         f"execute unless entity @s[{ACTIVE},tag=sd.astro.formation_mana] run return 0",
         f"function {N}talent/save_mana", f"function {N}talent/mana_pct {{pct:3}}", f"function {N}talent/restore_mana")
    p.mc(N+"talent/regen",
         f"execute if entity @s[{ACTIVE},tag=sd.astro.mana_extra] if score #regen manacore.math matches 1.. if score #phase sd.floor matches 2 run scoreboard players add #regen manacore.math 1000")
    p.around("manacore:internal/mana/add_body", "operation #cur manacore.math += #m",
             f"execute if entity @s[{ACTIVE},tag=sd.astro.mana_extra] if score #m manacore.math matches 1.. run scoreboard players add #m manacore.math 1000")
    p.around("manacore:internal/cooldown/start_go", "execute if score #dur manacore.math matches",
             "execute if entity @s[tag=sd.astro.cooldown] run function fallenrev:talent/shorten")
    p.mc(N+"talent/shorten", "scoreboard players set #70 frv.math 70",
         "scoreboard players operation #dur manacore.math *= #70 frv.math",
         "scoreboard players operation #dur manacore.math /= #100 frv.math")
    p.mc(N+"talent/mana_pct",
         "function fallendream:lib/uuid",
         f'$execute if data storage zx:data self{{ok:1b}} run function {N}talent/mana_calc {{pct:$(pct)}}')
    # Carry the validated UUID and caller's requested percentage through one macro scope.
    p.mc(N+"talent/mana_calc",
         f"$data modify storage {STATE} percent.pct set value $(pct)",
         f"data modify storage {STATE} percent.uuid set from storage zx:data self.uuid",
         f"function {N}talent/mana_apply with storage {STATE} percent")
    p.mc(N+"talent/mana_apply",
         '$execute store result score #max frv.math run data get storage manacore:players "$(uuid)".stats.max_mana 1000',
         '$scoreboard players set #pct frv.math $(pct)',
         'scoreboard players operation #max frv.math *= #pct frv.math',
         f"execute store result storage {STATE} refill.value double 0.00001 run scoreboard players get #max frv.math",
         f"function {F}run/mana with storage {STATE} refill")
    p.mc(N+"talent/hp_pct", "$scoreboard players set #frv_pct sd.floor $(pct)",
         f"function {N}talent/hp_apply")
    hp = p.read(A+"heal_one")
    before = hp.index("scoreboard players add #talent_hp sd.floor 1000")
    hp[before:before+1]=["scoreboard players operation #change frv.math = #talent_max sd.floor",
                          "scoreboard players operation #change frv.math *= #frv_pct sd.floor",
                          "scoreboard players operation #change frv.math /= #100 frv.math",
                          "scoreboard players operation #talent_hp sd.floor += #change frv.math"]
    p.mc(N+"talent/hp_apply", "execute if entity @s[tag=zx.nr_active] run return 0", *hp)
    p.mc(F+"room/announce",
         f'execute if entity @s[tag=sd.astro.first_market,tag=!frv.market_seen] if data storage {RUN} inspected{{kind:"merchant"}} run function {N}talent/first_market',
         *p.read(F+"room/announce"))
    p.mc(N+"talent/first_market", "tag @s add frv.market_seen", f"function {N}talent/hp_pct {{pct:20}}")
    p.mc(F+"room/event/second", *p.read(F+"room/event/second"),
         f"execute if score #phase sd.floor matches 2 if entity @s[tag=sd.astro.combat_regen] run function {N}talent/combat_regen")
    p.mc(N+"talent/combat_regen", f"function {N}talent/mana_pct {{pct:1}}", f"function {N}talent/hp_pct {{pct:2}}")
    combat(p)


def charged_mana(p):
    ability = N+"talent/"
    p.mc(ability+"hit",
         'execute unless data storage zx:combat events[-1].event{kind:"melee"} run return 0',
         'execute unless score @s zx.atk_ok matches 1 run return 0',
         '$execute unless entity $(vx_uuid) run return 0',
         '$execute as $(vx_uuid) unless entity @s[type=#fallendream:living,type=!minecraft:player] run return 0',
         f"execute if entity @s[tag=sd.astro.melee_mana] run function {F}run/mana {{value:1.0}}",
         f"execute if entity @s[tag=sd.astro.hit_mana] run function {ability}hit_mana")


def combat(p):
    ability = N+"talent/"
    call = "fallendream:internal/attack/dispatch"
    p.mc(call,*p.read(call),
         f"execute if entity @s[{ACTIVE}] if data storage zx:combat events[-1].event.vx_uuid run function {ability}hit with storage zx:combat events[-1].event")
    charged_mana(p)
    p.mc(ability+"hit_mana", "function fallendream:lib/uuid",
         f"execute if data storage zx:data self{{ok:1b}} run function {ability}hit_values with storage zx:data self")
    p.mc(ability+"hit_values", '$execute store result score #current frv.math run data get storage manacore:players "$(uuid)".stats.current_mana 200',
         '$execute store result score #half_compare frv.math run data get storage manacore:players "$(uuid)".stats.max_mana 100',
         f"execute if score #current frv.math < #half_compare frv.math run return run function {ability}mana_pct {{pct:3}}",
         f"function {ability}mana_pct {{pct:2}}")
    p.mc("fallentarot:set_card", *p.read("fallentarot:set_card"),
         f"execute as @a[{ACTIVE},tag=sd.astro.card_recover,distance=0..] at @s run function {ability}card_recover")
    p.mc(ability+"card_recover", f"function {ability}mana_pct {{pct:50}}",
         f"function {ability}hp_pct {{pct:50}}", "function fallendream:lib/uuid",
         f"execute if data storage zx:data self{{ok:1b}} run function {ability}half_all with storage zx:data self")
    old = p.read(A+"rewind_owned")
    p.mc(ability+"half_all", *(row.replace(A+"reduce_one",ability+"half_one").replace(",ticks:600", "") for row in old))
    p.mc(ability+"half_one",
         '$execute store result score #end frv.math run data get storage manacore:players "$(uuid)".cooldowns."$(skill)".end',
         "scoreboard players operation #end frv.math -= #now manacore.meta",
         "execute unless score #end frv.math matches 1.. run return 0",
         "scoreboard players set #two frv.math 2",
         "scoreboard players operation #end frv.math /= #two frv.math",
         '$data modify storage manacore:in arg set value {uuid:"$(uuid)",skill:"$(skill)",ticks:0}',
         "execute store result storage manacore:in arg.ticks int 1 run scoreboard players get #end frv.math",
         "function manacore:api/cooldown/reduce")
    for form in ("enter", "return"):
        name="fallendream:profession/twin/"+form
        p.around(name, f"scoreboard players set @s zx.j_form {int(form=='enter')}",
                 f"execute if entity @s[{ACTIVE},tag=sd.astro.twin_guard] run function {ability}twin_guard",after=True)
    p.mc(ability+"twin_guard", "execute store result score #thp_v zx.meta run data get entity @s AbsorptionAmount",
         "scoreboard players add #thp_v zx.meta 3", "function fallendream:lib/thp/set")
    # A temporary attack point is applied only while the player is fighting.
    p.mc(F+"room/event/tick", *p.read(F+"room/event/tick"),
         f"execute if entity @s[tag=sd.astro.clean_win,tag=!frv.clean_ready] if score #phase sd.floor matches 2 run function {ability}clean_begin",
         f"execute if entity @s[tag=frv.clean_ready] unless score #phase sd.floor matches 2 run function {ability}clean_revoke")
    p.mc(ability+"clean_begin", "tag @s add frv.clean_ready", "tag @s remove frv.clean_hurt",
         "attribute @s minecraft:attack_damage modifier add fallenrev:clean_active 1 add_value", f"function {A}attack_stat {{value:1}}")
    p.mc(ability+"clean_revoke", "tag @s remove frv.clean_ready",
         "attribute @s minecraft:attack_damage modifier remove fallenrev:clean_active", f"function {A}attack_stat {{value:-1}}")
    p.mc(A+"on_hurt", "execute if entity @s[tag=frv.clean_ready] run tag @s add frv.clean_hurt", *p.read(A+"on_hurt"))
    p.mc(A+"battle_end", f"execute if entity @s[tag=frv.clean_ready,tag=!frv.clean_hurt] run function {ability}clean_keep", *p.read(A+"battle_end"))
    p.mc(ability+"clean_keep", "tag @s remove frv.clean_ready",
         "attribute @s minecraft:attack_damage modifier remove fallenrev:clean_active",
         "scoreboard players add @s frv.clean 1", f"function {ability}clean_refresh")
    p.mc(ability+"clean_refresh", "attribute @s minecraft:attack_damage modifier remove fallenrev:clean_permanent",
         f"execute store result storage {STATE} clean.value int 1 run scoreboard players get @s frv.clean",
         f"function {ability}clean_set with storage {STATE} clean")
    p.mc(ability+"clean_set", "$attribute @s minecraft:attack_damage modifier add fallenrev:clean_permanent $(value) add_value")
    p.mc(ability+"clean_reset", f"execute if entity @s[tag=frv.clean_ready] run function {ability}clean_revoke",
         "execute if score @s frv.clean matches 1.. run attribute @s minecraft:attack_damage modifier remove fallenrev:clean_permanent",
         "scoreboard players set #lost frv.math 0", "scoreboard players operation #lost frv.math -= @s frv.clean",
         f"execute store result storage {STATE} clean.value int 1 run scoreboard players get #lost frv.math",
         f"execute if score #lost frv.math matches ..-1 run function {A}attack_stat with storage {STATE} clean",
         "tag @s remove frv.clean_hurt")
