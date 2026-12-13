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
  const cell=document.createElement('i');cell.style.background=['#edf2ef','#c7e9d5','#75ca98','#35976e','#196245'][(i*i+3*i+Math.floor(i/7))%5];$('#grid').append(cell);
}
let count=0;act.onclick=()=>{for(const c of all('#grid i'))animate(c,[{opacity:0,transform:'scale(.7)'},{opacity:1,transform:'scale(1)'}],520,'cubic-bezier(.22,1,.36,1)');say('已播放 · '+(++count)+' 次')};
""")
demo(DESK,'selector-shell','选择展开方向，点开浮层。再次点击或按 Esc 收起。','只演示上下两个方向，浏览器焦点与卸载由示例管理。',
    '<div id="holder"><button id="trigger" aria-expanded="false">选择模型 ⌄</button><div class="sample" hidden><button>轻量模式</button><button>深度模式</button></div></div>',
    '切换浮层','#holder{position:relative;text-align:center}.sample{position:absolute;width:170px;left:50%;translate:-50%;padding:6px}.sample button{width:100%;justify-content:start;border:0}',"""
const trigger=$('#trigger'),panel=$('.sample'),side=$('#side');let on=false,stamp=0;
function flip(){
  const id=++stamp;on=!on;const below=side.value==='bottom';
  trigger.setAttribute('aria-expanded',on);panel.inert=!on;panel.hidden=false;panel.style[below?'bottom':'top']='auto';panel.style[below?'top':'bottom']='calc(100% + 8px)';
  const a=animate(panel,on?[{opacity:0,transform:'translateY('+(below?'-.5':'.5')+'rem) scale(.95)'},{opacity:1,transform:'none'}]:[{opacity:1},{opacity:0,transform:'scale(.95)'}],on?150:120,on?'cubic-bezier(.16,1,.3,1)':'ease-in');
  if(!on){trigger.focus();const hide=()=>{if(stamp===id)panel.hidden=true};if(a)a.onfinish=hide;else hide()}
  say(on?'浮层打开 · '+side.value:'收起');
}
act.onclick=trigger.onclick=flip;for(const b of all('.sample button'))b.onclick=()=>{trigger.textContent=b.textContent+' ⌄';flip()};
document.onkeydown=e=>{if(e.key==='Escape'&&on)flip()};
""",'<select aria-label="方向" id="side"><option value="bottom">向下</option><option value="top">向上</option></select>')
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

demo(PHONE,'effort-slider','拖动滑杆后释放，或点击下一档。左右键也能切换。','五档与磁吸权重为示意，释放曲线按三次缓出重写。',
    '<section class="sample"><small>推理强度</small><h2 id="level">标准</h2><div id="rail"><i></i><input type="range" aria-label="推理强度" min="0" max="100" value="50"></div></section>',
    '下一档',"""
#rail{position:relative;height:40px;background:linear-gradient(#e0e4e2,#e0e4e2) center/100% 5px no-repeat}
#rail i{position:absolute;top:50%;left:50%;translate:-50% -50%;background:#16845d;border:3px solid white;width:24px;height:24px;box-shadow:0 2px 5px #0003;border-radius:50%}
#rail input[type=range]{width:100%;margin:0;height:100%;position:absolute;opacity:0}
#rail:focus-within{outline:2px solid var(--accent);outline-offset:3px}
""","""
const slider=$('#rail input'),dot=$('#rail i'),names=['极低','低','标准','高','极高'];
function set(x,snap){
  const stop=clamp(Math.round(x/25),0,4),dest=stop*25,dx=x-dest;
  const y=snap||motion.matches?dest:x-dx*(1-Math.abs(dx)/12.5);
  slider.value=snap?dest:x;slider.setAttribute('aria-valuetext',names[stop]);
  dot.style.transition=snap?'left 200ms cubic-bezier(.33333,1,.66667,1)':'none';
  dot.style.left=y+'%';$('#level').textContent=names[stop];say((snap?'吸附':'跟随')+' · '+names[stop]);
}
slider.oninput=()=>set(+slider.value,false);slider.onchange=slider.onpointercancel=()=>set(+slider.value,true);
slider.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();set(+slider.value+(['ArrowRight','ArrowUp'].includes(e.key)?25:-25),true)}};
act.onclick=()=>set((+slider.value+25)%125,true);
""")
demo(PHONE,'foil-loader','暂停或继续珠光扫过，观察高光的位置。','用 CSS 细纹和渐变近似 Shader，不包含 Skia 噪声、纹理和设备负载。保留周期和 delta 上限。',
    '<div id="foil"><i></i></div>','暂停',"""
#foil{width:min(208px,86%);aspect-ratio:1;border-radius:22%;position:relative;overflow:hidden;background:repeating-linear-gradient(130deg,#ffffff36 0 1px,transparent 1px 4px),conic-gradient(from 140deg,#afd4ed,#ffdab6,#fad0fa,#bfedff,#c9f6d9,#afd4ed);box-shadow:0 14px 28px #32405b24}
#foil i{position:absolute;inset:0;background:linear-gradient(116deg,transparent 22%,#fff9 44%,white 49%,#ffffff9c 56%,transparent 78%)}""",PAUSE+"""
let time=0,last=0,job;
function frame(t){
  time=(time+Math.min(t-last,64))%1200000;last=t;
  const x=time%2400/2400,p=(x+x*x*(3-2*x))/2;
  $('#foil i').style.transform='translateX('+(p*200-100)+'%)';
  job=requestAnimationFrame(frame);
}
function restart(){cancelAnimationFrame(job);last=performance.now();if(running&&!motion.matches&&!document.hidden)job=requestAnimationFrame(frame)}
act.addEventListener('click',restart);motion.addEventListener('change',restart);document.addEventListener('visibilitychange',restart);restart();
""")
demo(PHONE,'image-zoom','双击图案的任意位置放大或复位，也可以点下方按钮。','仅演示双击和触点偏移。240 ms 为示例值，未实现完整捏合与图片解码。',
    '<div id="picture" role="img" aria-label="山与落日"><div><i></i></div></div>','切换缩放',"""
#picture{width:min(100%,360px);aspect-ratio:1.45;overflow:hidden;border-radius:23px;cursor:zoom-in}
#picture div{height:100%;background:linear-gradient(#96bbd0,#ffdbb0 70%);position:relative;transition:transform .24s}
#picture i{position:absolute;top:17%;right:20%;background:#fff6d0;width:20%;aspect-ratio:1;border-radius:50%}
#picture div:after{content:'';position:absolute;inset:20% 0 0;background:linear-gradient(145deg,#497987,#153346);clip-path:polygon(0 65%,32% 25%,67% 72%,82% 57%,100% 79%,100% 100%,0 100%)}""","""
const box=$('#picture');let zoom=false;
function flip(e){
  const r=box.getBoundingClientRect(),x=e?r.width/2+r.left-e.clientX:0,y=e?r.height/2+r.top-e.clientY:0;
  zoom=!zoom;box.firstElementChild.style.transform=zoom?'translate('+x*1.5+'px,'+y*1.5+'px) scale(2.5)':'none';
  box.style.cursor=zoom?'zoom-out':'zoom-in';say(zoom?'已放大 · 2.5 倍':'已复位 · 1 倍');
}
act.onclick=()=>flip();box.ondblclick=flip;
""")
demo(PHONE,'rotating-text','切换短语，反向播放比较进入和离开轨道。','用临界阻尼解析近似原位移，采样 600 ms 为示例窗口。保留淡入延迟和淡出。',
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
      const frames=Array.from({length:37},(_,k)=>{const t=k/60*Math.sqrt(248),v=(1+t)*Math.exp(-t);return {transform:'translateY('+(v-(enter?0:1))*8*d+'px)'}});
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
demo(M,'fast-scroller','滚动章节，拖动右侧滑块，停下两秒观察淡出。','淡出时长 250 ms 为示意，使用浏览器滚动事件，不模拟平台 100 ms 采样。',
    '<section class="sample"><div id="chapters" tabindex="0" aria-label="章节"></div><button id="thumb" aria-label="快速滚动"></button></section>','跳到下一段',
    '.sample{position:relative;padding:0;overflow:hidden}#chapters{height:248px;overflow:auto;scrollbar-width:none}#chapters p{padding:12px 24px;margin:0;border-bottom:1px solid var(--line)}#thumb{position:absolute;top:0;right:3px;width:12px;height:48px;border-radius:6px;background:var(--accent);border:0;padding:0;transition:opacity .25s}#thumb:focus-visible{opacity:1!important}',"""
const view=$('#chapters'),thumb=$('#thumb');let timer,down=false,start,base;
for(let i=1;i<41;i++){const p=document.createElement('p');p.textContent='第 '+i+' 话';view.append(p)}
const limit=()=>view.scrollHeight-view.clientHeight;
function sync(){
  thumb.style.top=200*view.scrollTop/limit()+'px';thumb.style.opacity=1;
  say('当前位置 · '+Math.round(100*view.scrollTop/limit())+'%');clearTimeout(timer);
  if(!down)timer=setTimeout(()=>thumb.style.opacity=0,2000);
}
drag(thumb,e=>{down=true;base=view.scrollTop;start=e.clientY;sync()},e=>view.scrollTop=base+(e.clientY-start)/200*limit(),()=>{down=false;sync()});
view.onscroll=sync;act.onclick=()=>view.scrollTop=view.scrollTop>=limit()-1?0:view.scrollTop+350;
thumb.onkeydown=e=>{if(['ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();view.scrollTop+=e.key==='ArrowDown'?100:-100}};sync();
""")
demo(M,'reader-bars','点按阅读区或下方按钮隐藏工具栏，再次点按恢复。','只展示上下栏。缓动选用示例值，纵向章节导航和系统栏未复现。',
    '<button id="reader"><span>第 07 话</span><i>山间来信</i><span>←　 12 / 32　 →</span></button>','切换工具栏',"""
#reader{background:repeating-linear-gradient(130deg,#dde1f0 0 12px,#e9ecf5 12px 28px);width:min(100%,342px);height:290px;flex-flow:column;overflow:hidden;justify-content:space-between;padding:0}
#reader span{width:100%;background:#1b1b1fef;color:white;padding:14px;transition:transform .2s,opacity .15s}
#reader i{font:600 25px serif;letter-spacing:.12em;color:#282e48}#reader.hide span{opacity:0;transform:translateY(-100%)}#reader.hide span:last-child{transform:translateY(100%)}""","""
act.onclick=$('#reader').onclick=()=>say($('#reader').classList.toggle('hide')?'沉浸阅读':'工具栏已恢复');
""")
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
demo(DECK,'inner-gamer','拖动速度滑杆或暂停主题色变化。','按 3 度量化和 60 度偏移绘制局部色样，HSL 代替上游配色生成与对比度修正。',
    '<div class="sample"><small>动态主题</small><h2>浮光</h2><div id="swatch"></div></div>','暂停',
    '#swatch{height:110px;border-radius:14px}.sample h2{color:var(--tone)}',PAUSE+"""
let hue=0,task,last;
function paint(){
  const h=Math.floor(hue/3)*3;$('.sample').style.setProperty('--tone','hsl('+h+' 90% 70%)');
  $('#swatch').style.background='linear-gradient(115deg,var(--tone),hsl('+(h+60)+' 80% 55%))';
}
function frame(now){hue=(hue+(now-last)*360*Number($('#speed').value)/30000)%360;last=now;paint();task=requestAnimationFrame(frame)}
function resume(){cancelAnimationFrame(task);last=performance.now();if(running&&!motion.matches&&!document.hidden)task=requestAnimationFrame(frame)}
$('#speed').oninput=()=>say('速度 · '+$('#speed').value);act.addEventListener('click',resume);motion.onchange=resume;document.onvisibilitychange=resume;paint();resume();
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
    '使用独立解析阻尼模型和矩形覆盖标记，圆角与配色为示意。不启动任何应用。',
    '<div id="scene"><article><small>本地游戏库</small><h2>星际远航</h2><button id="launch">开始体验</button></article><div id="flood"></div></div>',
    '播放交接',"""
#scene{position:relative;overflow:hidden;border-radius:22px;width:min(100%,440px);height:252px;background:linear-gradient(145deg,#143d67,#111923 80%)}
#scene article{position:absolute;inset:0;padding:32px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:12px;transition:transform .3s}
#launch,#flood{background:linear-gradient(115deg,#42cbb8,#52b5ff);color:#06151c;font-weight:650;border:0}
#flood{position:absolute;display:grid;place-items:center;pointer-events:none;overflow:hidden;white-space:nowrap}
""","""
const box=$('#scene'),start=$('#launch'),fill=$('#flood');
let job,epoch=0;
act.onclick=start.onclick=()=>{
  const id=++epoch;cancelAnimationFrame(job);start.disabled=true;act.disabled=true;
  const travel=[start.offsetLeft,start.offsetTop,box.clientWidth-start.offsetLeft-start.offsetWidth,box.clientHeight-start.offsetTop-start.offsetHeight];
  const t0=performance.now(),far=Math.max(...travel),hit=travel.map(n=>n===0);
  fill.textContent='';$('article').style.transform='scale(.96)';say('交接中');
  function frame(now){
    if(id!==epoch)return;
    const rest=travel.map((d,i)=>{
      const ratio=d/far,w=Math.sqrt(110+80*ratio),t=Math.max(0,(now-t0-Math.round(180*(1-ratio)))/1000);
      const a=.48*w,b=Math.sqrt(w*w-a*a),remaining=Math.exp(-a*t)*(Math.cos(b*t)+a/b*Math.sin(b*t));
      if(remaining<=0||motion.matches)hit[i]=true;
      return motion.matches?0:Math.max(0,remaining*d);
    });
    const [left,top,right,bottom]=rest;
    fill.style.inset=[top,right,bottom,left].map(n=>n+'px').join(' ');fill.style.borderRadius='12px';
    if(!hit.every(Boolean)){job=requestAnimationFrame(frame);return}
    fill.style.inset='0';fill.style.borderRadius='0';fill.textContent='已覆盖';say('四边已触达 · 仅模拟');act.disabled=false;act.textContent='重新播放';
  }
  frame(t0);
};
""")
