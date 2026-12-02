# -*- coding: utf-8 -*-
"""生成可播放的装备特效动态预览 HTML。

点云静态图看不出"放出来是什么样"，这里按 dust 的实际行为近似：
  - 同一 tick 全部生成
  - 按 delta 缓慢飘散 + 轻微重力
  - 生命周期内逐渐缩小、淡出
  - Canvas 加色混合 + 第一人称准星/热键栏

数据源就是已部署的 mcfunction，不是另画一套。
"""
import importlib.util
import io
import json
import os
import zlib

import numpy as np

ROOT = r'D:/数据包'
PREV = os.path.join(ROOT, '.workbuddy', 'particle_preview.py')
FX = os.path.join(ROOT, 'fallendream/data/fallendream/function/equip/fx')
OUT = os.path.join(ROOT, 'outputs/坠梦_特效预览_20261130/特效动态预览.html')

spec = importlib.util.spec_from_file_location('pp', PREV)
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)

# 只收精器(t3)/秘器(t4)：常器/异器/禁器等超限版再做。
ITEMS = [
    ('burst_dawn', 'lance',  '爆裂黎明 · 直刺', 78, 6, 3.4, (255, 224, 66)),
    ('remelt',     'burst',  '热熔 · 爆发',     22, 10, 3.2, (255, 140, 40)),
    ('ballad',     'score',  '歌谣 · 音环法阵',  0, 38, 4.6, (255, 220, 80)),
    ('ballad',     'cadence','歌谣 · 定格梦罩',  8, 22, 4.2, (255, 220, 80)),
    ('aftersound', 'ripple', '余响 · 涟漪',     12, 30, 4.0, (255, 150, 210)),
    ('bulwark',    'veil',   '肉盾 · 护壳',      0, 6, 2.9, (200, 155, 90)),
    ('thunder_wedge','pillar','雷楔 · 雷柱',    22, 12, 4.2, (255, 232, 120)),
    ('blaze_armor','veil',   '焱 · 挨打反击',    0, 8, 3.0, (255, 110, 40)),
    ('tinder',     'ignite', '火种 · 点燃',      0, 35, 4.4, (255, 160, 40)),
    ('long_night', 'sigil',  '长夜 · 夜原',      0, 38, 5.2, (160, 110, 220)),
    ('purge_fire', 'ripple', '涤火 · 回血',     12, 30, 4.0, (255, 220, 130)),
    ('gu_poison',  'fang',   '蛊毒 · 施法毒牙', 22, 9, 4.6, (120, 235, 90)),
    ('gu_poison',  'fang_mark','蛊毒 · 噬心点杀', 0, 14, 3.2, (120, 235, 90)),
    ('lethe_shore','burst',  '沉溺忘川 · 爆发', 22, 10, 3.8, (150, 110, 220)),
    ('begonia',    'sigil',  '海棠 · 漩涡',      0, 38, 5.2, (80, 170, 240)),
    ('apocalypse', 'sigil',  '启示录 · 灾示',    0, 38, 5.2, (255, 220, 130)),
    ('dark_sun',   'lance',  '黯日 · 影矢',     78, 6, 3.4, (220, 70, 60)),
]

data = {}
for equip, shape, label, yaw, pitch, dist, hot in ITEMS:
    fp = os.path.join(FX, equip, shape + '.mcfunction')
    pts = pp.parse_file(fp)
    arr = []
    for i, (pos, col, size) in enumerate(pts):
        seed = zlib.crc32(('%s|%s|%d' % (equip, shape, i)).encode('utf-8'))
        rr = np.random.default_rng(seed)
        drift = (rr.random(3) * 2 - 1) * 0.16
        arr.append([round(float(pos[0]), 3), round(float(pos[1]), 3),
                    round(float(pos[2]), 3),
                    int(col[0]), int(col[1]), int(col[2]),
                    round(float(size), 3),
                    round(float(drift[0]), 3), round(float(drift[1]), 3),
                    round(float(drift[2]), 3)])
    data[label] = dict(pts=arr, yaw=yaw, pitch=pitch, dist=dist,
                       hot=list(hot), file='%s/%s' % (equip, shape))

payload = json.dumps(data, ensure_ascii=False, separators=(',', ':'))

HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>坠梦 · 装备特效动态预览</title>
<style>
  :root { --bg:#101013; --pan:#191a1e; --line:#303136; --tx:#e8dfc9; --dim:#969187; --acc:#c9a86a; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--tx); font-family:"Microsoft YaHei","PingFang SC",sans-serif; }
  header { padding:14px 20px 8px; }
  h1 { margin:0; font-size:20px; font-weight:700; letter-spacing:.5px; }
  .sub { color:var(--dim); font-size:12px; margin-top:4px; }
  .wrap { display:flex; gap:16px; padding:10px 20px 22px; align-items:flex-start; flex-wrap:wrap; }
  .stage { flex:1 1 620px; min-width:520px; }
  canvas { width:100%; height:auto; display:block; border:1px solid var(--line); background:#0a0a0c; border-radius:3px; }
  .ctl { display:flex; gap:8px; align-items:center; margin-top:10px; flex-wrap:wrap; font-size:12px; color:var(--dim); }
  button { background:var(--pan); color:var(--tx); border:1px solid var(--line); border-radius:3px;
           padding:6px 11px; font-size:12px; cursor:pointer; font-family:inherit; }
  button:hover { border-color:var(--acc); color:#fff; }
  button.on { background:#4a3b24; border-color:var(--acc); color:#ffe9b8; }
  .side { width:210px; flex:0 0 210px; }
  .side h2 { font-size:12px; color:var(--dim); font-weight:400; margin:2px 0 8px; }
  .list { display:flex; flex-direction:column; gap:4px; }
  .list button { text-align:left; padding:7px 10px; }
  .meta { margin-top:14px; padding:10px; border:1px solid var(--line); background:var(--pan); font-size:11px; line-height:1.7; color:var(--dim); }
  .meta b { color:var(--tx); font-weight:600; }
</style>
</head>
<body>
<header>
  <h1>坠梦 · 装备特效动态预览</h1>
  <div class="sub">直接读已写入的 mcfunction 粒子命令。按 dust 的行为飘散与淡出；这是近似，不是游戏内截图。</div>
</header>
<div class="wrap">
  <div class="stage">
    <canvas id="cv" width="980" height="640"></canvas>
    <div class="ctl">
      <button id="play">暂停</button>
      <button id="slow">慢动作 ×0.3</button>
      <button id="again">重播</button>
      <span id="clock">0.00 s</span>
      <span>·</span><span>鼠标点左侧切换装备</span>
    </div>
  </div>
  <div class="side">
    <h2>已接入的 10 处</h2>
    <div class="list" id="list"></div>
    <div class="meta" id="meta"></div>
  </div>
</div>
<script>
const DATA = __DATA__;
const names = Object.keys(DATA);
let cur = names[0], playing = true, speed = 1, t0 = performance.now(), elapsed = 0;
const cv = document.getElementById('cv'), ctx = cv.getContext('2d');
const W = cv.width, H = cv.height, EYE_H = 1.62;
const LIFE = 1.15, LOOP = 1.95;

const listEl = document.getElementById('list');
names.forEach(function(n){
  const b = document.createElement('button');
  b.textContent = n;
  b.onclick = function(){ cur = n; elapsed = 0; t0 = performance.now(); refresh(); };
  b.dataset.n = n;
  listEl.appendChild(b);
});
function refresh(){
  Array.prototype.forEach.call(listEl.children, function(b){ b.className = (b.dataset.n===cur)?'on':''; });
  const d = DATA[cur];
  document.getElementById('meta').innerHTML =
    '<b>'+cur+'</b><br>来源函数<br><span style="color:#c9a86a">'+d.file+'.mcfunction</span><br><br>'+
    '粒子数 <b>'+d.pts.length+'</b><br>机位 yaw '+d.yaw+'° / pitch '+d.pitch+'° / dist '+d.dist+
    '<br><br>同一 tick 全部生成<br>按 delta 飘散 + 轻微重力<br>缩小并淡出';
}
refresh();
document.getElementById('play').onclick = function(e){
  playing = !playing; e.target.textContent = playing?'暂停':'播放';
  if(playing){ t0 = performance.now(); }
};
document.getElementById('slow').onclick = function(e){
  speed = (speed===1)?0.3:1; e.target.textContent = (speed===1)?'慢动作 ×0.3':'正常速度';
};
document.getElementById('again').onclick = function(){ elapsed=0; t0=performance.now(); };

function norm(v){ const m=Math.hypot(v[0],v[1],v[2])||1; return [v[0]/m,v[1]/m,v[2]/m]; }
function cross(a,b){ return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]; }
function dot(a,b){ return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; }

function drawGrid(cam){
  ctx.strokeStyle = 'rgba(120,116,108,0.16)'; ctx.lineWidth = 1;
  const focal = H/(2*Math.tan(38*Math.PI/180));
  for(let i=-4;i<=4;i++){
    ctx.beginPath(); let first=true;
    for(let t=-4;t<=4.01;t+=0.25){
      const p = project([i,0,t],cam,focal);
      if(p[2]<0.1) continue;
      if(first){ ctx.moveTo(p[0],p[1]); first=false; } else ctx.lineTo(p[0],p[1]);
    }
    ctx.stroke();
    ctx.beginPath(); first=true;
    for(let t=-4;t<=4.01;t+=0.25){
      const p = project([t,0,i],cam,focal);
      if(p[2]<0.1) continue;
      if(first){ ctx.moveTo(p[0],p[1]); first=false; } else ctx.lineTo(p[0],p[1]);
    }
    ctx.stroke();
  }
}
function project(p, cam, focal){
  const v = [p[0]-cam.eye[0], p[1]-cam.eye[1], p[2]-cam.eye[2]];
  const z = dot(v, cam.fwd);
  if(z < 0.08) return [-999,-999,z];
  return [W/2 + focal*dot(v,cam.right)/z, H/2 - focal*dot(v,cam.up)/z, z];
}

function hud(d){
  // 准星
  ctx.strokeStyle='rgba(255,255,255,0.78)'; ctx.lineWidth=2;
  ctx.beginPath();
  ctx.moveTo(W/2-9,H/2); ctx.lineTo(W/2-3,H/2);
  ctx.moveTo(W/2+3,H/2); ctx.lineTo(W/2+9,H/2);
  ctx.moveTo(W/2,H/2-9); ctx.lineTo(W/2,H/2-3);
  ctx.moveTo(W/2,H/2+3); ctx.lineTo(W/2,H/2+9);
  ctx.stroke();
  // 热键栏
  const bw=46, gap=4, total=9*bw+8*gap, x0=(W-total)/2, y0=H-64;
  for(let i=0;i<9;i++){
    const x=x0+i*(bw+gap);
    ctx.fillStyle = (i===4)?'rgba(255,255,255,0.16)':'rgba(12,12,14,0.66)';
    ctx.fillRect(x,y0,bw,bw);
    ctx.strokeStyle=(i===4)?'rgba(255,235,190,0.9)':'rgba(160,155,148,0.38)';
    ctx.lineWidth=(i===4)?2:1; ctx.strokeRect(x,y0,bw,bw);
    if(i===4){
      ctx.fillStyle='rgb('+d.hot.join(',')+')';
      ctx.fillRect(x+14,y0+13,18,18);
      ctx.fillStyle='rgba(255,255,255,0.25)'; ctx.fillRect(x+14,y0+13,18,5);
    }
  }
  ctx.font='13px "Microsoft YaHei"'; ctx.fillStyle='rgba(232,223,201,0.85)';
  ctx.fillText(cur, 16, H-18);
}

function frame(now){
  if(playing){ elapsed += (now-t0)*speed/1000; t0=now; }
  if(elapsed>LOOP) elapsed -= LOOP;
  const d = DATA[cur];
  const bg = ctx.createRadialGradient(W/2,H*0.52,60,W/2,H*0.52,H);
  bg.addColorStop(0,'#1b1b1f'); bg.addColorStop(1,'#09090b');
  ctx.fillStyle=bg; ctx.fillRect(0,0,W,H);
  const a=d.yaw*Math.PI/180, e=d.pitch*Math.PI/180;
  const eye=[d.dist*Math.sin(a)*Math.cos(e), 1.05+d.dist*Math.sin(e), d.dist*Math.cos(a)*Math.cos(e)];
  const fwd=norm([-eye[0],1.05-eye[1],-eye[2]]);
  const right=norm(cross(fwd,[0,1,0]));
  const up=cross(right,fwd);
  const cam={eye:eye,fwd:fwd,right:right,up:up};
  const focal=H/(2*Math.tan(38*Math.PI/180));
  drawGrid(cam);

  ctx.globalCompositeOperation='lighter';
  const age=elapsed;
  const pts=d.pts;
  for(let i=0;i<pts.length;i++){
    const p=pts[i];
    if(age<0||age>LIFE) continue;
    const k=age/LIFE;
    const x=p[0]+p[7]*age*2.4;
    const y=p[1]+p[8]*age*2.4-0.30*age*age;
    const z=p[2]+p[9]*age*2.4;
    const q=project([x,y,z],cam,focal);
    if(q[2]<0.1) continue;
    const r=Math.max(0.8, focal*p[6]*0.055/z*(1-0.42*k));
    const al=(1-k)*0.86;
    ctx.fillStyle='rgba('+p[3]+','+p[4]+','+p[5]+','+al.toFixed(3)+')';
    ctx.fillRect(q[0]-r/2,q[1]-r/2,r,r);
  }
  ctx.globalCompositeOperation='source-over';
  hud(d);
  document.getElementById('clock').textContent=age.toFixed(2)+' s';
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
</script>
</body>
</html>
'''

html = HTML.replace('__DATA__', payload)
with io.open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write(html)
print('->', OUT, '%.1f KB' % (len(html.encode('utf-8')) / 1024.0))
for k, v in data.items():
    print('  %-18s %4d 点' % (k, len(v['pts'])))
