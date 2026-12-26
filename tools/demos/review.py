"""Independent interactive studies of the December additions."""

def register(demo,PHONE,M,DESK,DECK):
    demo(PHONE,'icon-swap','点击消息旁的复制图标，再点一次切回。观察按钮的边框是否移动。',
        '以零初速度欠阻尼解析解采样，取 650 ms 展示窗口，原生弹簧没有固定时长。图标为独立线稿，不访问剪贴板。',
        '<article class="sample"><small>对话摘录</small><h2>下次出发，带上相机。</h2><div class="row"><span id="flag">复制文字</span><button id="copy" aria-label="模拟复制"><svg viewBox="0 0 24 24"><path d="M8 8h12v12H8z M15 5V3H3v12h2"/></svg></button></div></article>','切换图标',
        '#copy{width:46px;height:46px;padding:8px;border-radius:50%}#copy svg{width:24px;fill:none;stroke:currentColor;stroke-linejoin:round;stroke-linecap:round;stroke-width:1.9}#copy[aria-pressed=true]{color:var(--accent);background:var(--wash)}',"""
const button=$('#copy'), icon=$('#copy svg'), first=$('path').getAttribute('d');let on=false;
act.onclick=button.onclick=()=>{
  on=!on;button.setAttribute('aria-pressed',on);$('path').setAttribute('d',on?'M4 12l5 5L20 6':first);
  const a=24/(2*.85),w=Math.sqrt(320/.85-a*a);
  const frames=Array.from({length:79},(_,i)=>{
    const t=i/120,s=1-Math.exp(-a*t)*(Math.cos(w*t)+a/w*Math.sin(w*t));
    return {opacity:clamp(s,0,1),transform:'scale('+(.85+.15*s)+')'};
  });
  animate(icon,frames,650,'linear');say($('#flag').textContent=on?'已复制 · 模拟':'复制文字');
};
""")
    demo(PHONE,'avatar-quota','先播放高光，再调节额度或暂时隐藏数据。观察圆弧从正上方开始退让。',
        '以 44 单位为视图，放大显示圆环细节，装饰为独立渐变。自动在 760 ms 后提供示例读数，可中途操作。减动时跳过高光。',
        """<section class="sample"><div id="face"><b>森</b><svg viewBox="0 0 44 44" aria-hidden="true">
          <defs><linearGradient id="rain"><stop stop-color="#13bd80"/><stop offset=".5" stop-color="#addb82"/><stop offset="1" stop-color="#1f9c98"/></linearGradient></defs>
          <g transform="rotate(-90 22 22)"><g id="art"><circle stroke="url(#rain)"/><circle id="glow" stroke="white" opacity="0"/></g>
          <g id="quota" opacity="0"><circle stroke="#2f3545"/><circle id="arc" stroke="#34d399"/></g></g></svg></div><h2 id="count">本期额度</h2></section>""",
        '重播交接',"""
.sample{text-align:center}.sample h2{font-size:16px;margin:14px 0 0}
#face{width:132px;aspect-ratio:1;margin:auto;position:relative;display:grid;place-items:center}
#face b{font:40px serif;width:78%;aspect-ratio:1;border-radius:50%;background:var(--wash);display:grid;place-items:center;color:var(--accent)}
#face svg{position:absolute;inset:0;fill:none;stroke-width:2;stroke-linecap:round}#amount{width:110px}
""","""
const C=41*Math.PI,g=$('#glow'),arc=$('#arc'),range=$('#amount');
for(const circle of all('circle')){for(const k of ['cx','cy','r'])circle.setAttribute(k,k==='r'?20.5:22)}
arc.style.strokeDasharray=C+' '+C;g.style.strokeDasharray='3 '+(C-3);
let q=0,f=1,timer;
function update(value){
  clearTimeout(timer);
  const alpha=value==null?0:1,next=value??1,curve='cubic-bezier(.42,0,.2,1)';
  function run(n,prop,target){
    const before=getComputedStyle(n)[prop];n.style[prop]=target;animate(n,[{[prop]:before},{[prop]:target}],350,curve);
  }
  run($('#art'),'opacity',1-alpha);run($('#quota'),'opacity',alpha);
  run(arc,'strokeDashoffset',C*(1-next)+'px');
  arc.style.strokeOpacity=1;
  const a=arc.getAnimations()[0];if(!next){if(a)a.onfinish=()=>arc.style.strokeOpacity=0;else arc.style.strokeOpacity=0}
  q=alpha;f=next;say($('#count').textContent=q?'剩余 '+Math.round(f*100)+'%':'等待额度');
}
act.onclick=()=>{
  clearTimeout(timer);for(const a of document.getAnimations())a.cancel();
  $('#art').style.opacity=1;$('#quota').style.opacity=0;arc.style.strokeDashoffset=0;
  const frames=Array.from({length:81},(_,i)=>({strokeDashoffset:-C*(.6+.56*i/80)+'px',opacity:.9*Math.sin(Math.PI*i/80)}));
  animate(g,frames,700,'cubic-bezier(.42,0,.2,1)');
  say($('#count').textContent='等待额度');timer=setTimeout(()=>update(+range.value/100),ms(760));
};
range.oninput=()=>update(+range.value/100);$('#unknown').onclick=()=>update(null);
""",'<label>额度 <input id="amount" type="range" min="0" max="100" value="63"></label><button id="unknown">隐藏数据</button>')
    demo(DESK,'search-reveal','点放大镜或展开按钮，输入文字后按两次 Esc。第一次清空，第二次收起并返回焦点。',
        '采用默认 32 px 与 100% 宽度，浏览器 ease-in-out 为近似。未模拟设置页容器单位与远程搜索。',
        """<section class="sample"><div class="row"><b>对话</b><div id="slot">
        <div id="field" inert><input type="text" placeholder="搜索对话" aria-label="搜索对话"><button aria-label="清空并收起">×</button></div>
        <button id="lens" aria-label="搜索" aria-expanded="false"><svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><circle cx="8" cy="8" r="6"/><path d="M12 12L18 18"/></svg></button></div></div>
        <p>山间来信</p><p>十二月的读书笔记</p><p>周末的出行清单</p></section>""",'展开搜索',"""
.sample b{white-space:nowrap}.sample p{padding:9px 0;border-top:1px solid var(--line)}
#slot{position:relative;width:32px;height:32px;transition:width .3s ease-in-out}
#slot button{width:32px;height:32px;min-height:0;padding:0;border:none}
#lens{position:absolute;right:0;top:0;transition:opacity .1s ease-in-out .3s}
#field{position:absolute;right:0;width:0;opacity:0;overflow:hidden;transition:width .3s ease-in-out,opacity .3s ease-in-out}
#field input{min-width:0;height:32px;width:100%;padding:0 32px 0 12px;border-radius:20px;outline-offset:-2px}
#field button{position:absolute;top:0;right:1px;border-radius:50%;background:none}
#slot.open,#slot.open #field{width:100%;opacity:1}
#slot.open #lens{opacity:0;transition-delay:0s;pointer-events:none}
""","""
const slot=$('#slot'),lens=$('#lens'),input=$('#field input'),field=$('#field');
function draw(){for(const p of all('.sample p'))p.hidden=!p.textContent.includes(input.value)}
function show(on,focus=true){
  slot.classList.toggle('open',on);field.inert=!on;lens.inert=on;lens.setAttribute('aria-expanded',on);
  if(focus)(on?input:lens).focus();say(on?'搜索已展开':'入口已恢复');
}
act.onclick=lens.onclick=()=>show(true);
input.oninput=draw;
input.onkeydown=e=>{if(e.key==='Escape'){if(!input.value)show(false);else{input.value='';draw();say('已清空')}}};
input.onblur=e=>{if(!input.value&&!field.contains(e.relatedTarget)&&slot.classList.contains('open'))show(false,false)};
$('#field button').onclick=()=>{input.value='';draw();show(false)};
""")
    demo(M,'notes-reflow','反复切换长短笔记。留意第一屏直接显示，更新后只有新文字淡入。',
        '网页测量段落高度，以 320 ms 示例过渡替代 Compose 默认尺寸动画。500 ms 淡入使用近似缓动。未引入 Markdown 库。',
        '<article class="sample"><small>第 07 话</small><h2>阅读笔记</h2><div id="notebox"><p id="entry">回看傍晚的站台。</p></div><small>本地笔记 · 已保存</small></article>','切换笔记',
        '.sample{background:var(--soft)}#notebox{overflow:hidden;margin:0 0 14px;border-bottom:1px solid var(--line)}#entry{margin:0;padding:0 0 14px;line-height:1.85}',"""
const note=$('#entry'),wrap=$('#notebox'),short=note.textContent;let long=false;
act.onclick=()=>{
  const h=wrap.getBoundingClientRect().height;long=!long;
  note.textContent=long?'回看傍晚的站台。第二格的时钟指向六点，车窗里的倒影却还是正午。翻回序章，找一找那封没有寄出的信。':short;
  animate(wrap,[{height:h+'px'},{height:note.offsetHeight+1+'px'}],320,'ease-out');
  animate(note,[{opacity:0},{opacity:1}],500,'cubic-bezier(.4,0,.2,1)');say(long?'已替换为长笔记':'已恢复短笔记');
};
""")
    demo(M,'predictive-back','从画面左侧或右侧向内拖，可上下偏移。短拖回弹，长拖返回。也可用下方按钮重播。',
        '浏览器以拖过宽度 32% 模拟路由变化，24 px 模拟设备圆角，1 dp 映射为 1 px。系统本身按导航栈决定结果。演示内使用本地实拍山景图，取消使用近似缓动，未接入 Android 返回栈。',
        """<div id="book"><section><small>我的书架</small><h2>最近阅读</h2><p>山间来信</p><p>沿岸的夏天</p><p>低空飞行</p></section>
        <i id="dim"></i><article id="sheet"><small>山间来信　/　07</small><h2>夜班列车</h2><div></div><p>从两侧向内滑动返回</p></article></div>""",'演示返回',"""
#book{position:relative;width:min(100%,322px);height:296px;border-radius:18px;overflow:hidden;touch-action:none;user-select:none;cursor:grab;border:1px solid #ffffff1a}
#book>*{position:absolute;inset:0;padding:20px;background:var(--card)}
#book #dim{background:black;opacity:0}#book h2{margin-top:6px;color:var(--ink)}#book p{padding:10px 0;border-bottom:1px solid var(--line)}
#sheet{background:#1b1e26;color:#f3f5fa}#sheet div{height:132px;border-radius:10px;background:url("../../../../../assets/demo-images/mountain-sunset.jpg") center/cover;border:1px solid #ffffff14}
#sheet p{border:0;text-align:center;color:#a9b2c4}#book section.dark{background:#101319;color:white}#book .dark p,#book .dark small{color:#cedcf2}
""","""
const host=$('#book'),sheet=$('#sheet'),dim=$('#dim');
let job,edge=1,dy=0,progress=0,origin,commit=0;
function curve(t){
  let lo=0,hi=1;
  for(let i=0;i<20;i++){const u=(lo+hi)/2;if(.3*u*(1-u)**2+u**3<t)lo=u;else hi=u}
  return .3*lo*(1-lo)**2+3*lo*lo*(1-lo)+lo**3;
}
function paint(p,c=0){
  progress=p;commit=c;
  const w=host.clientWidth,h=host.clientHeight,q=curve(p),s=1-.15*q,ratio=Math.min(1,2*Math.abs(dy)/h);
  const x=edge*(w*(1-s)/2-8*q),y=Math.sign(dy)*(2*ratio-ratio*ratio)*Math.max(0,h*(1-s)/2-8*q)+115*(1-(1-c)**3.4);
  sheet.style.transform='translate('+x+'px,'+y+'px) scale('+s+')';
  sheet.style.borderRadius=24*q/s+'px';sheet.style.opacity=1-clamp((c*250-25)/100,0,1);
  dim.style.opacity=p?($('#dark').checked?.8:.2)*(.5+.5*Math.cos(Math.PI*Math.min(1,c*250/233))):0;
}
function run(length,step,done){
  cancelAnimationFrame(job);const start=performance.now();
  function frame(now){const t=motion.matches?1:clamp((now-start)/length,0,1);step(t);if(t<1)job=requestAnimationFrame(frame);else done()}
  frame(start);
}
function finish(ok){
  const p=progress;
  if(ok)run(250,t=>paint(p,t),()=>{say('已返回书架')});
  else if(!p){paint(0);say('已取消')}
  else run(Math.max(1,Math.floor(p*1000)),t=>paint(p*(1-t*t*(3-2*t))),()=>{paint(0);say('已取消')});
}
function begin(){cancelAnimationFrame(job);dy=0;paint(0)}
drag(host,e=>{begin();origin=e;edge=e.clientX-host.getBoundingClientRect().left<host.clientWidth/2?1:-1},
 e=>{dy=e.clientY-origin.clientY;paint(clamp(edge*(e.clientX-origin.clientX)/host.clientWidth,0,1))},
 (_,cancel)=>finish(!cancel&&progress>=.32));
function auto(ok){begin();edge=$('#right').checked?-1:1;run(530,t=>{dy=40*t;paint(t*(ok?.68:.26))},()=>finish(ok))}
act.onclick=()=>auto(true);$('#abort').onclick=()=>auto(false);
$('#dark').onchange=e=>{$('#book section').classList.toggle('dark',e.target.checked);paint(progress,commit)};
document.onkeydown=e=>{if(e.key==='Escape'){begin();say('已取消')}};
""",'<label><input type="checkbox" id="right">从右侧</label><label><input type="checkbox" id="dark">深色背页</label><button id="abort">演示取消</button>')
    demo(DECK,'step-out','点击右上角的选项，观察胶囊下沿连成菜单。可快速反向或按 Esc 关闭。',
        '示例取向左下展开和三行固定菜单，SVG 按动态宽高约束凹角。弹簧用零初速解析解，快速反向保留位置。未模拟自动翻边、随页退出与手柄焦点重试。',
        """<div id="deck"><small>资料库　/　08</small><h2>星际远航</h2><p>上次游玩　昨天</p><i></i>
        <svg viewBox="0 0 340 260" aria-hidden="true"><path id="outline" stroke-width="1.4"/></svg>
        <button id="opts" aria-expanded="false">选项　···</button>
        <div id="list" inert><button>加入收藏</button><button>管理快捷方式</button><button>查看详细信息</button></div></div>""",'切换选项',"""
#deck{position:relative;isolation:isolate;width:min(100%,340px);aspect-ratio:340/260;border-radius:16px;overflow:hidden;padding:6% 4%;background:linear-gradient(to top,#090d16dc,#090d1628),url("../../../../../assets/demo-images/dusk-valley.jpg") center/cover;border:1px solid #ffffff1c}
#deck h2{position:absolute;bottom:22%}#deck:has([aria-expanded=true]) :is(h2,p){visibility:hidden}#deck p{position:absolute;bottom:12%;color:#bcc9d7}
#deck svg,#deck i{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#deck i{opacity:0;background:#00000059}
#deck button{position:absolute;border:none;background:none;min-height:0;padding:0}
#deck button:hover{background:#52b5ff25}
#opts{right:5.88%;top:7.69%;width:30.59%;height:15.38%;border-radius:50px;color:white}
#list{position:absolute;right:8.2%;top:28.5%;width:65%;height:54%;display:grid;grid-template-rows:repeat(3,1fr)}
#list button{position:relative;color:white;justify-content:flex-start;padding-left:10%;opacity:0}
""","""
const outline=$('#outline'),opts=$('#opts'),list=$('#list'),items=all('#list button');
let on=false,state=[0,0,0,0,0,0],job;
function draw([p,shade,tint,...rows]){
  const w=Math.max(0,132*p),b=60+158*p,l=216-w,f=Math.min(10,w/2),r=Math.min(16,w/2,(b-60)/2);
  const path='M236 20H300 A20 20 0 0 1 320 40V'+(b-16)+'q0 16 -16 16H'+(l+16)+'q-16 0 -16 -16V'+(60+r)+'q0 '+(-r)+' '+r+' '+(-r)+'H'+(216-f)+'q'+f+' 0 '+f+' '+(-f)+'V40A20 20 0 0 1 236 20Z';
  outline.setAttribute('d',path);outline.style.fill='color-mix(in srgb,#16202d '+(tint*100)+'%,#16577c)';
  outline.style.stroke='rgb(82 181 255 / '+(.9-.35*tint)+')';$('#deck i').style.opacity=shade;
  rows.forEach((v,i)=>{items[i].style.opacity=v;items[i].style.transform='translateY('+(6-6*v)+'px)'});
}
function ease(t){
  let l=0,h=1;
  for(let i=0;i<16;i++){const x=(l+h)/2;if(.6*x*(1-x)+x**3<t)l=x;else h=x}
  return 2.4*l*(1-l)**2+3*l*l*(1-l)+l**3;
}
function toggle(){
  cancelAnimationFrame(job);on=!on;list.inert=!on;opts.setAttribute('aria-expanded',on);
  if(!on)opts.focus();say(on?'菜单展开':'菜单收回');
  const initial=state.slice(),t0=performance.now();let focused=false;
  function tick(now){
    const t=motion.matches?1200:Math.max(0,now-t0),z=t*Math.sqrt(380)/1000;
    const spring=1-Math.exp(-.8*z)*(Math.cos(.6*z)+4/3*Math.sin(.6*z));
    const at=(d,n)=>t<=d?0:t>=d+n?1:ease((t-d)/n);
    const k=on?[spring,at(0,260),at(0,200),...items.map((_,i)=>at(260+i*55,220))]:
               [at(60,240),at(60,300),at(200,200),...items.map(()=>at(0,90))];
    state=initial.map((v,i)=>v+((on?1:0)-v)*k[i]);draw(state);
    if(on&&!focused&&t>=300){items[0].focus({preventScroll:true});focused=true}
    if(t<(on?800:400))job=requestAnimationFrame(tick);
    else draw(state=state.map(()=>+on));
  }
  tick(t0);
}
opts.onclick=act.onclick=toggle;items.forEach(b=>b.onclick=()=>{toggle();say('已选择 · '+b.textContent)});
document.onkeydown=e=>{if(e.key==='Escape'&&on)toggle()};draw(state);
""")
    from .lilt import CSS
    demo('lilt','cursor-leap','切换两层菜单，观察反色焦点框的上下沿。快速连续切换可叠加起跳速度。',
        '隔离跨层脉冲，保持前后焦点同位。按 128 × 64 逻辑屏幕等比放大，连续解析解替代 Go 步进及像素取整。未模拟完整层栈。',
        '<section class="unit"><div class="plate"><span>LILT / LEAP</span>128 × 64</div><div class="panel"><div class="lcd"><div id="menu"><div class="cap" id="layer">Settings</div><div id="target"><span id="word">Display</span><b>›</b><i id="cursor"></i></div><span id="other">Sound</span></div></div></div></section>','切换层级',CSS+"""
#menu{width:90%}#target{position:relative;margin:3cqw 0 1cqw;display:flex;align-items:center;justify-content:space-between;padding:0 3.125cqw;height:12.5cqw}
#other{padding-left:3.125cqw}#cursor{position:absolute;inset:0;background:white;mix-blend-mode:difference;border-radius:var(--r)}
""","""
const cur=$('#cursor'),w=2*Math.PI/.63,a=w*.45,b=Math.sqrt(w*w-a*a);
let last=0,v=0,h=0,job,detail=false;
function advance(now){
  const t=(now-last)/1000,E=Math.exp(-a*t),sin=Math.sin(b*t)/b,cos=Math.cos(b*t);
  [h,v]=[E*(h*cos+(v+a*h)*sin),E*(v*cos-(w*w*h+a*v)*sin)];last=now;
}
function frame(now){
  advance(Math.max(last,now));
  if(motion.matches||Math.abs(h)+Math.abs(v)<.01)h=v=0;else job=requestAnimationFrame(frame);
  const offset=h*$('.lcd').clientWidth/(3*128);
  cur.style.inset=(-4*offset)+'px '+(-2*offset)+'px '+(2*offset)+'px';
}
act.onclick=()=>{
  cancelAnimationFrame(job);detail=!detail;$('#layer').textContent=detail?'Display':'Settings';$('#other').textContent=detail?'Contrast':'Sound';
  $('#word').textContent=detail?'Brightness':'Display';say(detail?'进入下一层':'回到主菜单');
  advance(performance.now());v+=3*w*Math.E;frame(last);
};
""")
