"""Generate the extra head status glyphs and their display-only scoreboard readers."""
from pathlib import Path
import json

from PIL import Image, ImageDraw

from draw_weapon_status_icons import dim as dim_legacy_glyph, roman_badge


ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'fallendream_rp_完整版/assets/fallendream'
FUNCTION=ROOT/'fallendream/data/fallendream/function/tag'

# name, time on the target, timer units, maximum displayed layers
STATES=(
    ('star', 'zx.icon_star', 'end', 1),
    ('fold', 'zx.br_gl', 'end', 3),
    ('gu', 'zx.gp_t', 'seconds', 1),
    ('lucid', 'zx.ld_end', 'end', 1),
    ('red', 'zx.icon_red', 'end', 1),
    ('white', 'zx.icon_white', 'end', 1),
    ('oath', 'zx.icon_oath', 'packed', 8),
    ('host', 'zx.icon_host', 'ticks', 1),
    ('echo', None, 'cast', 1),
)
NUMBERS={
    1:('010','110','010','010','111'), 2:('110','001','010','100','111'),
    3:('110','001','010','001','110'), 4:('101','101','111','001','001'),
    5:('111','100','110','001','110'), 6:('011','100','111','101','111'),
    7:('111','001','010','010','010'), 8:('111','101','111','101','111'),
}


def draw(key, level, dim):
    im=Image.new('RGBA',(16,16))
    d=ImageDraw.Draw(im)
    if key=='star':
        d.polygon([(7,1),(9,5),(14,7),(9,9),(7,14),(5,9),(1,7),(5,5)],fill='#467384',outline='#222d40')
        d.polygon([(7,2),(8,6),(12,7),(8,8),(7,12),(6,8),(3,7),(6,6)],fill='#8bced0')
        d.rectangle((6,6,8,8),fill='#f7eabd')
        d.point((12,3),fill='#ccebdc')
    elif key=='fold':
        d.polygon([(6,1),(12,10),(2,10)],fill='#4a87a3',outline='#23324b')
        d.polygon([(6,2),(10,8),(4,8)],fill='#83d2cc')
        d.line([(1,7),(5,7),(7,5)],fill='#e8f0bb',width=1)
        d.line([(8,6),(12,5),(14,4)],fill='#de9d83')
        d.line([(8,7),(13,7),(14,6)],fill='#c6c08f')
        d.line([(8,8),(13,9)],fill='#a5b4e7')
    elif key=='gu':
        d.polygon([(2,4),(5,1),(11,1),(14,4),(13,10),(10,14),(8,11),(6,14),(3,10)],fill='#4a7345',outline='#213228')
        d.line([(4,4),(6,3),(10,3),(12,4)],fill='#96bd6a',width=2)
        d.line([(5,7),(5,10),(6,12)],fill='#e5e6a7',width=2)
        d.line([(11,7),(11,10),(10,12)],fill='#b2d386',width=2)
        d.rectangle((7,6,9,8),fill='#714060')
        d.point((8,6),fill='#e29abb')
    elif key=='lucid':
        d.polygon([(10,1),(6,1),(3,4),(2,7),(3,11),(6,14),(10,14),(13,11),(14,8),(11,9),(8,8),(7,6),(7,4)],fill='#bd8b50',outline='#443137')
        d.line([(9,2),(6,2),(4,5),(4,8),(5,10)],fill='#ffe4ac',width=2)
        d.line([(12,1),(12,5)],fill='#c2e7dc')
        d.line([(10,3),(14,3)],fill='#c2e7dc')
    elif key in ('red','white'):
        red=key=='red'
        shape=[(3,3),(7,1),(12,2),(13,6),(12,11),(8,14),(3,12),(2,8)]
        d.polygon(shape,fill='#a85251' if red else '#677991',outline='#402934' if red else '#303947')
        path=[(4,5),(11,5),(5,10),(10,10)] if red else [(5,4),(8,7),(5,10),(11,10),(11,4)]
        d.line(path,fill='#f8c6a4' if red else '#e9eddb',width=2)
        d.point((13,1),fill='#f7d9aa' if red else '#f5f0d4')
    elif key=='oath':
        d.polygon([(2,5),(5,2),(7,2),(10,5),(10,8),(7,11),(4,11),(1,8)],fill='#684651',outline='#312937')
        d.line([(2,6),(5,3),(7,3),(9,5),(9,7),(6,10),(4,10),(2,8),(2,6)],fill='#dba56e',width=2)
        d.line([(6,8),(8,6),(11,6),(13,8),(13,11),(10,13),(7,13),(5,11)],fill='#7e5264',width=2)
        d.point((6,8),fill='#fde3aa')
    elif key=='host':
        d.polygon([(7,1),(13,4),(14,9),(11,13),(7,14),(3,12),(1,8),(3,4)],fill='#513e6f',outline='#28283e')
        d.line([(7,2),(11,4),(13,7),(11,11),(8,13)],fill='#a187c7',width=2)
        d.rectangle((6,5,8,7),fill='#e9cde4')
        d.polygon([(7,8),(10,10),(9,12),(5,12),(4,10)],fill='#c3acd7')
        d.point((4,6),fill='#e7c9c7')
    else:
        d.polygon([(2,8),(4,4),(8,2),(12,3),(14,6),(13,10),(10,13),(6,14),(3,12)],fill='#366b8e',outline='#1e3148')
        d.line([(3,8),(5,5),(9,4),(12,6),(11,9),(8,11),(5,10)],fill='#80c3ca',width=2)
        d.line([(7,8),(8,6),(10,7)],fill='#e5ecd4',width=2)
        d.point((13,2),fill='#bae5db')
    if key in ('fold','oath'):
        for y,row in enumerate(NUMBERS[level],9):
            for x,pixel in enumerate(row,11):
                if pixel=='1':
                    d.rectangle((x-1,y-1,x+1,y+1),fill='#272436')
        for y,row in enumerate(NUMBERS[level],9):
            for x,pixel in enumerate(row,11):
                if pixel=='1': d.point((x,y),fill='#fff0b2')
    if dim:
        palette=[]
        pixels=im.load()
        for r,g,b,a in (pixels[x,y] for y in range(16) for x in range(16)):
            gray=(r+g+b)//3
            palette.append(((gray+r)//2,(gray+g)//2,(gray+b)//2,a*3//5))
        im.putdata(palette)
    return im.resize((32,32),Image.Resampling.NEAREST)


def compact(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':'))


def write(path,data):
    encoded=data.encode('utf8')
    if not path.exists() or path.read_bytes()!=encoded:
        scratch=path.with_suffix(path.suffix+'.weapon_icons')
        scratch.write_bytes(encoded)
        scratch.replace(path)


def generate():
    mask=['# Display-only scores. A finite status dims during its last three seconds.',
          'scoreboard players set #tag_weapon zx.meta 0']
    render=['# Appended to the existing status row.']
    icons={}
    weight=1
    glyphs=[]
    for key,timer,units,levels in STATES:
        level=f'#vw_{key}'
        remaining=level+'_t'
        mask.append(f'scoreboard players set {remaining} zx.meta 0')
        if units=='packed':
            mask.extend((f'execute if score @s {timer} matches 1.. run scoreboard players operation {remaining} zx.meta = @s {timer}',
                         f'scoreboard players operation {remaining} zx.meta %= #vis_oath_unit zx.meta',
                         f'scoreboard players set {level} zx.meta 0',
                         f'execute if score @s {timer} matches 1.. run scoreboard players operation {level} zx.meta = @s {timer}',
                         f'scoreboard players operation {level} zx.meta /= #vis_oath_unit zx.meta'))
        elif units=='cast':
            mask.append(f'execute if entity @s[tag=zx.icon_echo] run scoreboard players set {remaining} zx.meta 1')
        else:
            mask.append(f'execute if score @s {timer} matches 1.. run scoreboard players operation {remaining} zx.meta = @s {timer}')
            if units=='end':
                mask.append(f'scoreboard players operation {remaining} zx.meta -= #now manacore.meta')
            if key=='fold':
                mask.extend((f'scoreboard players set {level} zx.meta 0',
                             f'execute if score @s zx.br_gn matches 1.. run scoreboard players operation {level} zx.meta = @s zx.br_gn',
                             f'execute unless entity @s[tag=zx.br_g] run scoreboard players set {remaining} zx.meta 0'))
            if key in ('gu','lucid'):
                tag='gp_tgt' if key=='gu' else 'ld_mark'
                mask.append(f'execute unless entity @s[tag=zx.{tag}] run scoreboard players set {remaining} zx.meta 0')
        if levels>1:
            mask.append(f'execute unless score {level} zx.meta matches 1..{levels} run scoreboard players set {remaining} zx.meta 0')
        visible=f'execute if score {remaining} zx.meta matches 1..'
        fade=3 if units=='seconds' else 60
        for i in range(1,levels+1):
            condition=visible if levels==1 else visible+f' if score {level} zx.meta matches {i}'
            mask.append(f'{condition} run scoreboard players add #tag_weapon zx.meta {weight*i}')
            for dim in ((False,) if units=='cast' else (False,True)):
                glyph=chr(0xE01F+len(glyphs))
                suffix=('_'+str(i) if levels>1 else '')+('_dim' if dim else '')
                translation='fallendream.icon.weapon.'+key+suffix
                icons[translation]=glyph
                glyphs.append(draw(key,i,dim))
                test=condition if units=='cast' else condition+f' if score {remaining} zx.meta matches {f"1..{fade}" if dim else f"{fade+1}.."}'
                render.append(f'{test} run data modify storage zx:tag row.extra append value '+compact({'translate':translation,'fallback':glyph}))
        weight <<= levels.bit_length()
        if units!='cast':
            mask.append(f'execute if score {remaining} zx.meta matches 1..{fade} run scoreboard players add #tag_weapon zx.meta {weight}')
            weight <<= 1
    font=ASSETS/'font/icons.json'
    config=json.loads(font.read_bytes())
    legacy=next(row for row in config['providers'] if row.get('file')=='fallendream:font/icons.png')
    translations=json.loads((ASSETS/'lang/zh_cn.json').read_bytes())
    holy_index=legacy['chars'][0].index(translations['fallendream.icon.custom.shenghen'])
    with Image.open(ASSETS/'textures/font/icons.png') as source:
        holy=source.convert('RGBA').crop((holy_index*32,0,(holy_index+1)*32,32))
    holy_two=roman_badge(holy,2)
    for suffix,bitmap in (('shenghen_2',holy_two),('shenghen_2_dim',dim_legacy_glyph(holy_two))):
        icons['fallendream.icon.weapon.'+suffix]=chr(0xE01F+len(glyphs))
        glyphs.append(bitmap)

    assert weight < 2**30 and len(glyphs)*32 <= 2048
    atlas=Image.new('RGBA',(len(glyphs)*32,32))
    for index,image in enumerate(glyphs): atlas.paste(image,(index*32,0))
    atlas.save(ASSETS/'textures/font/weapon_icons.png')
    path='fallendream:font/weapon_icons.png'
    providers=[row for row in config['providers'] if row.get('file')!=path]
    assert not any(glyph in ''.join(row.get('chars',[])) for row in providers for glyph in icons.values())
    providers.append({'type':'bitmap','file':path,'height':16,'ascent':14,'chars':[''.join(icons.values())]})
    config['providers']=providers
    write(font,json.dumps(config,ensure_ascii=False,indent=2)+'\n')
    for locale in ('zh_cn','en_us'):
        dest=ASSETS/f'lang/{locale}.json'
        strings=json.loads(dest.read_bytes())
        strings={key:value for key,value in strings.items() if not key.startswith('fallendream.icon.weapon.')}
        strings.update(icons)
        write(dest,json.dumps(strings,ensure_ascii=False,indent=2)+'\n')
    write(FUNCTION/'weapon_mask.mcfunction','\n'.join(mask)+'\n')
    write(FUNCTION/'weapon_render.mcfunction','\n'.join(render)+'\n')


if __name__=='__main__':
    generate()
