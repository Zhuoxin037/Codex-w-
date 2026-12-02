# seconds 是本次授予的时长。未增加临时生命时也要清掉参数。
$scoreboard players set #thp_request zx.meta $(seconds)
function fallendream:lib/thp/add
scoreboard players reset #thp_request zx.meta
