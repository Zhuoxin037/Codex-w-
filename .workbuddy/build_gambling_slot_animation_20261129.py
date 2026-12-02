"""Standalone gambling-room slot-machine study. No live gameplay changes."""
from pathlib import Path
import base64,copy,hashlib,io,json,math,sys,uuid,zipfile,importlib.util
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import build_forge_smith_animation_20261129 as helper

s,motion=helper.s,helper.motion
ROOT=helper.ROOT;D=ROOT/'模型设计/赌博房_老虎机动画_20261129';TITLE='老虎机_三滚轮与拉杆'
write,jsave,load,sha=helper.write,helper.jsave,helper.load,helper.sha
uid=lambda n:str(uuid.uuid5(uuid.UUID('719e039f-cbc3-4fd5-80cb-3e0916d03173'),n))
BUDGET={'cubes':72,'textures':1,'texture_size':[128,128],'geometric_reel_facets':8,'reels':3,'whole_scene_copies_per_frame':0}
STOPS=[2.25,2.85,3.45];LENGTH=4.8
SOURCE=ROOT/'fallendream_rp_完整版/assets/drawlab/textures/item/service/fittings.png'
if not SOURCE.exists():SOURCE=ROOT/'模型设计/坠梦_功能房装饰_审阅/资源包/assets/drawlab/textures/item/service/fittings.png'
MATERIALS=dict(zip(('oak','rim','panel','trim','stone','brick','carving','iron','brass','velvet','teal','copper','papers','worktop','dark','grille'),[(x,y) for y in (0,16,32,48) for x in (0,16,32,48)]))


def atlas():
    image=Image.new('RGBA',(128,128));image.paste(Image.open(SOURCE).convert('RGBA'),(0,0));draw=ImageDraw.Draw(image)
    for i,(name,col) in enumerate([('cream',(207,192,151)),('lamp',(252,208,98)),('black',(24,26,25)),('red',(140,58,45))]):
        x,y=64+i*16,0;MATERIALS[name]=(x,y);draw.rectangle((x,y,x+15,y+15),fill=col+(255,))
        draw.line((x,y,x+15,y),fill=tuple(min(255,c+13) for c in col)+(255,));draw.line((x,y+15,x+15,y+15),fill=tuple(max(0,c-15) for c in col)+(255,))
    icons=[]
    for i in range(4):
        tile=Image.new('RGBA',(16,16),(218,207,174,255));dr=ImageDraw.Draw(tile);dr.line((0,0,15,0),fill=(240,231,205,255));dr.line((0,15,15,15),fill=(167,151,118,255))
        if i==0:
            dr.polygon([(8,2),(13,7),(8,14),(3,7)],fill=(30,81,84,255));dr.polygon([(8,3),(12,7),(8,12),(4,7)],fill=(65,163,162,255));dr.polygon([(8,3),(8,11),(5,7)],fill=(150,224,211,255));dr.point((8,4),fill=(222,247,222,255))
        elif i==1:
            dr.ellipse((3,3,13,13),fill=(108,73,28,255));dr.ellipse((3,2,12,11),fill=(219,170,63,255));dr.ellipse((5,4,10,9),outline=(159,111,37,255));dr.line((5,3,9,3),fill=(255,225,125,255))
        elif i==2:
            dr.polygon([(3,9),(5,4),(13,2),(12,10),(8,13)],fill=(54,94,46,255));dr.polygon([(5,8),(7,5),(11,4),(10,8),(7,10)],fill=(117,158,64,255));dr.line((3,13,11,5),fill=(202,204,110,255),width=1)
        else:
            dr.polygon([(8,1),(10,6),(15,7),(11,10),(12,15),(8,12),(4,15),(5,10),(1,7),(6,6)],fill=(115,70,32,255));dr.polygon([(8,3),(9,7),(13,7),(10,9),(10,12),(8,10),(5,12),(6,9),(3,7),(7,7)],fill=(222,153,58,255))
        image.paste(tile,(i*16,64));icons.append([i*16,64,i*16+16,80])
    draw=ImageDraw.Draw(image);draw.rectangle((0,96,63,111),fill=(58,34,36,255));draw.rectangle((0,96,63,111),outline=(188,146,84,255));draw.line((2,98,61,98),fill=(110,69,47,255))
    mask=Image.new('1',(64,16));dr=ImageDraw.Draw(mask);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',12);box=dr.textbbox((0,0),'好运',font=font);dr.text(((64-(box[2]-box[0]))//2,2-box[1]),'好运',font=font,fill=1)
    image.paste((223,193,127,255),(0,96,64,112),mask)
    out=io.BytesIO();image.save(out,format='PNG');return out.getvalue(),icons


class Builder:
    def __init__(self,data):
        self.b={'meta':{'format_version':'5.0','model_format':'free','box_uv':False},'name':TITLE,'resolution':{'width':128,'height':128},
          'ambientocclusion':True,'visible_box':[4,3,0],'elements':[],'groups':[],'outliner':[],'animations':[],
          'textures':[{'uuid':uid('atlas'),'id':'0','name':'slot_machine_128.png','width':128,'height':128,'uv_width':128,'uv_height':128,
          'source':'data:image/png;base64,'+base64.b64encode(data).decode(),'path':str(D/'纹理/slot_machine_128.png'),'relative_path':'纹理/slot_machine_128.png'}]}
        self.gs={};self.nodes={}
    def group(self,name,origin,parent=None,rotation=(0,0,0)):
        g={'uuid':uid('group:'+name),'name':name,'origin':list(origin),'rotation':list(rotation),'export':True,'isOpen':True};self.gs[name]=g;self.b['groups'].append(g)
        node={'uuid':g['uuid'],'children':[],'isOpen':True};self.nodes[name]=node;(self.nodes[parent]['children'] if parent else self.b['outliner']).append(node)
    def cube(self,name,center,size,parent,mat='oak',front=None):
        center=np.array(center,float);size=np.array(size,float);x,y=MATERIALS[mat]
        faces={f:{'uv':[x,y,x+16,y+16],'texture':uid('atlas')} for f in helper.FACES}
        if front is not None:faces['north']['uv']=front
        e={'uuid':uid('cube:'+name),'name':name,'type':'cube','from':(center-size/2).tolist(),'to':(center+size/2).tolist(),
          'origin':center.tolist(),'rotation':[0,0,0],'box_uv':False,'shade':True,'rescale':False,'export':True,'faces':faces}
        self.b['elements'].append(e);self.nodes[parent]['children'].append(e['uuid']);return e


def model():
    data,icons=atlas();x=Builder(data);x.group('machine_root',[0,0,0]);x.group('cabinet',[0,0,0],'machine_root')
    specs=[('base_plinth',[0,1,0],[24,2,16],'rim'),('lower_cabinet',[0,10,0],[20,16,12],'panel'),
      ('left_case',[-9.1,24.4,0],[1.8,12.8,12],'oak'),('right_case',[9.1,24.4,0],[1.8,12.8,12],'oak'),
      ('back_wall',[0,24,5.4],[16.8,12,1.2],'panel'),('top_hood',[0,31,0],[22.4,2.8,13.4],'rim'),
      ('lower_window_apron',[0,19.4,-6.25],[20,2.8,.6],'carving'),('upper_window_apron',[0,28,-6.25],[20,5.6,.6],'oak'),
      ('left_brass_post',[-10.1,16.3,-6.15],[.55,28,.55],'brass'),('right_brass_post',[10.1,16.3,-6.15],[.55,28,.55],'brass'),
      ('top_brass_lip',[0,32.4,-6.7],[22.6,.5,.5],'brass'),
      ('window_rim_top',[0,25.55,-6.68],[17.8,.65,.6],'brass'),('window_rim_bottom',[0,20.45,-6.68],[17.8,.65,.6],'brass'),
      ('window_rim_left',[-8.8,23,-6.68],[.65,5.2,.6],'brass'),('window_rim_right',[8.8,23,-6.68],[.65,5.2,.6],'brass'),
      ('window_divider_left',[-2.5,23,-6.68],[.4,4.6,.65],'brass'),('window_divider_right',[2.5,23,-6.68],[.4,4.6,.65],'brass'),
      ('reel_dark_backing',[0,23,2.8],[17.1,8.2,.4],'dark'),
      ('coin_plate',[5.3,16.5,-6.15],[3,2.2,.35],'brass'),('coin_slot',[5.3,16.5,-6.37],[1.5,.24,.1],'black'),
      ('tray_dark_opening',[0,8.5,-6.2],[12,4.2,.4],'black'),('tray_bottom',[0,6.4,-7.4],[13,.65,3.4],'iron'),
      ('tray_left',[-6.35,7.1,-7.7],[.45,1.6,2.8],'brass'),('tray_right',[6.35,7.1,-7.7],[.45,1.6,2.8],'brass')]
    for n,c,sz,m in specs:x.cube(n,c,sz,'cabinet',m)
    x.cube('header_sign',[0,28.8,-6.76],[16.4,3.1,.3],'cabinet','velvet',[0,96,64,112])
    x.cube('lever_socket',[11.2,24.2,0],[2.8,3,3],'cabinet','iron');x.group('lever',[12.8,24.2,0],'machine_root')
    x.cube('lever_stem',[12.8,28.2,0],[.8,8.2,.8],'lever','brass');x.cube('lever_knob',[12.8,32.4,0],[2.6,2.6,2.6],'lever','red')
    for i,cx in enumerate([-5.,0.,5.]):
        root=f'reel_{i}';origin=np.array([cx,23,-1.8]);x.group(root,origin,'machine_root')
        x.cube(root+'_core',origin,[4.25,5,5],root,'dark')
        for j in range(8):
            sector=f'{root}_sector_{j}';x.group(sector,origin,root,[j*45,0,0])
            x.cube(sector,origin+[0,0,-3.6],[4.3,3.14,.3],sector,'cream',icons[j%4])
        x.cube(f'lamp_mount_{i}',[cx,33.1,-5.8],[2.2,1.6,1],'cabinet','brass');x.group(f'lamp_{i}',[cx,33.15,-6.36],'machine_root')
        x.cube(f'lamp_lit_{i}',[cx,33.15,-6.36],[1.3,1,.16],f'lamp_{i}','lamp')
    # In this front-facing coordinate convention, +X is the viewer's left.
    # Mirror the fixture layout so reel_0 stops on the viewer's left and the lever is on the right.
    for g in x.b['groups']:g['origin'][0]=-g['origin'][0]
    for e in x.b['elements']:
        e['from'][0],e['to'][0]=-e['to'][0],-e['from'][0];e['origin'][0]=-e['origin'][0]
        e['faces']['east'],e['faces']['west']=e['faces']['west'],e['faces']['east']
    assert len(x.b['elements'])<=BUDGET['cubes'];return x.b,data


def reel_angle(t,index,win):
    start=.23;stop=STOPS[index];total=360*(4+index)+(0 if win else index*45)
    a,b=.42,.58;T=stop-start;rate=total/(T-.5*(a+b));u=t-start
    if u<=0:return 0.
    if u<a:distance=.5*rate*u*u/a
    elif u<T-b:distance=rate*(u-.5*a)
    elif u<T:
        v=u-(T-b);distance=rate*(T-b-.5*a)+rate*(v-.5*v*v/b)
    else:distance=total
    return -distance


def pose(t,win=True,idle=False):
    lever=0 if idle else float(helper.curve(t,[(0,[0]),(.18,[-68]),(.30,[-68]),(.65,[0]),(LENGTH,[0])])[0])
    p={'lever':{'rotation':[lever,0,0]}}
    for i in range(3):
        p[f'reel_{i}']={'rotation':[0 if idle else reel_angle(t,i,win),0,0]}
        if idle:on=0
        elif t<.23:on=0
        elif t<STOPS[i]:on=int((t-.23)/.13)%3==i
        elif t<3.5:on=True
        elif win:on=int((t-3.5)/.19)%2==0 or t>=4.5
        else:on=t<3.7
        p[f'lamp_{i}']={'scale':[1 if on else 0]*3}
    return p


def make_clip(b,name,length,win=True,idle=False):
    hz=40;clip={'uuid':uid('animation:'+name),'name':name,'length':length,'loop':'loop' if idle else 'hold','snapping':hz,'override':False,'animators':{}}
    groups={g['name']:g for g in b['groups']};times=sorted(set([round(i/hz,6) for i in range(round(length*hz)+1)]+([t for t in STOPS if t<length] if not idle else [])))
    for n,channels in pose(0,win,idle).items():
        keys=[]
        for t in times:
            p=pose(t,win,idle)
            for ch in channels:keys.append(motion.key(ch,t,p[n][ch],'step' if ch=='scale' else 'linear'))
        clip['animators'][groups[n]['uuid']]={'name':n,'type':'bone','keyframes':keys}
    return clip


def display(b):
    # Use the lit winning hold, so every visible component is present in one entry.
    p=motion.sample(b['animations'][1],4.65);temp=copy.deepcopy(b);temp['animations']=[];p={n:{ch:v for ch,v in tr.items() if ch!='scale'} for n,tr in p.items()}
    temp=s.bake_pose(temp,p);saved=s.D
    try:s.D=D;return s.display(temp,'老虎机_整件Display调整')
    finally:s.D=saved


def build():
    assert not D.exists(),'Preserve saved stage and edits';b,data=model()
    b['animations']=[make_clip(b,'idle',2.,idle=True),make_clip(b,'spin_win',LENGTH),make_clip(b,'spin_miss',LENGTH,False)]
    write(D/'纹理/slot_machine_128.png',data);jsave(D/(TITLE+'.bbmodel'),b)
    aj=copy.deepcopy(b);aj['meta']={'format':'animated-java:format/blueprint','format_version':'1.11.0','uuid':uid('aj'),
      'save_location':str(D/(TITLE+'.ajblueprint')),'last_used_blueprint_id':'fallendream_npc:slot_machine'}
    aj['blueprint_settings']={'blueprint_id':'fallendream_npc:slot_machine','auto_render_box':False,'render_box':[4,3],
      'resource_pack_export_mode':'none','data_pack_export_mode':'none','target_minecraft_version':'1.21.5'}
    aj['texture_groups']=[];aj['variants']={'default':{'name':'default','display_name':'Default','uuid':uid('variant'),'slot_textures':{},'excluded_nodes':[],'is_default':True},'list':[]}
    jsave(D/(TITLE+'.ajblueprint'),aj);err=display(b)
    jsave(D/'制作记录.json',{'date':'2026-11-29','budget':BUDGET,'cubes':len(b['elements']),'groups':len(b['groups']),
      'source_fittings_atlas':str(SOURCE),'source_sha256':sha(SOURCE),'original_gaming_table_edited':False,
      'clips':['idle','spin_win','spin_miss'],'stop_seconds':STOPS,'display_error':err,'live_pack_or_world_changed':False,
      'native_reopened':False,'native_exported':False,'game_tested':False,
      'owned_hashes':{p.name:sha(p) for p in D.glob('*') if p.suffix in ['.bbmodel','.ajblueprint']}})
    print('Saved',len(b['elements']),'cubes',len(b['groups']),'groups',flush=True)


def scene(b):return s.Scene(b)


def render():
    b=load(D/(TITLE+'.bbmodel'));sc=scene(b);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',22);small=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',16)
    d=[.48,.22,-1];center=[1.3,17,-1.7];ppu=16
    for clip in b['animations'][1:]:
        frames=[]
        for i in range(round(clip['length']*20)):
            t=i/20;im=Image.new('RGB',(720,740),'#20252d');draw=ImageDraw.Draw(im)
            im.paste(sc.render(d,size=(720,650),center=center,ppu=ppu,frame=motion.frame(sc,clip,t)),(0,40))
            draw.text((16,8),'赌博房 · 三滚轮老虎机',font=font,fill='#e5dfcb')
            label='拉杆启动' if t<.65 else '滚轮转动' if t<2.25 else '依次停轮' if t<3.45 else ('中奖灯闪' if clip['name']=='spin_win' else '未中奖收尾')
            draw.text((16,702),label+' · 实际保存模型与原生关键帧',font=small,fill='#bec6b0');frames.append(im)
        name='老虎机_中奖演示.gif' if clip['name']=='spin_win' else '老虎机_未中奖演示.gif'
        frames[0].save(D/name,save_all=True,append_images=frames[1:],duration=50,loop=0,optimize=False,disposal=2)
        if clip['name']=='spin_win':
            board=Image.new('RGB',(2880,740),'#20252d')
            for i,t in enumerate([.2,1.1,2.65,4.55]):board.paste(frames[round(t*20)],(i*720,0))
            board.save(D/'老虎机_动作关键帧.png')
        print('Rendered',clip['name'],flush=True)
    board=Image.new('RGB',(2400,780),'#20252d');draw=ImageDraw.Draw(board)
    for i,(d,label) in enumerate([((0,.10,-1),'正面'),((1,.10,0),'侧面'),((0,.10,1),'背面'),((.7,.2,-1),'斜视')]):
        f=motion.frame(sc,b['animations'][1],4.65);pts=sc.pose(f)[0];v=s.unit(d);right=s.unit(np.cross([0,1,0],v));up=np.cross(v,right);c=(pts.min(0)+pts.max(0))/2;pp=min(530/np.ptp((pts-c)@right),670/np.ptp((pts-c)@up))
        board.paste(sc.render(d,size=(600,720),center=c,ppu=pp,frame=f),(i*600,40));draw.text((i*600+16,10),label,font=font,fill='#e5dfcb')
    board.save(D/'老虎机_四视图.png')


def check():
    rec=load(D/'制作记录.json');assert sha(Path(rec['source_fittings_atlas']))==rec['source_sha256']
    for n,h in rec['owned_hashes'].items():assert sha(D/n)==h
    b=load(D/(TITLE+'.bbmodel'));aj=load(D/(TITLE+'.ajblueprint'));sc=scene(b)
    for k in ['elements','groups','outliner','textures','animations','resolution']:assert b[k]==aj[k]
    assert len(b['elements'])<=BUDGET['cubes'] and len({e['uuid'] for e in b['elements']})==len(b['elements'])
    static=sc.pose()[0];assert static[:,1].min()>=0
    reel_elements=[e for e in b['elements'] if sc.element_bone[e['uuid']].startswith('reel_')]
    positions=[next(g['origin'][0] for g in b['groups'] if g['name']==f'reel_{i}') for i in range(3)]
    assert positions[0]>positions[1]>positions[2],positions
    results=[];minimum_apron_gap=1e9
    for clip in b['animations']:
        samples=round(clip['length']*240)+1;start=motion.matrices(sc,motion.sample(clip,0));last=None
        for tick in range(samples):
            t=tick/240;p=motion.sample(clip,t);m=motion.matrices(sc,p)
            assert np.max(abs(m['cabinet']-start['cabinet']))<1e-8
            if clip['name']=='idle':continue
            verts=np.vstack([sc.corners[e['uuid']]@m[sc.element_bone[e['uuid']]][:3,:3].T+m[sc.element_bone[e['uuid']]][:3,3] for e in reel_elements])
            minimum_apron_gap=min(minimum_apron_gap,float(verts[:,2].min()+5.95))
            assert verts[:,1].min()>18 and verts[:,1].max()<29.6 and verts[:,2].max()<2.6
            assert verts[:,2].min()>-5.95 and abs(verts[:,0]).max()<8.2
            values=np.array([p[f'reel_{i}']['rotation'][0] for i in range(3)])
            if last is not None:assert np.max(values-last)<1e-7
            for i,stop in enumerate(STOPS):
                if t>=stop:assert abs(values[i]-reel_angle(LENGTH,i,clip['name']=='spin_win'))<1e-5
            last=values
        first=motion.matrices(sc,motion.sample(clip,0));lastmat=motion.matrices(sc,motion.sample(clip,clip['length']))
        if clip['name']=='idle':assert max(np.max(abs(first[n]-lastmat[n])) for n in first)<1e-8
        else:
            end=motion.sample(clip,clip['length']);targets=[0,0,0] if clip['name']=='spin_win' else [0,45,90]
            for i,target in enumerate(targets):assert abs((-end[f'reel_{i}']['rotation'][0])%360-target)<1e-5
            assert all(end[f'lamp_{i}']['scale']==([1]*3 if clip['name']=='spin_win' else [0]*3) for i in range(3))
            assert end['lever']['rotation']==[0,0,0]
        results.append({'clip':clip['name'],'seconds':clip['length'],'samples_240Hz':samples,'passed':True})
    # Legal local Java cuboids plus hierarchy matrices, for offline verification only.
    out=D/'离线Java分部核验';world=sc.matrices();transforms={};codes=set();max_error=0.
    for name in sc.names:
        es=[e for e in b['elements'] if sc.element_bone[e['uuid']]==name]
        if not es:continue
        origin=np.array(next(g['origin'] for g in b['groups'] if g['name']==name));lo=np.min([np.array(e['from'])-origin for e in es],0);hi=np.max([np.array(e['to'])-origin for e in es],0);center=(lo+hi)/2
        java={'textures':{'0':'fallendream_npc:item/slot_machine_128'},'elements':[]}
        for e in es:
            cv=lambda q:(np.array(q)-origin-center+8).tolist()
            item={'from':cv(e['from']),'to':cv(e['to']),'faces':{}}
            assert e['rotation']==[0,0,0] and all(-16<=v<=32 for f in ['from','to'] for v in item[f])
            for face,f in e['faces'].items():item['faces'][face]={'texture':'#0','uv':(np.array(f['uv'])/8).tolist()}
            points=np.array([[item['to'][j] if mask>>j&1 else item['from'][j] for j in range(3)] for mask in range(8)])
            actual=(points-8+center)@world[name][:3,:3].T+world[name][:3,3];expected=sc.corners[e['uuid']]@world[name][:3,:3].T+world[name][:3,3]
            max_error=max(max_error,float(np.max(abs(actual-expected))));java['elements'].append(item)
        code=hashlib.sha256(json.dumps(java,sort_keys=True).encode()).hexdigest()[:16];codes.add(code)
        jsave(out/f'assets/fallendream_npc/models/slot_machine/{code}.json',java)
        jsave(out/f'assets/fallendream_npc/items/slot_machine/{code}.json',{'model':{'type':'minecraft:model','model':'fallendream_npc:slot_machine/'+code}})
        transforms[name]={'model':'fallendream_npc:slot_machine/'+code,'center':center.tolist(),'matrix':world[name].tolist()}
    write(out/'assets/fallendream_npc/textures/item/slot_machine_128.png',(D/'纹理/slot_machine_128.png').read_bytes())
    jsave(out/'assets/minecraft/atlases/blocks.json',{'sources':[{'type':'minecraft:single','resource':'fallendream_npc:item/slot_machine_128'}]})
    jsave(out/'分部变换.json',transforms);assert max_error<1e-7
    spec=importlib.util.spec_from_file_location('slot_audit',Path('C:/Users/qq303/.codex/skills/minecraft-modeling-item/scripts/audit_model.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);audits=[]
    for path in [D/(TITLE+'.bbmodel')]+list((out/'assets/fallendream_npc/models/slot_machine').glob('*.json')):
        native=path.suffix=='.bbmodel';report=module.audit(path,'generic' if native else 'java-legacy',None if native else out/'assets')
        jsave(D/'结构审计'/(path.stem+'.json'),report);audits.append(report)
    assert all(r['structural_errors_absent'] and r['dependencies_complete'] for r in audits),[(r['path'],r['errors']) for r in audits if r['errors']]
    for filename in ['老虎机_中奖演示.gif','老虎机_未中奖演示.gif']:
        im=Image.open(D/filename);duration=0
        for i in range(im.n_frames):im.seek(i);duration+=im.info.get('duration',0)
        assert duration==4800
    report={'passed':True,'clips':results,'samples_240Hz':sum(v['samples_240Hz'] for v in results),
      'minimum_reel_to_front_apron_gap':minimum_apron_gap,'reels_do_not_intersect_case_checked':True,'stop_seconds':STOPS,
      'cubes':len(b['elements']),'groups':len(b['groups']),'declared_faces':sum(len(e['faces']) for e in b['elements']),
      'textures':1,'texture_size':[128,128],'offline_export_models':len(codes),'geometry_bones':len(transforms),
      'maximum_export_vertex_error':max_error,'audit_count':len(audits),'gif_seconds_each':4.8,'display_error':rec['display_error'],
      'native_reopened':False,'native_exported':False,'game_tested':False,'FPS_tested':False,
      'scope':'Saved keys, monotone rotation, stopped alignment, lever return, cabinet/reel bounds and local Java cuboids/UV/dependencies; not an exhaustive collision or game animation proof.'}
    jsave(D/'动画与导出核验.json',report);print('Reels, stops, lever, apron clearance, audit and GIF checks PASS',flush=True)


def finish():
    rec=load(D/'制作记录.json');r=load(D/'动画与导出核验.json');assert r['passed']
    # Keep only the local parts referenced by the final saved hierarchy.
    out=D/'离线Java分部核验';transforms=load(out/'分部变换.json');keep={v['model'].split('/')[-1] for v in transforms.values()}
    for path in (out/'assets/fallendream_npc/models/slot_machine').glob('*.json'):
        if path.stem in keep:continue
        data=load(path);assert hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()[:16]==path.stem,'Preserve edited export'
        item=out/f'assets/fallendream_npc/items/slot_machine/{path.stem}.json';audit=D/'结构审计'/(path.stem+'.json')
        if item.exists():assert load(item)['model']['model']=='fallendream_npc:slot_machine/'+path.stem;item.unlink()
        if audit.exists():assert Path(load(audit)['path']).resolve()==path.resolve();audit.unlink()
        path.unlink()
    r['audit_count']=len(keep)+1;jsave(D/'动画与导出核验.json',r)
    write(D/'打开与动画说明.md',f'''# 赌博房 三滚轮老虎机动画

用户要求制作赌博房老虎机动画。现有赌博房使用赌桌而无独立老虎机模型，本轮新建独立候选，沿用现有陈设的深木、雕刻面板、黄铜边与酒红底色；三组八面立体滚轮、侧拉杆、投币缝、接币托盘、顶部状态灯均有真实几何与可编辑分组。滚轮图案为本轮绘制的碎晶、金币、叶片和星形，标题为“好运”。

打开 `{TITLE}.bbmodel`，在动画工作区选择：

- `idle`：2秒循环待机，拉杆归位、滚轮静止。
- `spin_win`：4.8秒，拉杆压下/回弹、三轮加速旋转、左中右在2.25/2.85/3.45秒停轮，三个碎晶对齐后顶部灯闪，保留结果。
- `spin_miss`：同样的启动和停轮节奏，最后呈现不同图案，状态灯熄灭后保留结果。

同名AJ工程使用 `fallendream_npc:slot_machine` 独立标识，关闭自动包导出。整件Display入口为 `老虎机_整件Display调整.bbmodel`，含全几何与正确贴图，采用中奖结果姿态。两份实际GIF、动作关键帧和正/侧/背/斜视图来自保存模型、UV与原生关键帧，非概念图或游戏截图。GIF为反复演示，原生转动片段为hold结束。

本候选61块/33组/{r['declared_faces']}声明面，1张128×128图集；3轮各8面，图案复用，单套几何加骨组旋转，没有逐帧复制整机。预算72块/1图集。材质取自现有功能房64图集并保留来源哈希，新图案与灯色放在其余区域。各轮与机壳前罩、顶底和背板保持间隙；机壳不随滚轮转动。

共{r['samples_240Hz']}个240Hz保存姿态检查待机循环、顺向旋转、准确停轮、停后稳定、拉杆回位和滚轮不穿机壳；前罩最小间隙{r['minimum_reel_to_front_apron_gap']:.6f}模型单位。BB/AJ、整件Display与{r['offline_export_models']}份实际Java局部分部的合法坐标、UV/贴图图集和反算通过，最大顶点误差{r['maximum_export_vertex_error']:.8f}。GIF两段均4.8秒。

中奖/未中奖是演示分支，没有改赌博房原费用、概率、奖励、押注次数、商人交互、房间或其他游戏机制，也没有展示或发放具体奖励数量。离线Java仅是结构核验样本，不能直接启用播放动画。未Blockbench原生重开、AJ编译、游戏接入/客户端/FPS实测；新外观和动作待审阅。后续从本目录实际保存母版继续，不重跑初建构建器覆盖用户修改。
''')
    for n,h in rec['owned_hashes'].items():assert sha(D/n)==h
    archive=D/'赌博房_老虎机动画_可编辑工程.zip';assert not archive.exists()
    files=[p for p in D.rglob('*') if p.is_file() and p.suffix!='.zip' and p.name not in ['交付封装.json','实际模型初查.png','停轮抽查.png']]
    with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for p in files:z.write(p,p.relative_to(D).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for p in files:assert hashlib.sha256(z.read(p.relative_to(D).as_posix())).hexdigest()==sha(p)
    jsave(D/'交付封装.json',{'archive':str(archive),'bytes':archive.stat().st_size,'sha256':sha(archive),'all_files_and_CRC_verified':True})
    print('Packaged editable slot-machine project',archive.stat().st_size,'bytes',flush=True)


if __name__=='__main__':globals()[sys.argv[1]]()
