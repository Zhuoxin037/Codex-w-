"""Independent editable NPC forging study. Never edits live packs or worlds."""
from pathlib import Path
import base64,copy,hashlib,io,json,math,sys,uuid,zipfile,importlib.util
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import build_forest_stag_static_20261123 as s
import b_staff_cast_refit_20261120 as motion

ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'模型设计/铸造坊商人_铁砧敲剑_20261129'
JAR=Path('D:/PCL 正式版 2.10.0/.minecraft/versions/1.21.5-Fabric 0.16.10/1.21.5-Fabric 0.16.10.jar')
TITLE='铸匠_铁砧敲剑_循环';LENGTH=2.8;HITS=[.55,1.25,2.10]
uid=lambda n:str(uuid.uuid5(uuid.UUID('89ddc505-89d3-4af5-88b4-f53f29001304'),n))
write,jsave,load,sha=s.write,s.jsave,s.load,s.sha
FACES=['north','south','east','west','up','down']


def closest_euler(value,previous):
    q=np.array(value);choices=[q,np.array([q[0]+180,180-q[1],q[2]+180])]
    choices=[q+360*np.round((previous-q)/360) for q in choices]
    return min(choices,key=lambda q:float(np.sum((q-previous)**2)))


def skin_uv(u,v,w,h,d):
    return {'north':[u+d,v+d,u+d+w,v+d+h],'south':[u+2*d+w,v+d,u+2*d+2*w,v+d+h],
      'west':[u,v+d,u+d,v+d+h],'east':[u+d+w,v+d,u+2*d+w,v+d+h],
      'up':[u+d,v,u+d+w,v+d],'down':[u+d+w,v,u+d+2*w,v+d]}


def atlas():
    im=Image.new('RGBA',(128,128));sources=[]
    with zipfile.ZipFile(JAR) as z:
        def get(resource):
            data=z.read('assets/minecraft/'+resource);sources.append({'resource':resource,'sha256':hashlib.sha256(data).hexdigest()})
            return Image.open(io.BytesIO(data)).convert('RGBA')
        skin=get('textures/entity/villager/villager.png')
        for name in ['type/taiga','profession/toolsmith','profession_level/iron']:
            skin.alpha_composite(get('textures/entity/villager/'+name+'.png'))
        im.paste(skin,(0,0))
        for name,xy in [('anvil',(64,0)),('anvil_top',(80,0)),('stripped_dark_oak_log',(64,16)),('iron_block',(80,16))]:
            im.paste(get('textures/block/'+name+'.png'),xy)
    colors={'leather':(79,58,45),'skin':(167,122,91),'steel':(130,133,132),'edge':(186,188,180),'grip':(91,63,42)}
    slots={}
    for i,(name,col) in enumerate(colors.items()):
        x,y=64+(i%4)*16,32+(i//4)*16;slots[name]=(x,y)
        tile=Image.new('RGBA',(16,16),col+(255,));dr=ImageDraw.Draw(tile)
        dr.line((0,0,15,0),fill=tuple(min(255,c+12) for c in col)+(255,));dr.line((0,15,15,15),fill=tuple(max(0,c-12) for c in col)+(255,))
        if name=='grip':
            for yy in [3,7,11]:dr.line((0,yy,15,yy),fill=(63,44,33,255))
        im.paste(tile,(x,y))
    out=io.BytesIO();im.save(out,format='PNG');return out.getvalue(),sources,slots


class Builder:
    def __init__(self,data,slots):
        self.b={'meta':{'format_version':'5.0','model_format':'free','box_uv':False},'name':TITLE,
          'resolution':{'width':128,'height':128},'ambientocclusion':True,'visible_box':[4,3,0],
          'elements':[],'groups':[],'outliner':[],'animations':[],
          'textures':[{'uuid':uid('atlas'),'id':'0','name':'smith_forging_128.png','width':128,'height':128,
             'uv_width':128,'uv_height':128,'source':'data:image/png;base64,'+base64.b64encode(data).decode(),
             'path':str(D/'纹理/smith_forging_128.png'),'relative_path':'纹理/smith_forging_128.png'}]}
        self.gs={};self.nodes={};self.slots=slots
    def group(self,name,origin,parent=None):
        g={'name':name,'uuid':uid('group:'+name),'origin':list(origin),'rotation':[0,0,0],'export':True,'isOpen':True}
        n={'uuid':g['uuid'],'children':[],'isOpen':True};self.gs[name]=g;self.nodes[name]=n;self.b['groups'].append(g)
        (self.nodes[parent]['children'] if parent else self.b['outliner']).append(n)
    def cube(self,name,c,sz,parent,mat=None,uv=None):
        c=np.array(c,float);sz=np.array(sz,float)
        if uv is None:
            x,y={'wood':(64,16),'iron':(80,16),**self.slots}[mat];uv={f:[x,y,x+16,y+16] for f in FACES}
        e={'name':name,'uuid':uid('cube:'+name),'type':'cube','from':(c-sz/2).tolist(),'to':(c+sz/2).tolist(),
          'origin':c.tolist(),'rotation':[0,0,0],'box_uv':False,'rescale':False,'shade':True,'export':True,
          'faces':{f:{'uv':list(u),'texture':uid('atlas')} for f,u in uv.items()}}
        self.b['elements'].append(e);self.nodes[parent]['children'].append(e['uuid']);return e


def model():
    data,sources,slots=atlas();x=Builder(data,slots);x.group('scene_root',[0,0,0]);x.group('npc_root',[0,0,0],'scene_root')
    x.group('body',[0,12,0],'npc_root');x.group('head',[0,24,0],'body')
    x.cube('villager_head',[0,29,0],[8,10,8],'head',uv=skin_uv(0,0,8,10,8))
    x.cube('villager_nose',[0,25,-5],[2,4,2],'head',uv=skin_uv(24,0,2,4,2))
    x.cube('taiga_hood',[0,29,0],[9.02,11.02,9.02],'head',uv=skin_uv(32,0,8,10,8))
    x.cube('villager_torso',[0,18,0],[8,12,6],'body',uv=skin_uv(16,20,8,12,6))
    x.cube('taiga_smith_coat',[0,14,0],[9,20,7],'body',uv=skin_uv(0,38,8,20,6))
    for sign,side in [(-1,'right'),(1,'left')]:
        x.group('leg_'+side,[sign*2,12,0],'npc_root');x.cube('leg_'+side,[sign*2,6,0],[4,12,4],'leg_'+side,uv=skin_uv(0,22,4,12,4))
        a,b,c=[sign*6,22,0],[sign*6,16,0],[sign*6,10,0]
        x.group('arm_upper_'+side,a,'body');x.group('arm_lower_'+side,b,'arm_upper_'+side);x.group('hand_'+side,c,'arm_lower_'+side)
        x.cube('sleeve_upper_'+side,[sign*6,19,0],[4,6,4],'arm_upper_'+side,'leather')
        x.cube('sleeve_lower_'+side,[sign*6,13.5,0],[3.8,5,3.8],'arm_lower_'+side,'leather')
        x.cube('hand_'+side,c,[3.5,3.4,3.6],'hand_'+side,'skin')
    x.group('hammer',[-6,10,0],'hand_right')
    x.cube('hammer_wood_handle',[-6,10,-3],[1.25,1.25,8],'hammer','wood')
    x.cube('hammer_forged_head',[-6,10,-6],[5,4,3.5],'hammer','steel')
    x.cube('hammer_striking_face',[-6,8.12,-6],[4.5,.25,3.25],'hammer','iron')
    x.group('anvil',[0,0,-13],'scene_root')
    with zipfile.ZipFile(JAR) as z:
        template=json.loads(z.read('assets/minecraft/models/block/template_anvil.json'))
    for i,element in enumerate(template['elements']):
        e=copy.deepcopy(element);e.update({'name':'vanilla_anvil_'+str(i),'uuid':uid('anvil:'+str(i)),'type':'cube',
          'origin':[0,0,-13],'rotation':[0,0,0],'box_uv':False,'export':True})
        for k in ['from','to']:e[k]=(np.array(e[k])+[-8,0,-21]).tolist()
        for face,f in e['faces'].items():
            ox,oy=(80,0) if f['texture']=='#top' else (64,0);u=f['uv'];f['uv']=[u[0]+ox,u[1]+oy,u[2]+ox,u[3]+oy];f['texture']=uid('atlas');f.pop('cullface',None)
        x.b['elements'].append(e);x.nodes['anvil']['children'].append(e['uuid'])
    x.group('sword',[0,16.4,-12],'scene_root')
    x.cube('sword_blade',[-1.1,16.4,-12],[14,.7,2.6],'sword','steel')
    x.cube('sword_edge',[-1.1,16.4,-13.21],[14,.72,.25],'sword','edge')
    x.cube('sword_point',[-8.5,16.4,-12],[.9,.7,1.4],'sword','edge')
    x.cube('sword_guard',[6.5,16.7,-12],[1,1.5,5],'sword','iron')
    x.cube('sword_grip',[10,16.7,-12],[6,1.3,1.3],'sword','grip')
    x.cube('sword_pommel',[13.25,16.7,-12],[1.1,1.8,1.8],'sword','iron')
    assert len(x.b['elements'])<=36
    return x.b,data,sources


def curve(t,keys):
    for (t0,v0),(t1,v1) in zip(keys[:-1],keys[1:]):
        if t<=t1:return np.array(v0)*(1-motion.smooth((t-t0)/(t1-t0)))+np.array(v1)*motion.smooth((t-t0)/(t1-t0))
    return np.array(keys[-1][1])


class Author:
    def __init__(self,b):self.sc=s.Scene(b);self.gs={g['name']:g for g in b['groups']}
    def worldrot(self,p,name,r):
        m=motion.matrices(self.sc,p);parent=self.sc.group_parents[self.gs[name]['uuid']];pr=m[self.sc.gname[parent]][:3,:3] if parent else np.eye(3)
        p.setdefault(name,{})['rotation']=s.euler(pr.T@r).tolist()
    def solve(self,p,side,target,r):
        ns=['arm_upper_'+side,'arm_lower_'+side,'hand_'+side];m=motion.matrices(self.sc,p);a=m[ns[0]][:3,3]
        elbow=s.two_bone(a,np.array(target),6,6,[-1 if side=='right' else 1,0,.15])
        self.worldrot(p,ns[0],s.align([0,-6,0],elbow-a));self.worldrot(p,ns[1],s.align([0,-6,0],np.array(target)-elbow));self.worldrot(p,ns[2],r)
    def pose(self,t):
        # Steady sword hand; right hand makes three distinct downward blows.
        keys=[(0,[-6,24,-5,35]),(.23,[-7.2,27,-3.3,62]),(.43,[-7.2,27,-3.3,62]),(.55,[-4.5,18.755,-6,0]),
          (.61,[-4.6,19.7,-6,8]),(.82,[-6.7,25,-4.4,44]),(1.10,[-7.0,26.1,-3.6,55]),(1.25,[-4.5,18.755,-6,0]),
          (1.31,[-4.6,19.9,-6,9]),(1.56,[-7.3,28,-3.1,68]),(1.92,[-7.3,28,-3.1,68]),(2.10,[-4.5,18.755,-6,0]),
          (2.17,[-4.6,20,-6,10]),(2.45,[-5.6,23,-5,25]),(2.8,[-6,24,-5,35])]
        q=curve(t,keys);dip=sum(max(0,1-abs(t-h)/.16) for h in HITS)
        p={'body':{'rotation':[-5-1.1*dip,0,-.25*dip]},'head':{'rotation':[-9+.5*dip,-3,0]}}
        self.solve(p,'right',q[:3],s.rotation({'rotation':[q[3],0,0]}));self.solve(p,'left',[10,17.7,-10.7],np.eye(3))
        return p


def build():
    assert not D.exists(),'Preserve existing candidate; edit saved master instead of rerunning.'
    b,data,sources=model();author=Author(b);poses=[author.pose(i/40) for i in range(round(LENGTH*40)+1)]
    for name in poses[0]:
        previous=np.array(poses[0][name]['rotation'])
        for p in poses:
            previous=closest_euler(p[name]['rotation'],previous);p[name]['rotation']=previous.tolist()
    clip={'name':'forge_sword_loop','uuid':uid('forge_sword_loop'),'length':LENGTH,'loop':'loop','snapping':40,'override':False,'animators':{}}
    groups={g['name']:g for g in b['groups']}
    for name,channels in poses[0].items():
        clip['animators'][groups[name]['uuid']]={'name':name,'type':'bone','keyframes':[
          motion.key(ch,i/40,p[name][ch]) for i,p in enumerate(poses) for ch in channels]}
    b['animations']=[clip];write(D/'纹理/smith_forging_128.png',data);jsave(D/(TITLE+'.bbmodel'),b)
    aj=load(ROOT/'模型设计/矿洞层主_凿脉者_概念_20261125/阶段三_直柄矿镐与抡镐修正/凿脉者_一阶段_矿镐重凿修订.ajblueprint')
    for k in ['elements','groups','outliner','textures','animations','resolution']:aj[k]=copy.deepcopy(b[k])
    aj['name']=TITLE;aj['visible_box']=copy.deepcopy(b['visible_box'])
    aj['meta'].update({'save_location':str(D/(TITLE+'.ajblueprint')),'uuid':uid('aj_project'),'last_used_blueprint_id':'fallendream_npc:forge_smith'})
    aj['blueprint_settings'].update({'blueprint_id':'fallendream_npc:forge_smith','render_box':[4,3]})
    aj['variants']['default']['uuid']=uid('aj_default_variant');jsave(D/(TITLE+'.ajblueprint'),aj)
    old=s.D
    try:
        s.D=D;display=copy.deepcopy(b);display['animations']=[];display=s.bake_pose(display,poses[0]);display_error=s.display(display,'铸匠_完整场景_Display调整')
    finally:s.D=old
    jsave(D/'制作记录.json',{'date':'2026-11-29','scope':'铸造坊村民商人在铁砧上敲剑的独立动画候选，不接入游戏',
      'cubes':len(b['elements']),'groups':len(b['groups']),'budget_cubes':36,'budget_textures':1,'texture_size':[128,128],
      'source_textures':sources,'anvil_source':'Minecraft 1.21.5 template_anvil','display_error':display_error,
      'hits_seconds':HITS,'owned_hashes':{p.name:sha(p) for p in D.glob('*') if p.suffix in ['.bbmodel','.ajblueprint']},
      'native_reopened':False,'native_exported':False,'game_tested':False,'live_packs_or_world_changed':False})
    print('Saved',len(b['elements']),'cubes',len(b['groups']),'groups',flush=True)


def render():
    b=load(D/(TITLE+'.bbmodel'));sc=s.Scene(b);a=b['animations'][0];frames=[motion.frame(sc,a,i/20) for i in range(56)]
    # Match saved face UV rotations, including the vanilla anvil side faces.
    start=0
    for e in b['elements']:
        for f in e['faces'].values():
            if f.get('texture') is None:continue
            if f.get('rotation',0):sc.uv[start:start+4]=np.roll(sc.uv[start:start+4],int(f['rotation'])//90,axis=0)
            start+=4
    direction=[.85,.32,-1];pts=np.vstack([sc.pose(f)[0] for f in frames]);center=(pts.min(0)+pts.max(0))/2
    v=s.unit(direction);right=s.unit(np.cross([0,1,0],v));up=np.cross(v,right);ppu=min(630/np.ptp((pts-center)@right),550/np.ptp((pts-center)@up))
    font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',22);small=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',16)
    imgs=[]
    for i,f in enumerate(frames):
        im=Image.new('RGB',(760,700),'#20252d');dr=ImageDraw.Draw(im)
        im.paste(sc.render(direction,size=(760,610),center=center,ppu=ppu,frame=f),(0,40));dr.text((20,9),'铸造坊 · 铁砧敲剑',font=font,fill='#e5dfcb')
        dr.text((20,664),'实际保存模型 / 原生关键帧 / 2.8秒循环',font=small,fill='#bec6b0');imgs.append(im)
    imgs[0].save(D/'铸造坊商人_铁砧敲剑.gif',save_all=True,append_images=imgs[1:],duration=50,loop=0,optimize=False,disposal=2)
    board=Image.new('RGB',(2280,700),'#20252d')
    for col,t in enumerate([.425,.55,.65]):board.paste(imgs[round(t*20)],(col*760,0))
    ImageDraw.Draw(board).text((20,630),'蓄力举锤 → 锤面敲到剑刃 → 弹起回收',font=font,fill='#e5dfcb');board.save(D/'敲剑_关键姿态.png')
    views=Image.new('RGB',(2400,800),'#20252d');dr=ImageDraw.Draw(views)
    for i,(direction,label) in enumerate([((0,.15,-1),'正面'),((1,.15,0),'侧面'),((0,.15,1),'背面'),((.8,.35,-1),'斜视')]):
        frame=motion.frame(sc,a,.55);p=sc.pose(frame)[0];v=s.unit(direction);r=s.unit(np.cross([0,1,0],v));u=np.cross(v,r);c=(p.min(0)+p.max(0))/2;ppu=min(520/np.ptp((p-c)@r),680/np.ptp((p-c)@u))
        views.paste(sc.render(direction,size=(600,740),center=c,ppu=ppu,frame=frame),(i*600,40));dr.text((i*600+15,10),label,font=font,fill='#e5dfcb')
    views.save(D/'铸匠_四视图.png');print('Saved actual motion and views',flush=True)


def check(cube_budget=36):
    rec=load(D/'制作记录.json')
    for name,h in rec['owned_hashes'].items():assert sha(D/name)==h,'Preserve edit: '+name
    b=load(D/(TITLE+'.bbmodel'));aj=load(D/(TITLE+'.ajblueprint'));sc=s.Scene(b);clip=b['animations'][0]
    for k in ['elements','groups','outliner','textures','animations','resolution']:assert b[k]==aj[k]
    assert aj['blueprint_settings']['blueprint_id']=='fallendream_npc:forge_smith'
    assert clip['loop']=='loop' and clip['length']==LENGTH
    assert len({e['uuid'] for e in b['elements']})==len(b['elements']) and len(b['elements'])<=cube_budget
    emap={e['name']:e for e in b['elements']};mat0=motion.matrices(sc,motion.sample(clip,0));mat1=motion.matrices(sc,motion.sample(clip,LENGTH))
    loop_error=max(float(np.max(abs(mat0[n]-mat1[n]))) for n in mat0);assert loop_error<1e-7
    def vertices(name,m):
        e=emap[name];bone=sc.element_bone[e['uuid']];return sc.corners[e['uuid']]@m[bone][:3,:3].T+m[bone][:3,3]
    contacts=[];maximum_hand_error=0.;minimum_hammer_clearance=1e9
    blade_top=emap['sword_edge']['to'][1]
    for i in range(round(LENGTH*240)+1):
        t=i/240;p=motion.sample(clip,t);m=motion.matrices(sc,p)
        points=sc.pose({'matrices':{n:v.T.reshape(-1).tolist() for n,v in m.items()}})[0]
        assert points[:,1].min()>-1e-7
        foot_min=min(vertices('leg_'+side,m)[:,1].min() for side in ['left','right']);assert abs(foot_min)<1e-7
        h=vertices('hammer_striking_face',m);minimum_hammer_clearance=min(minimum_hammer_clearance,float(h[:,1].min()-blade_top))
        # Attached tool origin is exactly the right wrist; left palm remains fixed around the grip.
        maximum_hand_error=max(maximum_hand_error,float(np.linalg.norm(m['hammer'][:3,3]-m['hand_right'][:3,3])),
          float(np.linalg.norm(m['hand_left'][:3,3]-[10,17.7,-10.7])))
    assert maximum_hand_error<.001 and minimum_hammer_clearance>-.025,(maximum_hand_error,minimum_hammer_clearance)
    for hit in HITS:
        m=motion.matrices(sc,motion.sample(clip,hit));h=vertices('hammer_striking_face',m);center=h.mean(0)
        assert abs(float(h[:,1].min())-blade_top)<.025
        assert -8<center[0]<5.9 and -13.3<center[2]<-10.7
        contacts.append({'time':hit,'hammer_face_min_y':float(h[:,1].min()),'blade_top_y':blade_top,'center_xz':center[[0,2]].tolist()})
    jumps=[]
    for track in clip['animators'].values():
        values=np.array([[float(k['data_points'][0][axis]) for axis in 'xyz'] for k in track['keyframes'] if k['channel']=='rotation'])
        if len(values)>1 and np.max(abs(np.diff(values,axis=0)))>90:jumps.append(track['name'])
    assert not jumps,jumps
    # Real Java 1.21.5 cuboid samples, one local model per rigid group; no animated geometry duplication.
    out=D/'离线Java分部核验';world=sc.matrices();transforms={};max_error=0.;codes=set()
    for name in sc.names:
        es=[e for e in b['elements'] if sc.element_bone[e['uuid']]==name]
        if not es:continue
        origin=np.array(next(g['origin'] for g in b['groups'] if g['name']==name));lo=np.min([np.array(e['from'])-origin for e in es],0);hi=np.max([np.array(e['to'])-origin for e in es],0);center=(lo+hi)/2
        java={'textures':{'0':'fallendream_npc:item/forge/smith_forging_128'},'elements':[]}
        for e in es:
            convert=lambda q:(np.array(q)-origin-center+8).tolist()
            item={'from':convert(e['from']),'to':convert(e['to']),'faces':{}}
            assert e['rotation']==[0,0,0] and all(-16<=v<=32 for k in ['from','to'] for v in item[k])
            for f,v in e['faces'].items():
                item['faces'][f]={'texture':'#0','uv':(np.array(v['uv'])/8).tolist()}
                if 'rotation' in v:item['faces'][f]['rotation']=v['rotation']
            pts=np.array([[item['to'][j] if mask>>j&1 else item['from'][j] for j in range(3)] for mask in range(8)])
            pts=(pts-8+center)@world[name][:3,:3].T+world[name][:3,3]
            max_error=max(max_error,float(np.max(abs(pts-vertices(e['name'],world)))))
            java['elements'].append(item)
        code=hashlib.sha256(json.dumps(java,sort_keys=True).encode()).hexdigest()[:16];codes.add(code)
        jsave(out/('assets/fallendream_npc/models/forge/'+code+'.json'),java)
        jsave(out/('assets/fallendream_npc/items/forge/'+code+'.json'),{'model':{'type':'minecraft:model','model':'fallendream_npc:forge/'+code}})
        transforms[name]={'model':'fallendream_npc:forge/'+code,'local_center':center.tolist(),'matrix':world[name].tolist()}
    write(out/'assets/fallendream_npc/textures/item/forge/smith_forging_128.png',(D/'纹理'/b['textures'][0]['name']).read_bytes())
    jsave(out/'assets/minecraft/atlases/blocks.json',{'sources':[{'type':'minecraft:single','resource':'fallendream_npc:item/forge/smith_forging_128'}]})
    jsave(out/'分部变换.json',transforms);assert max_error<1e-7
    spec=importlib.util.spec_from_file_location('smith_audit',Path('C:/Users/qq303/.codex/skills/minecraft-modeling-item/scripts/audit_model.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);audits=[]
    for p in [D/(TITLE+'.bbmodel')]+list((out/'assets/fallendream_npc/models/forge').glob('*.json')):
        r=module.audit(p,'generic' if p.suffix=='.bbmodel' else 'java-legacy',None if p.suffix=='.bbmodel' else out/'assets')
        jsave(D/'结构审计'/(p.stem+'.json'),r);audits.append(r)
    assert all(r['structural_errors_absent'] and r['dependencies_complete'] for r in audits),[(r['path'],r['errors']) for r in audits if r['errors']]
    im=Image.open(D/'铸造坊商人_铁砧敲剑.gif');duration=0
    for i in range(im.n_frames):im.seek(i);duration+=im.info.get('duration',0)
    assert duration==2800
    jsave(D/'动画与导出核验.json',{'passed':True,'samples_240Hz':673,'loop_matrix_error':loop_error,'hand_attachment_error':maximum_hand_error,
      'hammer_minimum_clearance_to_blade':minimum_hammer_clearance,'contacts':contacts,'display_error':rec['display_error'],
      'offline_export_models':len(codes),'maximum_export_vertex_error':max_error,'audit_count':len(audits),'gif_seconds':duration/1000,
      'cubes':len(b['elements']),'declared_faces':sum(len(e['faces']) for e in b['elements']),'textures':1,'texture_pixels':128*128,
      'scope':'Saved native keys, fixed feet, loop, tool attachment and hammer/sword height; offline Java local cuboids/UV/dependencies. Not exhaustive arbitrary collision.',
      'native_reopened':False,'native_exported':False,'game_tested':False,'FPS_tested':False})
    print('Motion/contact/Java parts/audit/GIF checks PASS',flush=True)


def finish():
    rec=load(D/'制作记录.json');r=load(D/'动画与导出核验.json');assert r['passed']
    write(D/'打开与动画说明.md',f'''# 铸造坊商人 铁砧敲剑

用户要求先制作铸造坊NPC商人在铁砧上敲剑的动画。本候选保留村民8×10头部、8×12躯干、12高双腿与长鼻轮廓，沿用针叶林村民+工具匠原版贴图；将原抱臂改为可活动双臂。角色、锤、剑和铁砧均有独立可编辑组。没有替换正式NPC、房间陈设或交易功能。

打开 `{TITLE}.bbmodel`，在动画工作区选择 `forge_sword_loop`。2.8秒循环，0.55/1.25/2.10秒敲击：前两锤较轻，第三锤抬高再敲；左手固定扶剑柄，剑刃平置砧面，身体略随落锤前倾。没有添加音效或火花，后续接入时可按这三个实际落锤时间联动。

同名AJ工程使用独立 `fallendream_npc:forge_smith` 标识，关闭自动包导出。`铸匠_完整场景_Display调整.bbmodel` 包含角色、工具与铁砧全几何及贴图，可统一调整整件Display。PNG/GIF来自实际保存模型/UV/原生关键帧，非概念图或游戏截图。

26块/15组，声明{r['declared_faces']}面，1张128×128图集；1套几何加骨组运动，没有整件逐帧复制。预算36块/1贴图。铁砧沿用本机1.21.5原版四块几何；村民头身原贴图、铁砧/木料/金属来源与哈希在制作记录。手臂皮革、掌部和工具小色块为本候选绘制。透明兜帽层与独立关节保留；未把未经证明隐藏的面批量删除。

673个240Hz姿态核对循环、足底、锤面不穿剑刃、三次实际落点及手部连接，首尾矩阵误差{r['loop_matrix_error']:.8f}、连接误差{r['hand_attachment_error']:.8f}。BB/AJ及整件Display核对通过，{r['offline_export_models']}份实际Java分部通过1.21.5局部规则、UV、纹理依赖与几何反算审计。GIF真实合并帧时长为2.8秒。限定核验范围见JSON，不能视为完整物理碰撞证明。

离线Java目录仅是分部结构核验样本，不能直接作为会播放骨骼动画的资源包。未Blockbench原生重开、AJ原生编译、游戏接入/客户端/FPS实测；当前外观与动画待审阅。未改正式DP/RP/存档或其他模型。后续从本目录实际保存工程继续。
''')
    for name,h in rec['owned_hashes'].items():assert sha(D/name)==h
    archive=D/'铸造坊商人_铁砧敲剑_可编辑工程.zip';assert not archive.exists()
    files=[p for p in D.rglob('*') if p.is_file() and p.suffix!='.zip' and p.name!='交付封装.json']
    with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for p in files:z.write(p,p.relative_to(D).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for p in files:assert hashlib.sha256(z.read(p.relative_to(D).as_posix())).hexdigest()==sha(p)
    jsave(D/'交付封装.json',{'archive':str(archive),'bytes':archive.stat().st_size,'sha256':sha(archive),'all_files_and_CRC_verified':True})
    print('Packaged editable project',archive.stat().st_size,'bytes',flush=True)


if __name__=='__main__':globals()[sys.argv[1]]()
