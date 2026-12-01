$execute store success score #pguard_hit zx.meta run damage $(target) $(amount) $(type)$(tail)
execute if score #pguard_hit zx.meta matches 1 run return 10
return fail
