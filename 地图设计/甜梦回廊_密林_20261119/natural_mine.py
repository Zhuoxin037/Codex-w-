"""Shape mine chambers in solid rock, with continuous portal approaches."""
from collections import defaultdict
from math import cos, sin, sqrt

from architecture import Build


# x, z, horizontal radii, floor-to-apex height. Several lobes make each
# chamber irregular even before the local folds and cave-in pockets.
CHAMBERS={
    "entry": ((-3,3,10,10,10),(4,-4,9,9,10),(-9,-7,4,4,7)),
    "combat_0": ((1,1,11,10,10),(-6,-5,7,7,10),(7,5,6,7,8)),
    "combat_1": ((-4,2,10,11,11),(5,-6,9,8,13),(7,4,6,6,9)),
    "combat_2": ((3,-2,11,9,11),(-7,1,7,11,9),(4,9,6,5,8)),
    "elite": ((-4,0,12,11,13),(6,-6,10,12,15),(6,7,9,7,11)),
    "boss": ((-1,0,16,16,17),(-11,-7,8,9,16),(9,-8,9,8,17),(8,8,8,9,15)),
    "mineyard": ((3,0,10,14,11),(-7,-6,6,6,8),(-4,6,7,6,9)),
    "default": ((4,1,9,10,10),(-6,-3,9,10,10),(-6,8,6,6,8)),
    "rockfall": ((-4,2,10,11,10),(-7,-8,7,7,9),(7,-7,7,7,11)),
    "forked_forge": ((2,1,11,11,10),(-7,-6,7,7,9),(8,5,5,6,7)),
    "gems": ((3,2,11,10,10),(-7,-7,7,8,13),(-9,5,6,7,9)),
    "demolition": ((3,0,10,10,9),(-7,-6,7,7,10),(-6,7,7,7,9)),
}

ORE={
    "entry":(-1,-5,"deepslate_iron_ore"),
    "combat_0":(-1,-6,"deepslate_iron_ore"),
    "combat_1":(1,-5,"deepslate_copper_ore"),
    "combat_2":(1,7,"deepslate_iron_ore"),
    "elite":(-1,-5,"deepslate_redstone_ore[lit=true]"),
    "boss":(1,-7,"deepslate_iron_ore"),
    "mineyard":(-1,-5,"deepslate_iron_ore"),
    "default":(1,-7,"deepslate_iron_ore"),
}

# Each deposit has a host rock and three neighboring strata. Dull backing
# materials carry the large surfaces, with brighter minerals confined to seams.
BEDROCK={
    "entry":("tuff","andesite","cobbled_deepslate","granite"),
    "combat_0":("cobbled_deepslate","mossy_cobblestone","tuff","andesite"),
    "combat_1":("dripstone_block","granite","tuff","brown_terracotta"),
    "combat_2":("tuff","basalt","cobbled_deepslate","andesite"),
    "elite":("blackstone","basalt","cobbled_deepslate","polished_basalt"),
    "boss":("deepslate","tuff","smooth_basalt","calcite"),
    "mineyard":("andesite","tuff","cobbled_deepslate","packed_mud"),
    "default":("tuff","andesite","cobbled_deepslate","smooth_basalt"),
    "rockfall":("tuff","cobbled_deepslate","dripstone_block","andesite"),
    "forked_forge":("cobbled_deepslate","tuff","granite","andesite"),
    "gems":("smooth_basalt","calcite","tuff","andesite"),
    "demolition":("andesite","tuff","dripstone_block","cobbled_deepslate"),
}

def rectangles(rows):
    """Coalesce horizontal spans on successive rows into disjoint fills."""
    by_z=defaultdict(list)
    for (x,z),material in rows.items():
        by_z[z].append((x,material))
    if not by_z:
        return
    pending={}
    for z in range(min(by_z),max(by_z)+2):
        runs=[]
        for x,material in sorted(by_z.get(z,())):
            if runs and x==runs[-1][1]+1 and material==runs[-1][2]:
                begin,_,_=runs[-1]
                runs[-1]=(begin,x,material)
            else:
                runs.append((x,x,material))
        span=set(runs)
        for key in sorted(pending.keys()-span):
            yield (*key,pending.pop(key),z-1)
        for key in runs:
            pending.setdefault(key,z)


def gallery_roof(x,z,r):
    if abs(z)>=abs(x):
        ahead=abs(z)
        sway=1.8*sin(3.14159*ahead/r) * (1 if z>0 else -1)
        return 3+int(ahead<r-4) if abs(x-sway)<2.2 else 0
    ahead=abs(x)
    sway=1.7*sin(3.14159*ahead/r) * (1 if x<0 else -1)
    return 3+int(ahead<r-4) if abs(z-sway)<2.2 else 0


def cavity(x,z,r,roof,key,seed):
    fx=x+1.1*sin(.43*z+seed)+.6*sin(.87*x-.72*z+seed)
    fz=z+1.35*cos(.29*x+seed)+.5*sin(.71*z+.37*x)
    height=gallery_roof(x,z,r)
    power=3 if key=="boss" else 2
    for cx,cz,rx,rz,high in CHAMBERS[key]:
        depth=1-(abs(fx-cx)/rx)**power-(abs(fz-cz)/rz)**power
        if depth>=0:
            folded=.75*sin(.49*x+.21*z+seed)+.6*cos(.45*z-.37*x+seed)
            height=max(height,3+int((high-3)*sqrt(depth)+folded))
    if max(abs(x),abs(z))<=5:
        height=max(height,4)
    if key=="boss" and max(abs(x),abs(z))<=12:
        height=max(height,9)
    return min(height,roof-1)


def stone(x,y,z,seed,palette):
    angle=.31*x+.23*z+.52*y+seed
    strata=sin(angle+1.2*cos(.18*x-.25*z))+.51*sin(.64*z+.28*x-.1*y)
    host,upper,lower,seam=palette
    if strata>1.13:
        return seam
    if strata>.47:
        return upper
    if strata<-.51:
        return lower
    return host


def carve(r,roof,key):
    seed=0.041*sum((i+1)*ord(char) for i,char in enumerate(key))
    levels={
        (x,z):cavity(x,z,r,roof,key,seed)
        for x in range(1-r,r) for z in range(1-r,r)
    }
    active={pos:high for pos,high in levels.items() if high}
    palette=BEDROCK[key]
    host=palette[0]
    b=Build(relative=True)
    b.box((-r,-1,-r),(r,roof,r),host)
    for x0,x1,high,z0,z1 in rectangles(active):
        b.box((x0,1,z0),(x1,high,z1),"air")
    # Only exposed faces receive stone bands. The surrounding solid mass
    # stays compact and supplies support to every shelf and hanging rock.
    details=defaultdict(dict)
    lode=ORE.get(key)
    for (x,z),high in active.items():
        details[0][x,z]=stone(x,0,z,seed,palette)
        details[high+1][x,z]=stone(x,high+1,z,seed,palette)
        for dx,dz in ((1,0),(-1,0),(0,1),(0,-1)):
            bx,bz=x+dx,z+dz
            for y in range(levels.get((bx,bz),0)+1,high+1):
                mat=stone(bx,y,bz,seed,palette)
                if lode:
                    side,along,ore=lode
                    if 2<=y<=7 and side*bx>6 and abs(bz-along+(y-4)*.82-.42*cos(bx))<1.9:
                        mat=ore
                if mat!=host:
                    details[y][bx,bz]=mat
    for y,row in sorted(details.items()):
        for x0,x1,mat,z0,z1 in rectangles(row):
            if mat!=host:
                b.box((x0,y,z0),(x1,y,z1),mat)

    for x,z in ((-8,-4),(5,-8),(8,4),(-4,8),(-9,1),(3,-9),(9,-3)):
        high=active.get((x,z),0)
        lower=max(9,high-1) if key=="boss" else max(4,high-1)
        if high>lower:
            b.set(x,high,z,"pointed_dripstone[vertical_direction=down,thickness=base]")
            b.set(x,lower,z,"pointed_dripstone[vertical_direction=down,thickness=tip]")
    if key=="boss":
        for x,z in ((10,-7),(11,5),(-6,9)):
            high=active[x,z]
            if high>9:
                b.box((x,10,z),(x,high,z),"chain[axis=y]")
            b.set(x,9,z,"lantern[hanging=true]")
    for x,z in ((-7,-6),(7,-6),(-6,7),(6,7),(0,0)):
        if active.get((x,z),0)>=4:
            b.set(x,3,z,"light[level=13]")
    return b
