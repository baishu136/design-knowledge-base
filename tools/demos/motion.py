"""Standalone animation studies. All UI, sample data and fallback timings are local."""
MOTION = {}
BASE_CSS = """
.stage{grid-template-columns:minmax(0,1fr);overflow:clip}
.sample{width:min(100%,400px);padding:24px;border-radius:var(--round);background:var(--card);border:1px solid var(--line);box-shadow:var(--shadow)}
.sample h2{margin:4px 0 16px}.sample p{margin-block:8px}
#act{min-width:112px}
"""
START = """
const act=$('#act'),stage=$('.stage');
const animate=(node,frames,duration,easing='ease',delay=0)=>{
  node.getAnimations().forEach(a=>a.cancel());
  if(!motion.matches)return node.animate(frames,{duration,easing,delay,fill:'backwards'});
};
motion.addEventListener('change',()=>{if(motion.matches)document.getAnimations().forEach(a=>a.cancel())});
say('可开始体验');
"""
def demo(pid,slug,hint,diff,content,action,css,js,tools=''):
    controls='<div class="tools">'+tools+'<button class="action" id="act">'+action+'</button></div>'
    MOTION[pid+'.animation.'+slug]=(hint,'独立 Web 重写。'+diff+' 仅演示指定轨道，数据、图形和辅助操作均为本地示意。',
        '<div class="stage">'+content+'</div>'+controls,BASE_CSS+css,START+js)

DESK='cherry-studio'
PHONE='cherry-studio-app'
DECK='droiddeck'
M='mihon'
demo(DESK,'composer-dock','输入一段文字再点归位。可以反复触发，文本保持不变。',
    '复现尾部 220 ms 轨道，未实现主页面的实际布局交接。',
    '<div class="sample"><input type="text" aria-label="消息" placeholder="写下你的想法"><div class="row"><span class="tag">本地草稿</span><span>↵</span></div></div>',
    '输入框归位','.sample{transform-origin:center bottom}.sample input[type=text]{width:100%;border:0;padding:0;margin-bottom:20px}',"""
let count=0;act.onclick=()=>{animate($('.sample'),[{transform:'translateY(-18px) scale(.985)',opacity:.98},{transform:'none',opacity:1}],220,'cubic-bezier(.16,1,.3,1)');
say('归位 · '+(++count)+' 次')};
""")
demo(DESK,'heatmap-entry','重新播放用量方格的缩放和淡入。','格数、颜色和数据为示例值，统一启动，不推测额外错峰。',
    '<div class="sample"><small>过去十二周</small><h2>每日使用量</h2><div id="grid"></div></div>','重新入场',
    '#grid{display:grid;grid-template-columns:repeat(12,1fr);gap:4px}#grid i{border-radius:3px;aspect-ratio:1}',"""
for(let i=0;i<84;i++){
  const cell=document.createElement('i');cell.style.background=['#20242c','#143d2d','#1b6e4b','#26a870','#4ee29f'][(i*i+3*i+Math.floor(i/7))%5];$('#grid').append(cell);
}
let count=0;act.onclick=()=>{for(const c of all('#grid i'))animate(c,[{opacity:0,transform:'scale(.7)'},{opacity:1,transform:'scale(1)'}],520,'cubic-bezier(.22,1,.36,1)');say('已播放 · '+(++count)+' 次')};
""")
demo(DESK,'selector-shell','选择展开方向，点开浮层。再次点击或按 Esc 收起。','保留四侧入场、两层时序，变换原点按触发器位置近似。浏览器不模拟自动避让和缓存挂载。',
    '<div id="holder"><button id="trigger" aria-expanded="false">选择模型 ⌄</button><div id="pop" hidden><div class="sample"><button>轻量模式</button><button>深度模式</button></div></div></div>',
    '切换浮层',"""
#holder{position:relative;text-align:center}
#pop{position:absolute;width:152px;z-index:1}
.sample{width:100%;padding:6px}
.sample button{width:100%;justify-content:start;border:0}
#pop[data-side=bottom],#pop[data-side=top]{left:50%;translate:-50%}
#pop[data-side=bottom]{top:calc(100% + 8px)}#pop[data-side=top]{bottom:calc(100% + 8px)}
#pop[data-side=left],#pop[data-side=right]{top:50%;translate:0 -50%}
#pop[data-side=left]{right:calc(100% + 8px)}#pop[data-side=right]{left:calc(100% + 8px)}
@media(max-width:500px){#holder:has([data-side=left]){translate:24vw}#holder:has([data-side=right]){translate:-24vw}#pop{width:min(42vw,152px)}#pop button{padding-inline:3px}#trigger{padding-inline:5px}}
""","""
const trigger=$('#trigger'),panel=$('.sample'),pop=$('#pop'),side=$('#side');let on=false,stamp=0;
function flip(){
  const id=++stamp;on=!on;
  const [inset,origin]={top:['Y(.5rem)','bottom'],bottom:['Y(-.5rem)','top'],left:['X(.5rem)','right'],right:['X(-.5rem)','left']}[side.value];
  pop.dataset.side=side.value;panel.style.transformOrigin=origin;
  trigger.setAttribute('aria-expanded',on);pop.inert=!on;pop.hidden=false;
  const time=on?150:120;
  const fade=animate(pop,[{opacity:on?0:1},{opacity:on?1:0}],time,on?'ease-out':'ease-in');
  animate(panel,on?[{transform:'translate'+inset+' scale(.95)'},{transform:'none'}]:[{transform:'none'},{transform:'scale(.95)'}],time,on?'cubic-bezier(.16,1,.3,1)':'ease-in');
  if(!on){trigger.focus();const hide=()=>{if(stamp===id)pop.hidden=true};if(fade)fade.onfinish=hide;else hide()}
  say(on?'浮层打开 · '+side.value:'收起');
}
side.onchange=()=>{if(on){on=false;flip()}else pop.dataset.side=side.value};
act.onclick=trigger.onclick=flip;for(const b of all('.sample button'))b.onclick=()=>{trigger.textContent=b.textContent+' ⌄';flip()};
document.onkeydown=e=>{if(e.key==='Escape'&&on)flip()};
""",'<select aria-label="方向" id="side"><option value="bottom">向下</option><option value="top">向上</option><option value="left">向左</option><option value="right">向右</option></select>')
demo(DESK,'smooth-scroll','跳到另一端，途中反向点击或用滚轮打断。','保留逐帧目标采样与 50 帧时钟，示例增加滚轮和触摸取消。',
    '<div class="sample" id="log" tabindex="0" aria-label="笔记列表"></div>','切换定位',
    '#log{height:235px;overflow:auto;padding:10px}#log p{padding:8px 14px;background:var(--soft);border-radius:10px;color:var(--ink)}',"""
const log=$('#log');for(let i=1;i<=25;i++){const p=document.createElement('p');p.textContent='笔记 '+String(i).padStart(2,'0')+'  ·  '+['灵感','草稿','已整理'][i%3];log.append(p)}
let task=0,end=false;
act.onclick=()=>{
  end=!end;cancelAnimationFrame(task);let n=0;const from=log.scrollTop;say('定位中');
  function frame(){
    const dest=end?log.scrollHeight-log.clientHeight:0;
    if(++n>=50||motion.matches){log.scrollTop=dest;task=0;say(end?'已到末尾':'已到开头');return}
    log.scrollTop=from+(dest-from)*(1-2**(-10*n/50));task=requestAnimationFrame(frame);
  }
  frame();
};
for(const key of ['wheel','touchstart','pointerdown','keydown'])log.addEventListener(key,()=>{if(task){cancelAnimationFrame(task);task=0;say('已中断')}});
""")
PAUSE="""
let running=true;
act.onclick=()=>{running=!running;stage.classList.toggle('paused',!running);act.textContent=running?'暂停':'继续';say(running?'继续播放':'已暂停')};
say(motion.matches?'减少动态 · 静态显示':'循环播放');
"""
demo(DESK,'text-shimmer','暂停和继续文字流光，观察文字区域以外的背景。','保留渐变裁切和循环时间，颜色为示例值。',
    '<strong>正在整理你的笔记</strong>','暂停',"""
.stage strong{font-size:clamp(18px,4vw,30px);background:linear-gradient(100deg,#696f79 35%,#d9e1e8 50%,#696f79 65%) 200% 0/200% 100%;background-clip:text;color:transparent;animation:glint 3s linear infinite}
.paused strong{animation-play-state:paused}@keyframes glint{to{background-position:-200% 0}}""",PAUSE)

demo(PHONE,'effort-slider','拖动滑杆后释放，或点击下一档。左右键也能切换。','五档为示例。半档范围内按 smoothstep 磁吸。默认跨档提交，可勾选新版策略比较成功释放与取消。',
    '<section class="sample"><small>推理强度</small><h2 id="level">标准</h2><div id="rail"><i></i><input type="range" aria-label="推理强度" min="0" max="100" value="50"></div></section>',
    '下一档',"""
#rail{position:relative;height:40px;background:linear-gradient(#2e333f,#2e333f) center/100% 5px no-repeat}
#rail i{position:absolute;top:50%;left:50%;translate:-50% -50%;background:#10b981;border:3px solid #f4f6fa;width:24px;height:24px;box-shadow:0 2px 10px #0008;border-radius:50%}
#rail input[type=range]{width:100%;margin:0;height:100%;position:absolute;opacity:0}
#rail:focus-within{outline:2px solid var(--accent);outline-offset:3px}
""","""
const slider=$('#rail input'),dot=$('#rail i'),names=['极低','低','标准','高','极高'];
function set(x,snap){
  const stop=clamp(Math.round(x/25),0,4),dest=stop*25,dx=x-dest;
  const distance=Math.abs(dx)/25,t=1-2*distance,pull=distance<.001||distance>.5?0:t*t*(3-2*t);
  const y=snap?dest:x-dx*pull;
  if(snap||!$('#latest').checked)committed=stop;
  slider.value=snap?dest:x;slider.setAttribute('aria-valuetext',names[stop]);
  dot.style.transition=snap&&!motion.matches?'left 200ms cubic-bezier(.33333,1,.66667,1)':'none';
  dot.style.left=y+'%';$('#level').textContent=names[stop];say((snap?'吸附':'跟随')+' · '+names[stop]+' / 已提交 '+names[committed]);
}
let committed=2;
slider.oninput=()=>set(+slider.value,false);slider.onchange=()=>set(+slider.value,true);
slider.onpointercancel=()=>set($('#latest').checked?committed*25:+slider.value,true);
slider.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();set(+slider.value+(['ArrowRight','ArrowUp'].includes(e.key)?25:-25),true)}};
act.onclick=()=>set((+slider.value+25)%125,true);
""",'<label><input type="checkbox" id="latest">新版 · 松手提交</label>')

demo(PHONE,'foil-loader','暂停高光或切换深浅底色，比较 WebGL2 GLSL 实时渲染的珠光、光谱条纹与微闪点。',
    '升级为 WebGL2 GLSL ES 3.00 实时片元着色器重建光场（精确还原 normalize(1.0, 0.55)、5/30/260 高斯衰减、0.12 相位淡入与 0.985 闪点，无 GPU 时自动无缝回退 Canvas 2D），未运行原 Skia 引擎。暂停用于检查当前帧，减少动态时不绘制光层。',
    '<div id="foil" role="progressbar" aria-label="生成图像"><canvas width="416" height="416"></canvas><span id="foil-eng" class="foil-eng">WebGL2 GLSL</span></div>','暂停',"""
#foil{position:relative;width:min(248px,88%);aspect-ratio:1;border-radius:22px;overflow:hidden;background:#ededed;border:1px solid #ffffff26;box-shadow:0 20px 44px #0005}
html.is-card #foil{width:100%;height:100%;aspect-ratio:auto;border-radius:0;border:0;box-shadow:none}
#foil.dark{background:#18191e;border-color:#ffffff1f}
#foil canvas{display:block;width:100%;height:100%;object-fit:cover}
.foil-eng{position:absolute;right:10px;bottom:10px;padding:3px 8px;border-radius:999px;background:#090b10b8;color:#7dd3fc;border:1px solid #38bdf844;font:600 10.5px/1.2 Consolas,monospace;pointer-events:none}
""",PAUSE+"""
const canvas=$('#foil canvas'),N=416;
let time=0,last=0,job;
const gl=canvas.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:true});
let prog=null,uTime,uDark,uReduced;
if(gl){
  const vs=`#version 300 es
    in vec2 p;out vec2 vUv;
    void main(){vUv=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
  const fs=`#version 300 es
    precision highp float;
    in vec2 vUv;out vec4 fragColor;
    uniform float uTime,uDark,uReduced;
    vec3 spectrum(float x){return 0.5+0.5*cos(6.2831853*(x+vec3(0.0,0.33,0.67)));}
    float hash21(vec2 p){
      p=fract(p*vec2(123.34,456.21));
      p+=dot(p,p+45.32);
      return fract(p.x*p.y);
    }
    void main(){
      vec3 bg=uDark>0.5?vec3(0.11,0.115,0.135):vec3(0.93,0.933,0.942);
      if(uReduced>0.5){fragColor=vec4(bg,1.0);return;}
      vec2 uv=vec2(vUv.x,1.0-vUv.y)-0.5;
      vec2 axis=normalize(vec2(1.0,0.55));
      float along=dot(uv,vec2(-axis.y,axis.x));
      float across=dot(uv,axis)+0.06*along*along;
      float t=fract(uTime/2.4);
      float e=0.5*(t+smoothstep(0.0,1.0,t));
      float span=dot(vec2(0.5,0.5),axis)+0.35;
      float pos=span*(2.0*e-1.0);
      float gate=smoothstep(0.0,0.12,t)*smoothstep(0.0,0.12,1.0-t);
      float r=(across-pos)*(across-pos);
      float spot=exp(-2.5*pow(along+0.4*(e-0.5),2.0));
      float wash=gate*exp(-5.0*r);
      float band=gate*exp(-30.0*r);
      float core=gate*exp(-260.0*r);
      float drift=0.08*sin(6.2831853*t);
      vec3 baseSpec=spectrum(uv.x*0.45+uv.y*0.3+drift);
      vec3 lineSpec=spectrum(14.0*(0.9*uv.x-0.42*uv.y)+2.0*pos);
      float grain=smoothstep(0.985,1.0,hash21(floor(vUv*208.0)+0.5));
      float pearl=(uDark>0.5?0.14:0.22)*(0.4+0.6*wash);
      float line=(uDark>0.5?0.38:0.52)*band*(0.5+0.5*spot);
      float bright=clamp(core*(uDark>0.5?0.72:0.84)*(0.3+0.7*spot)+wash*(uDark>0.5?0.07:0.11)+0.75*grain*band,0.0,1.0);
      vec3 col=mix(bg,baseSpec,pearl);
      col=mix(col,lineSpec,line);
      col=mix(col,vec3(1.0),bright);
      fragColor=vec4(col,1.0);
    }`;
  const compile=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return gl.getShaderParameter(s,gl.COMPILE_STATUS)?s:null};
  const s1=compile(gl.VERTEX_SHADER,vs),s2=compile(gl.FRAGMENT_SHADER,fs);
  if(s1&&s2){
    prog=gl.createProgram();gl.attachShader(prog,s1);gl.attachShader(prog,s2);gl.linkProgram(prog);
    if(gl.getProgramParameter(prog,gl.LINK_STATUS)){
      const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);
      gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
      const loc=gl.getAttribLocation(prog,'p');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
      uTime=gl.getUniformLocation(prog,'uTime');uDark=gl.getUniformLocation(prog,'uDark');uReduced=gl.getUniformLocation(prog,'uReduced');
    }else prog=null;
  }
}
$('#foil-eng').textContent=prog?'WebGL2 GLSL':'Canvas 2D 回退';
/* Canvas 2D 回退管线（仅在无 WebGL2 环境启用） */
let ctx2d=null,buf2d=null,fields2d=null,spec2d=null;
if(!prog){
  canvas.width=canvas.height=208;ctx2d=canvas.getContext('2d');buf2d=ctx2d.createImageData(208,208);
  const M=208,smooth=v=>{const u=clamp(v,0,1);return u*u*(3-2*u)},la=1/Math.hypot(1,.55);
  fields2d=Array.from({length:5},()=>new Float32Array(M*M));
  const [ac,al,gr,ba,li]=fields2d;
  for(let i=0;i<M*M;i++){
    const x=(i%M+.5)/M-.5,y=(Math.floor(i/M)+.5)/M-.5;
    al[i]=(y-.55*x)*la;ac[i]=(x+.55*y)*la+.06*al[i]**2;ba[i]=x*.45+y*.3;li[i]=14*(.9*x-.42*y);
    gr[i]=smooth((((Math.imul(i+91,2654435761)>>>0)/4294967296)-.985)/.015);
  }
  spec2d=Array.from([0,.33,.67],ph=>Float32Array.from({length:2048},(_,i)=>127.5*(1+Math.cos(2*Math.PI*(i/2048+ph)))));
}
function draw(){
  const dark=$('#night').checked;
  if(prog){
    gl.viewport(0,0,N,N);gl.useProgram(prog);
    gl.uniform1f(uTime,time/1000);gl.uniform1f(uDark,dark?1:0);gl.uniform1f(uReduced,motion.matches?1:0);
    gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
    return;
  }
  if(motion.matches){ctx2d.clearRect(0,0,208,208);return}
  const M=208,smooth=v=>{const u=clamp(v,0,1);return u*u*(3-2*u)},la=1/Math.hypot(1,.55),span=la*.775+.35;
  const [ac,al,gr,ba,li]=fields2d;
  const t=time%2400/2400,e=(t+smooth(t))/2,pos=span*(2*e-1),gate=smooth(t/.12)*smooth((1-t)/.12);
  const bg=dark?30:237,drift=.08*Math.sin(2*Math.PI*t);
  for(let i=0;i<M*M;i++){
    const r=(ac[i]-pos)**2,spot=Math.exp(-2.5*(al[i]+.4*(e-.5))**2);
    const wash=gate*Math.exp(-5*r),band=gate*Math.exp(-30*r),core=gate*Math.exp(-260*r);
    const pearl=(dark?.14:.22)*(.4+.6*wash),line=(dark?.38:.52)*band*(.5+.5*spot);
    const bright=Math.min(1,core*(dark?.72:.84)*(.3+.7*spot)+wash*(dark?.07:.11)+.75*gr[i]*band);
    const a=Math.floor(2048*(ba[i]+drift))&2047,b=Math.floor(2048*(li[i]+2*pos))&2047;
    for(let j=0;j<3;j++){const p=bg+(spec2d[j][a]-bg)*pearl,f=p+(spec2d[j][b]-p)*line;buf2d.data[i*4+j]=f+(255-f)*bright}
    buf2d.data[i*4+3]=255;
  }
  ctx2d.putImageData(buf2d,0,0);
}
function frame(t){time=(time+clamp(t-last,0,64)*timeScale())%1200000;last=t;draw();job=requestAnimationFrame(frame)}
function restart(){cancelAnimationFrame(job);last=performance.now();draw();if(running&&!motion.matches&&!document.hidden)job=requestAnimationFrame(frame)}
$('#night').onchange=e=>{$('#foil').classList.toggle('dark',e.target.checked);draw()};
$('#night').checked=true;$('#foil').classList.add('dark');
act.addEventListener('click',restart);motion.addEventListener('change',restart);document.addEventListener('visibilitychange',restart);restart();
""",'<label><input type="checkbox" id="night" checked>深色底</label>')

demo(PHONE,'image-zoom','双击指定位置放大或复位。双指捏合调整倍率，放大后可拖动。','基线未指定时长，浏览器选用 240 ms。松开双指后按最终倍率限制平移，避免越界。演示使用本地高清实拍山景图（assets/demo-images/mountain-sunset.jpg），未模拟分页手势竞争及解码。',
    '<div id="picture" role="img" aria-label="落日雪山摄影"><img src="../../../../../assets/demo-images/mountain-sunset.jpg" alt="落日雪山" draggable="false"></div>','切换缩放',"""
#picture{touch-action:none;user-select:none;width:min(100%,360px);aspect-ratio:1.5;overflow:hidden;border-radius:18px;cursor:zoom-in;border:1px solid #ffffff1c;background:#111318}
html.is-card #picture{width:100%;height:100%;aspect-ratio:auto;border-radius:0;border:0}
#picture img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .24s;user-select:none;-webkit-user-drag:none}""","""
const box=$('#picture'),photo=box.firstElementChild,points=new Map();
let scale=1,x=0,y=0,anchor,base,distance;
function renderZoom(immediate){
  const dx=box.clientWidth*(scale-1)/2,dy=box.clientHeight*(scale-1)/2;
  x=clamp(x,-dx,dx);y=clamp(y,-dy,dy);
  photo.style.transitionDuration=ms(immediate?0:240)+'ms';
  photo.style.transform='translate('+x+'px,'+y+'px) scale('+scale+')';
  box.style.cursor=scale>1?'grab':'zoom-in';
  say((scale>1?'已放大':'已复位')+' · '+Number(scale.toFixed(2))+' 倍');
}
function flip(e){
  const r=box.getBoundingClientRect();scale=scale>1?1:2.5;
  x=e?(r.width/2+r.left-e.clientX)*(scale-1):0;y=e?(r.height/2+r.top-e.clientY)*(scale-1):0;
  renderZoom(false);
}
function span(){const [a,b]=points.values();return Math.max(1,Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY))}
function snapshot(){
  base=scale;if(points.size>1)distance=span();else anchor=points.values().next().value;
}
box.onpointerdown=e=>{if(points.size>=2)return;box.setPointerCapture(e.pointerId);points.set(e.pointerId,e);snapshot()};
box.onpointermove=e=>{
  if(!points.has(e.pointerId))return;
  points.set(e.pointerId,e);
  if(points.size===2)scale=Math.max(1,base*span()/distance);
  else{x+=e.clientX-anchor.clientX;y+=e.clientY-anchor.clientY;anchor=e}
  renderZoom(true);
};
box.onpointerup=box.onpointercancel=box.onlostpointercapture=e=>{
  if(!points.delete(e.pointerId))return;scale=clamp(scale,1,4);renderZoom(false);snapshot();
};
act.onclick=()=>flip();box.ondblclick=flip;
""")
demo(PHONE,'rotating-text','切换短语，反向播放比较进入和离开轨道。','按质量 1、刚度 248、阻尼 31.5 取双实根解，采样 600 ms 为示例窗口。保留淡入延迟和淡出。',
    '<div class="sample"><small>今天想做什么？</small><div id="phrase"><b>整理笔记</b></div></div>','下一句',
    '#phrase{position:relative;height:46px;font-size:24px}#phrase b{position:absolute;left:0;top:4px}',"""
const words=['整理笔记','写个提纲','翻译一段话'],phrase=$('#phrase');let i=0;
act.onclick=()=>{
  const d=$('#reverse').checked?-1:1;i=(i+d+3)%3;
  const old=phrase.lastElementChild;phrase.replaceChildren(old);
  const n=document.createElement('b');n.textContent=words[i];phrase.append(n);
  const curve='cubic-bezier(.22,1,.36,1)';
  if(!motion.matches){
    for(const [node,enter] of [[n,true],[old,false]]){
      const frames=Array.from({length:37},(_,k)=>{const t=k/60,v=32*Math.exp(-15.5*t)-31*Math.exp(-16*t);return {transform:'translateY('+(v-(enter?0:1))*8*d+'px)'}});
      node.animate(frames,600);node.animate([{opacity:enter?0:1},{opacity:enter?1:0}],{duration:enter?200:120,delay:enter?60:0,easing:curve,fill:'both'});
    }
    setTimeout(()=>old.remove(),125);
  }else old.remove();
  say('短语 · '+words[i]);
};
""",'<label><input type="checkbox" id="reverse">反向</label>')

demo(M,'button-elevation','悬停、按住或用 Tab 聚焦，观察阴影变化。','用阴影近似 elevation。端点与进入曲线为示例值，无拖动交互。',
    '<div class="sample" style="text-align:center"><button id="book">加入书架</button></div>','切换悬浮状态',
    '#book{border-radius:99px;padding:12px 26px;border:none;background:var(--wash);color:var(--accent)}',"""
const b=$('#book');let raised=false;
function elevate(px,n,label){b.style.transition='box-shadow '+n+'ms '+(px?'ease-out':'cubic-bezier(.4,0,.6,1)');b.style.boxShadow='0 '+px+'px '+px*2+'px #11194240';say(label)}
b.onpointerenter=()=>elevate(5,120,'悬停');b.onpointerleave=()=>elevate(0,120,'离开');
b.onfocus=()=>elevate(4,120,'聚焦');b.onblur=()=>elevate(0,150,'失焦');
b.onpointerdown=()=>elevate(1,120,'按下');b.onpointerup=b.onpointercancel=()=>elevate(0,150,'释放');
act.onclick=()=>{raised=!raised;elevate(raised?5:0,120,raised?'悬停':'离开')};
""")
demo(M,'fast-scroller','滚动章节，拖动右侧滑块，停下两秒观察淡出。','滑块位置逐次更新，显隐通知按 100 ms 窗口合并。淡出时长 250 ms 为示意。',
    '<section class="sample"><div id="chapters" tabindex="0" aria-label="章节"></div><button id="thumb" aria-label="快速滚动"></button></section>','跳到下一段',
    '.sample{position:relative;padding:0;overflow:hidden}#chapters{height:248px;overflow:auto;scrollbar-width:none}#chapters p{padding:12px 24px;margin:0;border-bottom:1px solid var(--line)}#thumb{position:absolute;top:0;right:3px;width:12px;height:48px;border-radius:6px;background:var(--accent);border:0;padding:0;transition:opacity .25s}#thumb:focus-visible{opacity:1!important}',"""
const view=$('#chapters'),thumb=$('#thumb');let timer,down=false,start,base;
for(let i=1;i<41;i++){const p=document.createElement('p');p.textContent='第 '+i+' 话';view.append(p)}
const limit=()=>view.scrollHeight-view.clientHeight;
function sync(){
  thumb.style.top=200*view.scrollTop/limit()+'px';
  say('当前位置 · '+Math.round(100*view.scrollTop/limit())+'%');
  if(down){clearTimeout(timer);reveal();return}
  if(!pending)pending=setTimeout(()=>{pending=0;reveal()},100);
}
let pending=0;
function reveal(){
  clearTimeout(timer);thumb.style.transitionDuration='0s';thumb.style.opacity=1;
  if(!down)timer=setTimeout(()=>{thumb.style.transitionDuration=ms(250)+'ms';thumb.style.opacity=0},2000);
}
drag(thumb,e=>{down=true;base=view.scrollTop;start=e.clientY;sync()},e=>view.scrollTop=base+(e.clientY-start)/200*limit(),()=>{down=false;sync()});
view.onscroll=sync;act.onclick=()=>view.scrollTop=view.scrollTop>=limit()-1?0:view.scrollTop+350;
thumb.onkeydown=e=>{if(['ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();view.scrollTop+=e.key==='ArrowDown'?100:-100}};sync();
""")
demo(M,'reader-bars','点按阅读区或下方按钮隐藏工具栏，再次点按恢复。','可切换横向与左右侧章节栏。默认缓动由浏览器近似，使用本地漫画风插画作为阅读页示意，未模拟系统栏。',
    '<button id="reader"><img class="rd-bg" src="../../../../../assets/demo-images/coastal-train.jpg" alt="" draggable="false"><span>第 07 话</span><i>山间来信</i><em>12 │ 32</em><span>←　 12 / 32　 →</span></button>','切换工具栏',"""
#reader{position:relative;background:#101218;width:min(100%,342px);height:290px;flex-flow:column;overflow:hidden;justify-content:space-between;padding:0;border:1px solid #ffffff1c}
#reader .rd-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none;opacity:.88}
#reader em{position:absolute;z-index:2;top:26%;height:48%;padding:12px;background:#0e1015e8;color:#f3f6fc;writing-mode:vertical-rl;border-radius:14px;font-style:normal;display:none;transition:transform .2s,opacity .15s;backdrop-filter:blur(8px)}
#reader[data-dir=left] em{display:block;left:0}#reader[data-dir=right] em{display:block;right:0}
#reader.hide em{opacity:0;transform:translateX(-100%)}#reader.hide[data-dir=right] em{transform:translateX(100%)}
#reader span{position:relative;z-index:2;width:100%;background:#0e1015e0;color:#f3f6fc;padding:12px 14px;transition:transform .2s,opacity .15s;backdrop-filter:blur(8px)}
#reader i{position:relative;z-index:1;font:700 22px serif;letter-spacing:.1em;color:#fff;text-shadow:0 2px 12px #000b}#reader.hide span{opacity:0;transform:translateY(-100%)}#reader.hide span:last-child{transform:translateY(100%)}""","""
$('#axis').onchange=e=>{
  $('#reader').dataset.dir=e.target.value;$('#reader span:last-child').textContent=e.target.value==='bottom'?'←　 12 / 32　 →':'目录　　　　设置';
};
act.onclick=$('#reader').onclick=()=>say($('#reader').classList.toggle('hide')?'沉浸阅读':'工具栏已恢复');
""",'<select id="axis" aria-label="章节条方向"><option value="bottom">横向</option><option value="left">左侧</option><option value="right">右侧</option></select>')
demo(M,'shared-axis-navigation','进入下一页，再返回。比较同一水平轴上的运动方向。','方向性示意。24 px、260 ms 和缓动均为演示值，依赖默认值尚未追溯。',
    '<div class="sample"><small>我的书库</small><h2>最近阅读</h2><p>山间来信　→</p></div>','进入章节',
    '.stage{position:relative}',"""
let inside=false;
act.onclick=()=>{
  const panel=$('.sample'),d=inside?-1:1;inside=!inside;
  const old=panel.cloneNode(true);old.style.position='absolute';stage.append(old);
  panel.querySelector('h2').textContent=inside?'山间来信':'最近阅读';panel.querySelector('p').textContent=inside?'第 07 话　·　12 / 32':'山间来信　→';
  animate(panel,[{opacity:0,transform:'translateX('+d*24+'px)'},{opacity:1,transform:'none'}],260);
  const a=animate(old,[{opacity:1},{opacity:0,transform:'translateX('+-d*24+'px)'}],260);
  if(a)a.onfinish=a.oncancel=()=>old.remove();else old.remove();
  act.textContent=inside?'返回':'进入章节';say(inside?'前进':'返回书库');
};
""")

demo(DECK,'chip-glide','点选不同标签，或快速切换方向。观察背景的两侧如何追赶。','基于双边弹簧参数的水平模拟，略去收捏和纵向切换。该动画单独演示，不归入 TabStrip。',
    '<div id="chips"><i></i><button>最近</button><button>收藏</button><button>全部</button></div>','下一项',"""
#chips{display:flex;position:relative;gap:6px;max-width:100%}#chips i{position:absolute;inset:0 auto;border:1px solid #52b5ffb3;background:#52b5ff29;border-radius:40px}#chips button,#chips button:hover{background:transparent;border:none;position:relative}#chips button[aria-pressed=true]{color:#8aceff}
""","""
const list=all('#chips button'),pad=$('#chips i');let active=0,task;
const edges=[{x:0,v:0},{x:0,v:0}];
function choose(i,init=false){
  const forward=i>active;active=i;cancelAnimationFrame(task);
  const start=performance.now(),b=list[i],goal=[b.offsetLeft,b.offsetLeft+b.offsetWidth];
  list.forEach((b,j)=>b.setAttribute('aria-pressed',j===i));say('选中 · '+b.textContent);
  let last=start;
  function frame(now){
    let dt=clamp((now-last)/1000,0,.064);last=now;
    const n=Math.ceil(dt*240)||1,h=dt/n;let moving=false;
    edges.forEach((e,j)=>{
      const lead=forward===!!j,k=lead?700:360,c=2*Math.sqrt(k)*(lead ? .62 : .78);
      if(init||motion.matches){e.x=goal[j];e.v=0;return}
      if(!lead&&now-start<40){moving=true;return}
      for(let t=0;t<n;t++){e.v+=h*((goal[j]-e.x)*k-c*e.v);e.x+=e.v*h}
      if(Math.abs(e.x-goal[j])>.05||Math.abs(e.v)>.5)moving=true;else{e.x=goal[j];e.v=0}
    });
    pad.style.left=edges[0].x+'px';pad.style.width=Math.max(1,edges[1].x-edges[0].x)+'px';
    if(moving)task=requestAnimationFrame(frame);
  }
  frame(start);
}
list.forEach((b,i)=>b.onclick=()=>choose(i));act.onclick=()=>choose((active+1)%3);
window.onresize=()=>choose(active,true);choose(0,true);
""")
demo(DECK,'inner-gamer','拖动速度滑杆或暂停主题色变化，观察 3° 量化步进与 60° 伴生渐变在 WebGL2 流光表面的同步响应。','升级为 WebGL2 GLSL 动态 HSV 表面着色器（同步 CSS 渐变降级），严格保持 3° 量化步进与 +60° 伴生色对，未加入调色板对比度修正。',
    '<div class="sample"><div class="row"><div><small>动态主题 · 3° 量化</small><h2>浮光</h2></div><code id="ig-read" class="ig-read">H 000° / 060°</code></div><div id="swatch"><canvas id="ig-gl" width="380" height="140" aria-hidden="true"></canvas></div></div>','暂停',
    """
    #swatch{position:relative;height:132px;border-radius:14px;overflow:hidden;border:1px solid #ffffff1c;box-shadow:0 12px 30px #0005}
    #ig-gl{position:absolute;inset:0;width:100%;height:100%;display:block}
    .sample h2{color:var(--tone);margin:4px 0 12px}
    .ig-read{font:600 11.5px/1 Consolas,monospace;padding:5px 8px;border-radius:7px;background:#1d212a;color:#dce5f5;border:1px solid #303642}
    """,PAUSE+"""
let hue=0,task,last;
const igCv=$('#ig-gl'),gl=igCv.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:true});
let prog=null,uHue,uTime;
if(gl){
  const vs=`#version 300 es
    in vec2 p;out vec2 vUv;void main(){vUv=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
  const fs=`#version 300 es
    precision highp float;in vec2 vUv;out vec4 fragColor;
    uniform float uHue,uTime;
    vec3 hsv2rgb(vec3 c){
      vec4 K=vec4(1.,2./3.,1./3.,3.);
      vec3 p=abs(fract(c.xxx+K.xyz)*6.-K.www);
      return c.z*mix(K.xxx,clamp(p-K.xxx,0.,1.),c.y);
    }
    void main(){
      float h1=fract(uHue/360.0),h2=fract((uHue+60.0)/360.0);
      vec3 c1=hsv2rgb(vec3(h1,0.9,1.0));
      vec3 c2=hsv2rgb(vec3(h2,0.9,1.0));
      float wave=0.5+0.5*sin(vUv.x*3.4-vUv.y*2.1+uTime*1.3);
      float diag=clamp(vUv.x*0.78+vUv.y*0.32+0.14*(wave-0.5),0.0,1.0);
      vec3 col=mix(c1,c2,smoothstep(0.05,0.95,diag));
      float sheen=exp(-18.0*pow((vUv.x*0.7+vUv.y*0.5)-(0.35+0.3*sin(uTime*.9)),2.0))*0.28;
      col=mix(col,vec3(1.0),sheen);
      fragColor=vec4(col,1.0);
    }`;
  const compile=(t,s)=>{const sh=gl.createShader(t);gl.shaderSource(sh,s);gl.compileShader(sh);return gl.getShaderParameter(sh,gl.COMPILE_STATUS)?sh:null};
  const s1=compile(gl.VERTEX_SHADER,vs),s2=compile(gl.FRAGMENT_SHADER,fs);
  if(s1&&s2){
    prog=gl.createProgram();gl.attachShader(prog,s1);gl.attachShader(prog,s2);gl.linkProgram(prog);
    if(gl.getProgramParameter(prog,gl.LINK_STATUS)){
      const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
      const l=gl.getAttribLocation(prog,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
      uHue=gl.getUniformLocation(prog,'uHue');uTime=gl.getUniformLocation(prog,'uTime');
    }else prog=null;
  }
}
if(!prog)igCv.hidden=true;
function paint(now=0){
  const h=Math.floor(hue/3)*3,h2=(h+60)%360;
  function hsv(angle){
    const channel=n=>{const k=(n+angle/60)%6;return Math.round(255*(1-.9*clamp(Math.min(k,4-k),0,1)))};
    return 'rgb('+[5,3,1].map(channel).join(',')+')';
  }
  $('.sample').style.setProperty('--tone',hsv(h));
  $('#swatch').style.background='linear-gradient(115deg,'+hsv(h)+','+hsv(h2)+')';
  $('#ig-read').textContent='H '+String(h).padStart(3,'0')+'° / '+String(h2).padStart(3,'0')+'°';
  if(prog){
    gl.viewport(0,0,igCv.width,igCv.height);gl.useProgram(prog);
    gl.uniform1f(uHue,h);gl.uniform1f(uTime,now/1000);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  }
}
function frame(now){hue=(hue+(now-last)*360*Number($('#speed').value)*timeScale()/30000)%360;last=now;paint(now);task=requestAnimationFrame(frame)}
function resume(){cancelAnimationFrame(task);last=performance.now();if(running&&!motion.matches&&!document.hidden)task=requestAnimationFrame(frame)}
$('#speed').oninput=()=>say('速度 · '+$('#speed').value);act.addEventListener('click',resume);motion.onchange=resume;document.onvisibilitychange=resume;paint(0);resume();
""",'<label>速度<input type="range" min="1" max="10" value="3" id="speed"></label>')
demo(DECK,'logo-throbber','暂停或继续旋转，观察转动、弯折和中心点的相位。','采用独立绘制的弧线与圆点示意时间分段，未使用上游 Logo 轮廓或品牌素材。',
    '<div id="orbit"><i></i><b></b><i></i></div>','暂停',"""
#orbit{width:140px;height:140px;display:flex;align-items:center;justify-content:space-between;animation:turn 1.9s linear infinite}
#orbit i{border:10px solid #73caff;width:38px;height:94px;border-radius:50px 0 0 50px;border-right:0}
#orbit i:last-child{rotate:180deg;border-color:#74ead5}#orbit i:first-child{animation:bend 1.9s linear infinite}
#orbit b{width:36px;height:36px;border-radius:50%;background:white;animation:ball 1.9s linear infinite}
@keyframes bend{0%,10%,90%,100%{transform:scaleX(1);animation-timing-function:cubic-bezier(.5,0,.3,1)}24%,76%{transform:scaleX(.52) skewY(18deg);animation-timing-function:cubic-bezier(.5,0,.3,1)}}
@keyframes turn{0%,16%{transform:rotate(0);animation-timing-function:cubic-bezier(.65,0,.35,1)}84%,100%{transform:rotate(360deg)}}
@keyframes ball{0%,12%,88%,100%{scale:1}30%,70%{scale:.8}}
.paused #orbit,.paused #orbit *{animation-play-state:paused}
""",PAUSE)
demo(DECK,'session-activity','切换进入和退出，观察整屏的垂直交接。','只模拟父容器内的画面，网页曲线近似系统插值器，未创建 Android Activity。',
    '<section class="sample"><h2>游戏库</h2><p>上次游玩　昨天</p><div id="session">会话已连接</div></section>','进入会话',"""
.sample{position:relative;overflow:hidden;height:235px}#session{position:absolute;inset:0;background:linear-gradient(136deg,#1a477e,#102630);display:grid;place-items:center;transform:translateY(100%);opacity:.6;transition:transform 320ms cubic-bezier(.55,0,1,.45),opacity 320ms}
#session.active{transform:none;opacity:1;transition:transform 380ms cubic-bezier(0,.55,.45,1),opacity 380ms}
""","""
act.onclick=()=>{const on=$('#session').classList.toggle('active');act.textContent=on?'退出会话':'进入会话';say(on?'已进入':'已退出')};
""")
demo(DECK,'launch-flood','从按钮位置展开到整个模拟屏。四边首次覆盖后显示完成，重置可再次体验。',
    '四边根据距离分别延时，以解析弹簧重建扩张。按平均进度计算背景、圆角与渐变合并。色值为示例，首次覆盖后隐藏越界部分。不启动任何应用。',
    '<div id="scene"><article><small>本地游戏库</small><h2>星际远航</h2><button id="launch">开始体验</button></article><div id="flood"></div></div>',
    '播放交接',"""
#scene{position:relative;overflow:hidden;border-radius:18px;width:min(100%,440px);height:248px;background:linear-gradient(to top,#080d18d8,#080d1838),url("../../../../../assets/demo-images/ocean-arch.jpg") center/cover;border:1px solid #ffffff1c}
#scene article{position:absolute;inset:0;padding:28px;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start;gap:10px;color:#fff}
#launch,#flood{background:linear-gradient(115deg,#42cbb8,#52b5ff);color:#06151c;font-weight:650;border:0}
#flood{position:absolute;display:grid;place-items:center;pointer-events:none;overflow:hidden;white-space:nowrap}
""","""
const box=$('#scene'),start=$('#launch'),fill=$('#flood');
let job,epoch=0;
act.onclick=start.onclick=()=>{
  const id=++epoch;cancelAnimationFrame(job);start.disabled=true;start.style.visibility='hidden';act.disabled=true;
  const travel=[start.offsetLeft,start.offsetTop,box.clientWidth-start.offsetLeft-start.offsetWidth,box.clientHeight-start.offsetTop-start.offsetHeight];
  const t0=performance.now(),far=Math.max(...travel),hit=travel.map(()=>false);
  const W=box.clientWidth,H=box.clientHeight;
  fill.textContent='';say('交接中');
  function frame(now){
    if(id!==epoch)return;
    const progress=travel.map((d,i)=>{
      const ratio=d/Math.max(1,far),w=Math.sqrt(110+80*ratio),t=Math.max(0,(now-t0-Math.trunc(180*(1-ratio)))/1000);
      const a=.48*w,b=Math.sqrt(w*w-a*a),value=1-Math.exp(-a*t)*(Math.cos(b*t)+a/b*Math.sin(b*t));
      if(value>=1||motion.matches)hit[i]=true;
      return hit[i]?Math.max(1,value):value;
    });
    const mean=progress.reduce((a,v)=>a+clamp(v,0,1),0)/4,k=1-.04*mean;
    $('article').style.transform='scale('+k+')';
    const [left,top,right,bottom]=progress.map((v,i)=>((i%2?H:W)*(1-k)/2+k*travel[i])*(1-v));
    const arc=Math.sin(Math.PI*mean),mix=Math.min(mean*2,1)*100;
    fill.style.inset=[top,right,bottom,left].map(n=>n+'px').join(' ');
    fill.style.borderRadius=12*(1-mean)*(1-arc)+Math.min(W-left-right,H-top-bottom)*.42*arc+'px';
    const color=c=>'color-mix(in srgb,#52b5ff '+mix+'%,'+c+')';
    fill.style.background='linear-gradient(115deg,'+color('#42cbb8')+','+color('#52b5ff')+')';
    if(!hit.every(Boolean)){job=requestAnimationFrame(frame);return}
    fill.style.inset='0';fill.style.borderRadius='0';fill.textContent='已覆盖';say('四边已触达 · 仅模拟');act.disabled=false;act.textContent='重新播放';
  }
  frame(t0);
};
""")

from .review import register
register(demo,PHONE,M,DESK,DECK)
from . import motion_new
motion_new.register(demo)
from . import motion_expand_a, motion_expand_b, motion_uiverse_deep
motion_expand_a.register(demo)
motion_expand_b.register(demo)
motion_uiverse_deep.register(demo)
