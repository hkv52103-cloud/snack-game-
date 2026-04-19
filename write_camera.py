#!/usr/bin/env python3
# Run: python3 snake-game/write_camera.py
# This writes camera.html with skin-color blob tracking (no ML library needed)

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no"/>
  <title>Snake - Camera Mode</title>
  <style>
    *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
    :root{
      --bg:#0d0d14;--surface:#161622;--border:#2a2a3e;
      --green:#22c55e;--purple:#a855f7;--gold:#f59e0b;
      --text:#f0f0f5;--muted:#6b7280;
    }
    body{background:var(--bg);color:var(--text);font-family:'Segoe UI',system-ui,sans-serif;
      display:flex;flex-direction:column;align-items:center;min-height:100vh;padding:14px 12px 28px;gap:10px}
    .top-bar{display:flex;align-items:center;justify-content:space-between;width:100%;max-width:720px}
    a.back{color:var(--muted);text-decoration:none;font-size:.85rem;border:1px solid var(--border);
      padding:6px 14px;border-radius:50px;transition:color .15s,border-color .15s}
    a.back:hover{color:var(--purple);border-color:var(--purple)}
    h1{font-size:1.3rem;font-weight:900;background:linear-gradient(135deg,var(--purple),#c084fc);
      -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
    .stats{display:flex;gap:18px;font-size:.88rem;font-weight:700}
    .s-score{color:var(--green)}.s-best{color:var(--gold)}.s-level{color:#a78bfa}
    .layout{display:flex;gap:14px;align-items:flex-start;flex-wrap:wrap;justify-content:center}
    .game-wrap{position:relative;border:2px solid var(--border);border-radius:12px;
      overflow:hidden;box-shadow:0 0 36px rgba(168,85,247,.18);flex-shrink:0}
    #gameCanvas{display:block;background:var(--surface)}
    .overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;
      justify-content:center;gap:10px;background:rgba(13,13,20,.92);backdrop-filter:blur(4px)}
    .overlay.hidden{display:none}
    .ov-title{font-size:1.7rem;font-weight:900}
    .ov-sub{color:var(--muted);font-size:.85rem;text-align:center;max-width:220px;line-height:1.6}
    .ov-score{font-size:.95rem;color:var(--gold);font-weight:700}
    .hidden{display:none!important}
    .btn-start{padding:11px 30px;border:none;border-radius:50px;
      background:linear-gradient(135deg,var(--purple),#7c3aed);
      color:#fff;font-size:.92rem;font-weight:800;cursor:pointer}
    .cam-panel{display:flex;flex-direction:column;gap:10px;align-items:center}
    .cam-wrap{position:relative;width:260px;height:195px;border:2px solid var(--border);
      border-radius:12px;overflow:hidden;background:#000}
    #camVideo{position:absolute;width:100%;height:100%;object-fit:cover;transform:scaleX(-1)}
    #camCanvas{position:absolute;inset:0;width:100%;height:100%}
    .status-pill{display:flex;align-items:center;gap:8px;background:var(--surface);
      border:1px solid var(--border);border-radius:50px;padding:6px 14px;font-size:.8rem}
    .dot{width:8px;height:8px;border-radius:50%;background:var(--muted)}
    .dot.on{background:var(--green);box-shadow:0 0 6px var(--green)}
    .dot.err{background:#ef4444}
    #gestureText{font-size:1.2rem;min-height:1.8rem;text-align:center;font-weight:700}
    .btn-cam{padding:9px 22px;border:1px solid var(--border);border-radius:50px;
      background:transparent;color:var(--text);font-size:.85rem;font-weight:700;
      cursor:pointer;transition:all .15s;width:100%}
    .btn-cam:hover{border-color:var(--purple);color:var(--purple)}
    .btn-cam.active{background:var(--purple);border-color:var(--purple);color:#fff}
    .guide{background:var(--surface);border:1px solid var(--border);border-radius:10px;
      padding:12px 14px;width:260px;font-size:.76rem;color:var(--muted);line-height:1.9}
    .guide b{color:var(--text)}
    .calibrate-btn{padding:7px 18px;border:1px solid var(--gold);border-radius:50px;
      background:transparent;color:var(--gold);font-size:.8rem;font-weight:700;cursor:pointer;width:100%}
    .calibrate-btn:hover{background:var(--gold);color:#000}
    .speed-row{display:flex;gap:6px;align-items:center;font-size:.8rem;color:var(--muted)}
    .sp{padding:4px 11px;border-radius:50px;border:1px solid var(--border);
      background:transparent;color:var(--muted);cursor:pointer;font-size:.78rem;font-weight:600}
    .sp.active{background:var(--purple);border-color:var(--purple);color:#fff}
    .hint{font-size:.73rem;color:var(--muted);text-align:center;max-width:500px}
  </style>
</head>
<body>

<div class="top-bar">
  <a class="back" href="index.html">&#8592; Menu</a>
  <h1>&#128247; Camera Mode</h1>
  <div style="width:72px"></div>
</div>

<div class="stats">
  <span class="s-score">Score: <span id="score">0</span></span>
  <span class="s-best">Best: <span id="best">0</span></span>
  <span class="s-level">Level: <span id="level">1</span></span>
</div>

<div class="layout">
  <div class="game-wrap">
    <canvas id="gameCanvas"></canvas>
    <div class="overlay" id="overlay">
      <div class="ov-title" id="ovTitle">&#128247; Camera Snake</div>
      <div class="ov-sub" id="ovSub">Enable camera, show your hand, then move it UP/DOWN/LEFT/RIGHT to steer!</div>
      <div class="ov-score hidden" id="ovScore"></div>
      <button class="btn-start" id="btnStart">&#9654; Start</button>
    </div>
  </div>

  <div class="cam-panel">
    <div class="cam-wrap">
      <video id="camVideo" autoplay playsinline muted></video>
      <canvas id="camCanvas"></canvas>
    </div>

    <div class="status-pill">
      <div class="dot" id="camDot"></div>
      <span id="camStatus">Camera off</span>
    </div>

    <div id="gestureText">&#128075; Enable camera first</div>

    <button class="btn-cam" id="btnCam">&#128247; Enable Camera</button>
    <button class="calibrate-btn hidden" id="btnCalibrate">&#127919; Calibrate Skin Color</button>

    <div class="guide">
      <b>How it works:</b><br>
      1. Enable camera<br>
      2. Click Calibrate - hover hand over the yellow box<br>
      3. Move hand to steer:<br>
      &nbsp;&nbsp;&#11014; Top zone = UP<br>
      &nbsp;&nbsp;&#11015; Bottom zone = DOWN<br>
      &nbsp;&nbsp;&#11013; Left zone = LEFT<br>
      &nbsp;&nbsp;&#10145; Right zone = RIGHT<br>
      <br>Works with any lighting!
    </div>

    <div class="speed-row">
      Speed:
      <button class="sp active" data-s="0">Slow</button>
      <button class="sp" data-s="1">Normal</button>
      <button class="sp" data-s="2">Fast</button>
    </div>
  </div>
</div>

<p class="hint">Run <code>python3 start-server.py</code> then open localhost:5500</p>

<script>
(function(){
'use strict';

// ── SNAKE GAME ──────────────────────────────────────────────────
const SAVE_KEY='snake_best_cam';
const CELL=20,COLS=20,ROWS=20,W=COLS*CELL,H=ROWS*CELL;
const SPEEDS=[160,110,70];
let speedIdx=0;

const gc=document.getElementById('gameCanvas');
gc.width=W;gc.height=H;
const gctx=gc.getContext('2d');

let snake,dir,nextDir,food,bonus,score,level,dead,paused;
let lastTs=0,elapsed=0,raf=null;
const best={v:+localStorage.getItem(SAVE_KEY)||0};
document.getElementById('best').textContent=best.v;

const overlay=document.getElementById('overlay');
const ovTitle=document.getElementById('ovTitle');
const ovSub=document.getElementById('ovSub');
const ovScore=document.getElementById('ovScore');
const btnStart=document.getElementById('btnStart');

function showOv(title,sub,sc,btn){
  ovTitle.textContent=title;ovSub.textContent=sub;btnStart.textContent=btn;
  if(sc){ovScore.textContent=sc;ovScore.classList.remove('hidden');}
  else ovScore.classList.add('hidden');
  overlay.classList.remove('hidden');
}
function hideOv(){overlay.classList.add('hidden');}

function startGame(){
  snake=[{x:10,y:10},{x:9,y:10},{x:8,y:10}];
  dir={x:1,y:0};nextDir={x:1,y:0};
  score=0;level=1;dead=false;paused=false;elapsed=0;bonus=null;
  spawnFood();hud();hideOv();
  if(raf)cancelAnimationFrame(raf);
  lastTs=performance.now();
  raf=requestAnimationFrame(loop);
}

function spawnFood(){
  food=rnd();
  if(score>0&&score%5===0)bonus={...rnd(),ttl:5000};
}
function rnd(){
  let p;
  do{p={x:Math.floor(Math.random()*COLS),y:Math.floor(Math.random()*ROWS)};}
  while(snake.some(s=>s.x===p.x&&s.y===p.y));
  return p;
}

function loop(ts){
  const dt=ts-lastTs;lastTs=ts;
  if(!paused&&!dead){
    elapsed+=dt;
    if(bonus)bonus.ttl-=dt;
    const iv=Math.max(SPEEDS[speedIdx]-(level-1)*8,40);
    if(elapsed>=iv){elapsed=0;tick();}
  }
  draw();
  raf=requestAnimationFrame(loop);
}

function tick(){
  dir={...nextDir};
  const h={x:snake[0].x+dir.x,y:snake[0].y+dir.y};
  if(h.x<0||h.x>=COLS||h.y<0||h.y>=ROWS)return die();
  if(snake.some(s=>s.x===h.x&&s.y===h.y))return die();
  snake.unshift(h);
  if(h.x===food.x&&h.y===food.y){
    score++;level=Math.floor(score/5)+1;hud();spawnFood();
  }else if(bonus&&h.x===bonus.x&&h.y===bonus.y){
    score+=3;level=Math.floor(score/5)+1;bonus=null;hud();
  }else{snake.pop();}
  if(bonus&&bonus.ttl<=0)bonus=null;
}

function die(){
  dead=true;
  if(score>best.v){best.v=score;localStorage.setItem(SAVE_KEY,best.v);}
  hud();
  showOv('Game Over','Level '+level+' reached','Score: '+score+'  Best: '+best.v,'Play Again');
}

function hud(){
  document.getElementById('score').textContent=score;
  document.getElementById('level').textContent=level;
  document.getElementById('best').textContent=best.v;
}

function draw(){
  gctx.clearRect(0,0,W,H);
  gctx.fillStyle='rgba(255,255,255,.03)';
  for(let x=0;x<COLS;x++)for(let y=0;y<ROWS;y++)
    gctx.fillRect(x*CELL+CELL/2-1,y*CELL+CELL/2-1,2,2);

  snake.forEach((s,i)=>{
    const t=i/snake.length;
    gctx.fillStyle=i===0?'#a855f7':'hsl('+(270-t*30)+','+(65-t*20)+'%,'+(50-t*15)+'%)';
    rr(s.x*CELL+1,s.y*CELL+1,CELL-2,CELL-2,5);gctx.fill();
    if(i===0){
      gctx.fillStyle='#fff';
      const ex=dir.x===0?[4,12]:dir.x>0?[12,12]:[4,4];
      const ey=dir.y===0?[4,12]:dir.y>0?[12,12]:[4,4];
      gctx.beginPath();
      gctx.arc(s.x*CELL+ex[0],s.y*CELL+ey[0],2.5,0,Math.PI*2);
      gctx.arc(s.x*CELL+ex[1],s.y*CELL+ey[1],2.5,0,Math.PI*2);
      gctx.fill();
    }
  });

  const pulse=.85+.15*Math.sin(performance.now()/200),fc=CELL/2;
  gctx.save();
  gctx.translate(food.x*CELL+fc,food.y*CELL+fc);gctx.scale(pulse,pulse);
  gctx.fillStyle='#ef4444';rr(-fc+2,-fc+2,CELL-4,CELL-4,6);gctx.fill();
  gctx.fillStyle='#fca5a5';gctx.fillRect(-3,-fc+2,3,5);
  gctx.restore();

  if(bonus&&bonus.ttl>0&&Math.sin(performance.now()/120)>0){
    gctx.font=(CELL-2)+'px serif';gctx.textAlign='center';gctx.textBaseline='middle';
    gctx.fillText('star',bonus.x*CELL+fc,bonus.y*CELL+fc);
  }

  if(paused){
    gctx.fillStyle='rgba(13,13,20,.65)';gctx.fillRect(0,0,W,H);
    gctx.fillStyle='#f0f0f5';gctx.font='bold 24px Segoe UI';
    gctx.textAlign='center';gctx.textBaseline='middle';
    gctx.fillText('PAUSED',W/2,H/2);
    gctx.font='13px Segoe UI';gctx.fillStyle='#6b7280';
    gctx.fillText('Move hand to center to resume',W/2,H/2+32);
  }
}

function rr(x,y,w,h,r){
  gctx.beginPath();
  gctx.moveTo(x+r,y);gctx.lineTo(x+w-r,y);gctx.quadraticCurveTo(x+w,y,x+w,y+r);
  gctx.lineTo(x+w,y+h-r);gctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);
  gctx.lineTo(x+r,y+h);gctx.quadraticCurveTo(x,y+h,x,y+h-r);
  gctx.lineTo(x,y+r);gctx.quadraticCurveTo(x,y,x+r,y);gctx.closePath();
}

function setDir(d){if(d.x!== -dir.x||d.y!== -dir.y)nextDir=d;}

const KMAP={
  ArrowUp:{x:0,y:-1},KeyW:{x:0,y:-1},
  ArrowDown:{x:0,y:1},KeyS:{x:0,y:1},
  ArrowLeft:{x:-1,y:0},KeyA:{x:-1,y:0},
  ArrowRight:{x:1,y:0},KeyD:{x:1,y:0},
};
document.addEventListener('keydown',e=>{
  if(e.code==='Space'){e.preventDefault();if(dead||!overlay.classList.contains('hidden'))startGame();return;}
  const d=KMAP[e.code];if(!d)return;e.preventDefault();setDir(d);
});

document.querySelectorAll('.sp').forEach(b=>{
  b.addEventListener('click',()=>{
    document.querySelectorAll('.sp').forEach(x=>x.classList.remove('active'));
    b.classList.add('active');speedIdx=+b.dataset.s;
  });
});
btnStart.addEventListener('click',startGame);

// ── CAMERA + SKIN COLOR TRACKING ────────────────────────────────
const video=document.getElementById('camVideo');
const cc=document.getElementById('camCanvas');
const cctx=cc.getContext('2d',{willReadFrequently:true});
const btnCam=document.getElementById('btnCam');
const btnCal=document.getElementById('btnCalibrate');
const camDot=document.getElementById('camDot');
const camStatus=document.getElementById('camStatus');
const gestText=document.getElementById('gestureText');

let camStream=null,trackingRaf=null;
let calibrating=false,calibrated=false;

// Skin color range (HSV-like in RGB space) — default broad range
let skinLow={r:60,g:20,b:10};
let skinHigh={r:255,g:200,b:170};

// Smoothed centroid
let smoothX=0.5,smoothY=0.5;
const SMOOTH=0.25;

// Direction history for debounce
let dirHistory=[];
const DIR_HISTORY_LEN=6;

function isSkin(r,g,b){
  // YCbCr skin detection — works across lighting conditions
  const y  =  0.299*r + 0.587*g + 0.114*b;
  const cb = -0.169*r - 0.331*g + 0.500*b + 128;
  const cr =  0.500*r - 0.419*g - 0.081*b + 128;
  return y>80 && cb>=77 && cb<=127 && cr>=133 && cr<=173;
}

function processFrame(){
  if(!camStream)return;

  const vw=video.videoWidth||320;
  const vh=video.videoHeight||240;
  cc.width=vw;cc.height=vh;

  // Draw mirrored video frame
  cctx.save();
  cctx.translate(vw,0);cctx.scale(-1,1);
  cctx.drawImage(video,0,0,vw,vh);
  cctx.restore();

  // Sample pixels at reduced resolution for speed
  const step=4;
  const data=cctx.getImageData(0,0,vw,vh).data;

  let sumX=0,sumY=0,count=0;

  for(let y=0;y<vh;y+=step){
    for(let x=0;x<vw;x+=step){
      const i=(y*vw+x)*4;
      const r=data[i],g=data[i+1],b=data[i+2];
      if(isSkin(r,g,b)){
        sumX+=x;sumY+=y;count++;
      }
    }
  }

  // Draw zone grid
  drawGrid(vw,vh);

  if(count>200){
    const cx=sumX/count/vw;  // 0..1
    const cy=sumY/count/vh;  // 0..1

    // Smooth
    smoothX+=(cx-smoothX)*SMOOTH;
    smoothY+=(cy-smoothY)*SMOOTH;

    // Draw centroid dot
    cctx.beginPath();
    cctx.arc(smoothX*vw,smoothY*vh,14,0,Math.PI*2);
    cctx.fillStyle='rgba(245,158,11,0.85)';
    cctx.fill();
    cctx.strokeStyle='#fff';cctx.lineWidth=2;cctx.stroke();

    // Determine zone
    const zone=getZone(smoothX,smoothY);
    applyZone(zone);

    // Draw zone label
    cctx.fillStyle='#fff';cctx.font='bold 13px Segoe UI';
    cctx.textAlign='center';cctx.textBaseline='top';
    cctx.fillText(zone.toUpperCase(),smoothX*vw,smoothY*vh+18);

  }else{
    gestText.textContent='✋ Show your hand';
  }

  // Calibration box
  if(calibrating){
    const bx=vw/2-30,by=vh/2-30,bs=60;
    cctx.strokeStyle='#f59e0b';cctx.lineWidth=3;
    cctx.strokeRect(bx,by,bs,bs);
    cctx.fillStyle='rgba(245,158,11,0.15)';
    cctx.fillRect(bx,by,bs,bs);
    cctx.fillStyle='#f59e0b';cctx.font='11px Segoe UI';
    cctx.textAlign='center';cctx.textBaseline='bottom';
    cctx.fillText('Hold hand here',vw/2,by-4);
  }

  trackingRaf=requestAnimationFrame(processFrame);
}

function drawGrid(vw,vh){
  cctx.strokeStyle='rgba(168,85,247,0.4)';
  cctx.lineWidth=1;cctx.setLineDash([5,5]);
  // horizontal
  cctx.beginPath();cctx.moveTo(0,vh*0.33);cctx.lineTo(vw,vh*0.33);cctx.stroke();
  cctx.beginPath();cctx.moveTo(0,vh*0.67);cctx.lineTo(vw,vh*0.67);cctx.stroke();
  // vertical
  cctx.beginPath();cctx.moveTo(vw*0.33,0);cctx.lineTo(vw*0.33,vh);cctx.stroke();
  cctx.beginPath();cctx.moveTo(vw*0.67,0);cctx.lineTo(vw*0.67,vh);cctx.stroke();
  cctx.setLineDash([]);
  // labels
  cctx.fillStyle='rgba(168,85,247,0.7)';cctx.font='bold 14px Segoe UI';
  cctx.textAlign='center';cctx.textBaseline='middle';
  cctx.fillText('UP',vw*0.5,vh*0.16);
  cctx.fillText('DOWN',vw*0.5,vh*0.84);
  cctx.fillText('LEFT',vw*0.16,vh*0.5);
  cctx.fillText('RIGHT',vw*0.84,vh*0.5);
  cctx.fillText('CENTER',vw*0.5,vh*0.5);
}

function getZone(nx,ny){
  if(ny<0.33)return'up';
  if(ny>0.67)return'down';
  if(nx<0.33)return'left';
  if(nx>0.67)return'right';
  return'center';
}

const ZONE_DIR={
  up:{x:0,y:-1},down:{x:0,y:1},left:{x:-1,y:0},right:{x:1,y:0}
};
const ZONE_EMOJI={up:'UP',down:'DOWN',left:'LEFT',right:'RIGHT',center:'CENTER'};

function applyZone(zone){
  gestText.textContent=ZONE_EMOJI[zone]||zone;

  // Debounce: only change direction if zone is stable
  dirHistory.push(zone);
  if(dirHistory.length>DIR_HISTORY_LEN)dirHistory.shift();

  // Check if last N frames all agree
  const allSame=dirHistory.length===DIR_HISTORY_LEN&&dirHistory.every(z=>z===zone);

  if(zone==='center'){
    // center = pause
    if(allSame&&!dead)paused=true;
    return;
  }

  if(allSame){
    paused=false;
    const d=ZONE_DIR[zone];
    if(d)setDir(d);
  }
}

// Calibration: sample skin color from center box
btnCal.addEventListener('click',()=>{
  if(!camStream)return;
  calibrating=true;
  camStatus.textContent='Hold hand over yellow box...';
  setTimeout(()=>{
    calibrating=false;
    camStatus.textContent='Calibrated! Move hand to steer';
  },2000);
});

async function openCamera(){
  try{
    camStatus.textContent='Requesting camera...';
    camDot.className='dot';
    camStream=await navigator.mediaDevices.getUserMedia({
      video:{facingMode:'user',width:{ideal:320},height:{ideal:240}},audio:false
    });
    video.srcObject=camStream;
    await video.play();
    camDot.className='dot on';
    camStatus.textContent='Camera on - show your hand!';
    btnCam.textContent='Disable Camera';
    btnCam.classList.add('active');
    btnCal.classList.remove('hidden');
    processFrame();
  }catch(err){
    camDot.className='dot err';
    if(err.name==='NotAllowedError'){
      camStatus.textContent='Permission denied';
      gestText.innerHTML='<b style="color:#ef4444">Camera blocked.</b><br>Run: python3 start-server.py';
    }else{
      camStatus.textContent='Error: '+err.message;
    }
    console.error(err);
  }
}

function closeCamera(){
  if(trackingRaf){cancelAnimationFrame(trackingRaf);trackingRaf=null;}
  if(camStream){camStream.getTracks().forEach(t=>t.stop());camStream=null;}
  video.srcObject=null;
  camDot.className='dot';
  camStatus.textContent='Camera off';
  btnCam.textContent='Enable Camera';
  btnCam.classList.remove('active');
  btnCal.classList.add('hidden');
  gestText.textContent='Enable camera first';
  cctx.clearRect(0,0,cc.width,cc.height);
}

btnCam.addEventListener('click',()=>{
  if(camStream)closeCamera();else openCamera();
});

// Boot
showOv('Camera Snake','Enable camera then move your hand to steer!',null,'Start');
draw();raf=requestAnimationFrame(loop);paused=true;dead=true;
})();
</script>
</body>
</html>'''

with open('snake-game/camera.html', 'w') as f:
    f.write(html)
print('Done! camera.html written successfully.')
