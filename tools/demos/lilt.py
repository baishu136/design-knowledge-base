"""Independent, self-contained Lilt web studies with 128x64 1-bit OLED pixel-matrix chassis simulation."""
CSS = """
.lilt{--bg:#151817;--accent:#34d399;--line:#2d3632;--muted:#8fa399;--ink:#e5efe9;--wash:#133529;--card:#1b201e;--soft:#232a27}
.stage{width:100%;grid-template-columns:minmax(0,1fr);background:radial-gradient(circle at 50% 24%,#232b28,#141716 74%);min-height:clamp(310px,52vh,460px)}
.unit{
  position:relative;width:min(100%,556px);padding:clamp(12px,2.5vw,22px);border-radius:20px;
  background:linear-gradient(168deg,#2a302e,#1b1f1e 55%,#141716);color:#dce8e1;
  border:1px solid #3c4642;
  box-shadow:0 24px 48px #00000075,0 3px 0 #0a0c0b,inset 0 1px 0 #ffffff22,inset 0 -2px 6px #00000055;
}
.plate{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 2px 12px;font:600 11px/1.3 Consolas,monospace;letter-spacing:.09em;color:#a4b8ae}
.plate span{display:flex;align-items:center;gap:7px;color:#e5f3eb}
.plate span:before{content:"";width:7px;height:7px;background:#5ef2a5;border-radius:50%;box-shadow:0 0 8px #5ef2a5cc,0 0 2px #fff}
.panel{
  position:relative;container-type:inline-size;border-radius:8px;overflow:hidden;background:#030504;
  border:2px solid #0e1110;box-shadow:inset 0 0 0 1px #42504966,0 1px 0 #ffffff18;
}
/* 整数步距 4px OLED 物理微像素网格与玻璃镀膜（无摩尔纹干涉，不拦截交互） */
.panel::after{
  content:"";position:absolute;inset:0;pointer-events:none;z-index:20;
  background:
    repeating-linear-gradient(90deg,transparent 0 3px,rgba(0,0,0,.15) 3px 4px),
    repeating-linear-gradient(0deg,transparent 0 3px,rgba(0,0,0,.15) 3px 4px),
    linear-gradient(155deg,rgba(255,255,255,.055),transparent 36%,transparent 78%,rgba(120,255,210,.03));
}
.lcd{
  --u:.78125cqw;--r:calc(3 * var(--u));width:100%;aspect-ratio:2;position:relative;overflow:clip;isolation:isolate;
  background:#040605;color:#f3faf6;text-shadow:0 0 4px rgba(215,255,235,.22);
  font:500 7.7cqw/1.15 Arial,sans-serif;font-variant-numeric:tabular-nums;display:grid;place-items:center;user-select:none;
}
.lcd :is(button,input[type=text]),.lcd button:hover:enabled{background:#040605;color:#f3faf6;padding:0 3.125cqw;font:inherit;border:0;border-radius:var(--r);gap:1.5625cqw;min-height:0;white-space:nowrap;display:flex;align-items:center;justify-content:space-between;height:12.5cqw;outline:0}
.lcd :is(button,input[type=text]):focus,.lcd button:hover:enabled,.lcd .lit{background:#f3faf6;color:#040605;text-shadow:none}
.lcd button:active{scale:.95}.lcd :is(button,input[type=text]):focus-visible{outline:1px dashed currentColor;outline-offset:-3px}
.lcd button.box,.lcd input[type=text]{border:var(--u) solid #f3faf6;min-height:15.625cqw;padding-inline:4.6875cqw;justify-content:center;position:relative;overflow:hidden}
.lcd button.box:focus-visible{outline-offset:-5px}
.lcd .cap,.lcd small{font:600 5.6cqw/1.2 Consolas,monospace;letter-spacing:.01em;color:inherit}
.lcd .cap{color:#8fa399;padding-left:3.125cqw;margin-bottom:1cqw;text-transform:uppercase}
.lcd .rows{display:grid;width:100%;gap:0}
.lcd .rows button{width:100%}
.tools select{font-size:14px}
#status{overflow-wrap:anywhere;max-width:100%}
@media(prefers-reduced-motion:reduce){.lcd button:active{scale:1}}
"""

MOTOR = """
// Scalar offset in logical display units. A new target inherits the current velocity.
function axis(paint,x=0,precision=.01){
  let task=0,v=0,to=x,R=.29,z=.75,last,done;
  function frame(now){
    const dt=clamp((now-last)/1000,0,.1),n=Math.floor(dt*240)+1,h=dt/n,w=2*Math.PI/R;
    last=now;
    if(z===null){v=0;x=to+(x-to)*Math.exp(-w*dt)}
    else for(let j=0;j<n;j++){v+=(w*w*(to-x)-2*z*w*v)*h;x+=v*h}
    if(motion.matches||(Math.abs(to-x)<precision&&Math.abs(v)<precision*10)){
      x=to;v=0;task=0;paint(x);const cb=done;done=null;cb?.();return;
    }
    paint(x);task=requestAnimationFrame(frame);
  }
  return {
    get x(){return x},
    jump(y){cancelAnimationFrame(task);task=0;done=null;v=0;paint(x=to=y)},
    set(y,response=.29,damping=.75,kick=0,cb=null){
      to=y;R=response;z=damping;v+=kick;done=cb;
      if(!task){last=performance.now();task=requestAnimationFrame(frame)}
    }
  };
}
const screenUnit=()=>$('.lcd').getBoundingClientRect().width/128;
const yTrack=node=>axis(v=>node.style.transform='translateY('+v*100/128+'cqw)');
const xTrack=node=>axis(v=>node.style.transform='translateX('+v*100/128+'cqw)');
"""

ARROWS = """
function arrows(box,selector='button'){
  box.addEventListener('keydown',e=>{
    if(!['ArrowUp','ArrowLeft','ArrowDown','ArrowRight'].includes(e.key))return;
    const keys=Array.from(box.querySelectorAll(selector)).filter(b=>!b.disabled&&b.getClientRects().length);
    const i=keys.indexOf(e.target);if(i<0)return;
    e.preventDefault();keys[clamp(i+(['ArrowUp','ArrowLeft'].includes(e.key)?-1:1),0,keys.length-1)].focus({preventScroll:true});
  });
}
"""

DOTS = '<span class="dots" hidden aria-label="等待"><i></i><i></i><i></i></span>'
BUSY = """
const dots=$('.dots');
let clock=0;
function perform(node,callback,delay=800){
  if(node.getAttribute('aria-busy')==='true')return;
  const fail=$('#fail').checked,start=performance.now();node.setAttribute('aria-busy','true');
  const pending=setTimeout(()=>{
    dots.hidden=false;say('等待响应 · 已超过 150 ms');
    function pulse(now){
      if(motion.matches)return;
      [...dots.children].forEach((dot,i)=>dot.style.transform='translateY('+(-2*Math.abs(Math.sin((now-start)*.007-(i-1)*.8)))+'em)');
      clock=requestAnimationFrame(pulse);
    }
    pulse(performance.now());
  },150);
  setTimeout(()=>{
    clearTimeout(pending);cancelAnimationFrame(clock);dots.hidden=true;node.setAttribute('aria-busy','false');
    if(fail)shake.set(0,.25,.45,-260);callback(fail);
  },delay);
}
"""
DOT_STYLE = """
.dots{font-size:var(--u);display:flex;align-items:center;gap:3em;position:absolute;top:50%;right:4em;transform:translateY(-50%);background:inherit;color:inherit;height:7em;padding:1em 3em}
.dots i{background:currentColor;width:2em;height:2em;border-radius:50%}
"""
FAIL = '<label><input type="checkbox" id="fail">模拟失败</label>'

def register(add):
    def show(key,title,hint,difference,screen,tools,css,js,helpers=MOTOR):
        frame = ('<div class="stage"><section class="unit" aria-label="Lilt 模拟屏幕">'
                 '<div class="plate"><span>LILT / '+key.upper()+'</span>128 × 64</div>'
                 '<div class="panel"><div class="lcd">'+screen+'</div></div></section></div>'
                 '<div class="tools">'+tools+'</div>')
        diff = '黑色屏内为独立 Web 行为演示。外壳和屏外操作为演示辅助。按 128 × 64 等比放大，系统字体替代位图字体，浏览器计时、焦点与减少动态策略仅用于示例。'+difference
        add(key,title,hint,diff,frame,CSS+css,helpers+js)

    show('button','长按确认','按住 Save 或空格，观察白色区域退去。提前松开可以取消。',
        '长按门槛 700 ms 和模拟请求 800 ms 为演示值。用反色覆盖近似焦点裁切，未还原跨层跃迁。',
        '<div id="pad"><button id="save" class="box" aria-label="Save"><span id="word">Save</span><span id="result" hidden></span>'+DOTS+'<i id="cut"></i></button></div>',
        '<label><input id="hold" type="checkbox" checked>长按 700 ms</label>'+FAIL,
        DOT_STYLE+"""
.lcd #save,.lcd #save:hover{background:black;color:white;width:54cqw;height:18cqw;touch-action:none;scale:1}
#cut{position:absolute;inset:0;background:white;mix-blend-mode:difference;border-radius:0;pointer-events:none}
#result,.lcd #save .dots{position:absolute;inset:0;justify-content:center;height:100%;transform:none;align-items:center}
#result{display:grid;place-items:center}
""","""
const save=$('#save'),hold=$('#hold'),label=$('#word'),result=$('#result'),cut=$('#cut');
const shake=xTrack($('#pad')),word=yTrack(label),sign=yTrack(result);
const progress=axis(v=>cut.style.left=clamp(v*100,0,100)+'%',0,.002);
const squeeze=axis(v=>{cut.style.marginInline=3*v+'em';cut.style.marginBlock=1.5*v+'em'});
cut.style.fontSize='var(--u)';
let down=false,fired=false,locked=false,raf,until;
function run(){
  fired=true;locked=true;hold.disabled=true;say('已触发一次 · 提交中');
  const wait=setTimeout(()=>word.set(-23,.31,.8),150);
  perform(save,failed=>{
    clearTimeout(wait);result.hidden=false;result.textContent=failed?'×':'✓';
    sign.jump(23);sign.set(0,.31,.8);say(failed?'提交失败 · 可重试':'已保存');
    setTimeout(()=>{
      sign.set(-23,.31,.8,0,()=>result.hidden=true);word.jump(23);word.set(0,.31,.8);
      if(!down)progress.set(0,.31,.8);locked=false;hold.disabled=down;say('就绪');
    },1200);
  });
}
function begin(){
  if(down||locked)return;down=true;fired=false;hold.disabled=true;squeeze.set(1,.14,1);
  if(!hold.checked){say('松开提交');return}
  const from=clamp(progress.x,0,1);progress.jump(from);until=performance.now()+700*(1-from);say('按住确认');
  function advance(t){
    if(!down)return;
    const p=clamp(1-(until-t)/700,0,1);progress.jump(p);
    if(p>=1)run();else raf=requestAnimationFrame(advance);
  }
  raf=requestAnimationFrame(advance);
}
function release(canceled){
  if(!down)return;down=false;cancelAnimationFrame(raf);squeeze.set(0,.57,.4);
  if(!hold.checked&&!canceled&&!fired)run();
  if(!locked){progress.set(0,.31,.8);hold.disabled=false;if(!fired)say('已取消 · 未提交')}
}
drag(save,begin,()=>{},(_,cancel)=>release(cancel));
save.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();if(!e.repeat)begin()}if(e.key==='Escape')release(true)};
save.onkeyup=e=>{if(e.key===' '||e.key==='Enter')release(false)};
save.onblur=()=>release(true);window.addEventListener('blur',()=>release(true));
hold.onchange=()=>say(hold.checked?'长按确认':'点击确认');say('等待操作');
""",MOTOR+BUSY)

    show('list-item','设置行与尾值','点按 Sync。比较快速完成和等待三点，或模拟一次失败。',
        '演示请求为 60 或 800 ms。模拟同步时间，不进行网络请求。',
        '<div class="rows"><div class="cap">Library</div><button id="sync">Sync<small id="tail">10:24</small>'+DOTS+'</button></div>',
        '<label><input type="checkbox" id="fast">快速完成</label>'+FAIL,
        DOT_STYLE+'#sync{position:relative;overflow:hidden}',
        """
const sync=$('#sync'),tail=$('#tail'),shake=xTrack(sync),line=yTrack(tail);let count=0;
sync.onclick=()=>{
  if(sync.getAttribute('aria-busy')==='true')return;
  say('同步中');const pending=setTimeout(()=>line.set(-16,.31,.8),150);
  perform(sync,failed=>{
    clearTimeout(pending);if(!failed)tail.textContent='10:'+String(25+count++).padStart(2,'0');
    if(Math.abs(line.x)>.01)line.jump(16);line.set(0,.31,.8);
    say(failed?'同步失败 · 时间未更新':'已更新 · '+tail.textContent);
  },$('#fast').checked?60:800);
};say('上次同步 · 10:24');
""",MOTOR+BUSY)

    show('input','异步文本输入','输入短名称。在保存时继续输入，观察成功追报或失败回退。',
        '直接用 DOM 输入框编辑。600 ms 为模拟保存时间，屏幕键盘与该控件分开演示。',
        '<div id="field"><div class="cap">Device name</div><input aria-label="名称" type="text" id="edit" placeholder="Name" autocomplete="off">'+DOTS+'</div>',
        FAIL+'<button id="clear">清空</button>',DOT_STYLE+"""
#field{width:90%;position:relative}.lcd #field input{padding-right:19cqw;width:100%;justify-content:start}
#field .dots{top:auto;bottom:3.125cqw;transform:none;color:white;background:black}
#field:focus-within .dots{color:black;background:white}
""","""
const field=$('#edit'),shake=xTrack($('#field'));let reported='';
function report(){
  if(field.getAttribute('aria-busy')==='true'||field.value===reported)return;
  const from=reported,to=field.value;reported=to;say('正在提交 · '+(to||'空'));
  perform(field,failed=>{
    if(failed){field.value=reported=from;say('已回退 · '+(from||'空'));return}
    say('已保存 · '+(to||'空'));report();
  },600);
}
field.oninput=report;$('#clear').onclick=()=>{field.value='';field.focus();report()};say('尚未输入');
""",MOTOR+BUSY)

    show('label','长标题往返滚动','让长标题获得焦点，等一秒观察滚动。切换短标题或移开焦点使其归位。',
        '按浏览器实际字宽折算行程，减少动态时可手动横滚。演示按钮模拟 Label 的可聚焦祖先。',
        '<div class="rows"><div class="cap">Now playing</div><button id="title"><span>01 / A quiet afternoon in June — Live session</span></button></div>',
        '<button id="flip">换成短标题</button><label><input type="checkbox" id="always">始终滚动</label><button id="read">聚焦标题</button>',
        '.lcd #title{width:100%;overflow:clip;padding:0;justify-content:start}.lcd #title span{flex:none;padding-left:1cqw}.rows:has(#title){min-width:0;grid-template-columns:minmax(0,1fr)}@media(prefers-reduced-motion:reduce){.lcd #title{overflow-x:auto}}',
        """
const title=$('#title'),line=$('#title span'),always=$('#always'),long=line.textContent;
const track=xTrack(line);let timer,raf,run=0;
function reset(){
  const id=++run;clearTimeout(timer);cancelAnimationFrame(raf);track.set(0);
  const distance=(line.scrollWidth-title.clientWidth)/screenUnit();
  if(distance<=0||motion.matches||(!always.checked&&document.activeElement!==title)){
    say(distance<=0?'短标题 · 无溢出':motion.matches?'可手动横滚查看全文':'失焦 · 归位');return
  }
  say('起点停留 · 1 秒');
  timer=setTimeout(()=>{
    const t=performance.now();say('向前 · 每秒 24 个逻辑像素');
    function move(now){
      const x=Math.min(distance+2,Math.max(0,(now-t)*.024));track.jump(-x);
      if(x<distance+2){raf=requestAnimationFrame(move);return}
      say('终点停留 · 1 秒');timer=setTimeout(()=>{say('回到开头');track.set(0,.29,.75,0,()=>{if(id===run)reset()})},1000);
    }
    raf=requestAnimationFrame(move);
  },1000);
}
title.onfocus=title.onblur=always.onchange=reset;$('#read').onclick=()=>title.focus();
$('#flip').onclick=()=>{line.textContent=line.textContent===long?'01 / June':long;$('#flip').textContent=line.textContent===long?'换成短标题':'换成长标题';reset()};
motion.addEventListener('change',reset);window.addEventListener('resize',reset);reset();
""")

    for slug,name in [('chip','单个受控标签'),('choice','横向单选'),('toggles','位掩码多选')]:
        group = slug!='chip'
        hint = {'chip':'点击标签只发出事件。用屏外按钮调用 SetOn，改变横线。','choice':'选择一个均衡模式。左右方向键移动焦点，空格确认。','toggles':'分别开关三个音效，查看位掩码如何变化。'}[slug]
        buttons = ''.join('<button aria-pressed="false"><span>'+word+'</span><i></i></button>' for word in (['Air','Bass','Live'] if group else ['Stereo']))
        show(slug,name,hint,'演示只使用一屏可放下的短标签。组回调立即成功，未模拟等待或回滚。',
            '<div><div class="cap">Sound</div><div id="chips">'+buttons+'</div></div>',
            '' if group else '<button id="set">调用 SetOn</button>',
            """
#chips{display:flex;gap:1.5625cqw}.lcd #chips button{height:16cqw;padding:0 2.34375cqw 1.5625cqw;position:relative}
#chips i{position:absolute;height:1.5625cqw;background:currentColor;bottom:.78125cqw;left:50%;translate:-50% 0;pointer-events:none}
""","""
const mode='@MODE@',buttons=all('#chips button'),bars=buttons.map(b=>axis(v=>b.lastElementChild.style.width=clamp(v,0,1.25)*b.firstElementChild.offsetWidth+'px'));
let mask=mode==='choice'?1:0;
function draw(initial=false){
  buttons.forEach((b,i)=>{
    const on=!!(mask&(1<<i));b.setAttribute('aria-pressed',String(on));
    if(initial)bars[i].jump(+on);else bars[i].set(+on,.262,.5);
  });
  say(mode==='choice'?'选中 · '+buttons[Math.log2(mask)].textContent:mode==='chip'?'SetOn · '+!!mask:'Mask · '+mask+' / 0b'+mask.toString(2).padStart(3,'0'));
}
buttons.forEach((b,i)=>b.onclick=()=>{
  if(mode==='chip'){say('OnClick · 选中值保持 '+!!mask);return}
  mask=mode==='choice'?1<<i:mask^(1<<i);draw();
});
if(mode==='chip')$('#set').onclick=()=>{mask^=1;draw()};
arrows($('#chips'));window.addEventListener('resize',()=>draw(true));draw(true);
""".replace('@MODE@',slug),MOTOR+ARROWS)

    for slug in ['checkbox','radio']:
        radio = slug=='radio'
        role = 'radio' if radio else 'checkbox'
        options = ['Stereo','Mono','Auto'] if radio else ['Auto play']
        buttons = ''.join('<button role="'+role+'" aria-checked="false">'+label+'<i><b></b></i></button>' for label in options)
        show(slug,'单选组与回滚' if radio else '方框勾选与回滚','点按一行更改设置。开启模拟失败，观察旧值恢复与横向反馈。',
            '用 120 ms 代表快速请求。标记保留逻辑像素取整，网页轮廓由 CSS 绘制。',
            '<div id="marks" class="rows" role="'+('radiogroup' if radio else 'group')+'" aria-label="播放设置">'+buttons+'</div>',FAIL,
            """
#marks i{font-size:var(--u);display:grid;place-items:center;width:9em;height:9em;border:1em solid currentColor;border-radius:2em}
#marks b{background:currentColor}#marks [role=radio] :is(i,b){border-radius:50%}
""","""
const keys=all('#marks button'),radio=keys.length>1;
const bars=keys.map(b=>axis(v=>{const size=Math.max(0,2*Math.round(clamp(v,0,1.3)*9*.29)-1);b.querySelector('b').style.cssText='width:'+size+'em;height:'+size+'em'}));
const kicks=keys.map(b=>xTrack(b));let picked=radio?0:-1,busy=false;
function paint(first=false){
  keys.forEach((b,i)=>{const value=+(picked===i);b.setAttribute('aria-checked',String(!!value));
    if(first)bars[i].jump(value);else bars[i].set(value,.25,.45)});
}
const current=()=>picked<0?'关闭':keys[picked].textContent;
keys.forEach((b,i)=>b.onclick=()=>{
  if(busy||radio&&i===picked)return;
  const from=picked,fail=$('#fail').checked;busy=true;
  picked=!radio&&i===picked?-1:i;paint();say('暂存 · '+current());
  setTimeout(()=>{busy=false;if(fail){picked=from;paint();kicks[i].set(0,.25,.45,-260)}
    say((fail?'已回滚':'已确认')+' · '+current())},120);
});
arrows($('#marks'));paint(true);say('当前 · '+current());
""",MOTOR+ARROWS)

    show('list','菜单焦点与页面视差','用 ↑ ↓ 或屏外按键换行，回车打开详情，Esc 返回。试试连续反向移动。',
        '只模拟纵向前后缘，位移由目标行驱动。行高和内容为演示值。层栈限两页，省略指针倾斜和跨层抬升。',
        '<div id="menu">'+''.join('<button>'+s+'<small>›</small></button>' for s in ['Playback','Display','Bluetooth','Storage','Clock','Battery','About'])+
        '<i id="cursor"></i><i id="bar"></i></div><div id="detail" hidden inert><div class="rows"><div class="cap">Settings</div><div id="name"></div><button class="box" id="back">Back</button></div></div>',
        '<button id="up">↑ 上一项</button><button id="down">↓ 下一项</button><button id="enter">打开</button><button id="return">返回</button>',
        """
#menu,#detail{position:absolute;inset:0;background:black;overflow:clip}
.lcd #menu button,.lcd #menu button:hover:enabled,.lcd #menu button:focus{color:white;background:black;width:97.65625cqw;outline:none;scale:1}
#cursor,#bar{background:white;position:absolute;pointer-events:none;top:0}
#cursor{width:97.65625cqw;border-radius:var(--r);mix-blend-mode:difference}#bar{width:var(--u);right:0;height:57.143%}
#detail{display:grid;place-items:center}#name{padding:0 3.125cqw 3.125cqw}#detail .rows{width:90%}
""","""
const menu=$('#menu'),items=all('#menu button'),detail=$('#detail'),cursor=$('#cursor'),bar=yTrack($('#bar'));
const page=xTrack(menu),next=xTrack(detail),rows=items.map(b=>yTrack(b));
let active=0,offset=0,opened=false,target=0,a=0,b=16;
function box(){cursor.style.top=a*100/128+'cqw';cursor.style.height=Math.max(0,b-a)*100/128+'cqw'}
const upper=axis(v=>{a=v;box()},0,.05),lower=axis(v=>{b=v;box()},16,.05);
function choose(i,focus=true){
  if(opened)return;
  active=clamp(i,0,items.length-1);
  const node=items[active],top=active*16;
  if(top<offset)offset=top-2;else if(top+16>offset+64)offset=top+18-64;
  offset=clamp(offset,0,16*items.length-64);
  rows.forEach((track,k)=>track.set(-offset,.29*(1+.2*Math.min(Math.abs(k-active),7)),.75));
  bar.set(offset*4/items.length,.31,.8);
  const to=top-offset;
  upper.set(to,to>target ? .52 : .22,null);lower.set(to+16,to<target ? .52 : .22,null);target=to;
  if(focus)node.focus({preventScroll:true});
  say('焦点 '+(active+1)+' / '+items.length+' · '+node.firstChild.data);
}
function openPage(){
  if(opened)return;opened=true;
  $('#name').textContent=items[active].firstChild.data;
  menu.inert=true;detail.hidden=false;detail.inert=false;
  if(next.x===0)next.jump(128);
  page.set(-128/3,.39,.85);next.set(0,.39,.85);
  $('#back').focus({preventScroll:true});say('详情 · '+$('#name').textContent);
}
function closePage(){
  if(!opened){page.set(0,.39,.85,6*2*Math.PI/.39*Math.E);return}
  opened=false;detail.inert=true;menu.inert=false;
  page.set(0,.39,.85);next.set(128,.39,.85,0,()=>detail.hidden=true);
  choose(active);
}
items.forEach((n,i)=>{n.onfocus=()=>{if(i!==active)choose(i,false)};n.onclick=()=>{choose(i);openPage()}});
$('#down').onclick=()=>choose(active+1);$('#up').onclick=()=>choose(active-1);
$('#enter').onclick=openPage;$('#back').onclick=$('#return').onclick=closePage;
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){e.preventDefault();if(!e.repeat)(opened?next:page).set(opened?8:4,.39,.85)}
  else if(!opened&&['ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();choose(active+(e.key==='ArrowDown'?1:-1))}
  else if(e.key==='Enter'&&document.activeElement===document.body)openPage();
});
document.addEventListener('keyup',e=>{if(e.key==='Escape')closePage()});
box();choose(0,false);
""")

    show('scroll','边缘阻力与松手外推','在屏内上下拖动，到边缘继续拉。也能用方向键或屏外按钮滚动。',
        '只演示纵向单内容和缩短的滑块。保留末步乘 8 的外推。取消时直接回到有界位置，未实现嵌套仲裁。',
        '<div id="view" tabindex="0" role="region" aria-label="滚动试验"><div id="paper">'+''.join('<div><small>%02d</small> %s</div>'%(i+1,s) for i,s in enumerate(['Aurora','Delta','Forest','Ice','Lagoon','Night','Orbit','Polar','Snow']))+'</div><i id="thumb"></i></div>',
        '<button id="up">↑ 16</button><button id="down">↓ 16</button><button id="home">回到起点</button>',
        """
#view{position:absolute;inset:0;overflow:clip;cursor:grab}#view:active{cursor:grabbing}
#view:focus-visible{outline:1px dashed white;outline-offset:-3px}
#paper div{display:flex;align-items:center;gap:5cqw;padding-left:4cqw;height:12.5cqw}
#paper small{color:#999}#thumb{position:absolute;right:var(--u);width:var(--u);background:white;top:0}
""","""
const view=$('#view'),paper=yTrack($('#paper')),thumb=$('#thumb'),limit=80;
const knob=axis(v=>{
  const len=Math.max(2,64*64/(limit+64)-Math.abs(v-clamp(v,0,limit)));
  thumb.style.top=clamp(v/limit,0,1)*(64-len)*100/128+'cqw';thumb.style.height=len*100/128+'cqw';
});
let pos=0,from,start,prev,step,pulling;
function showPos(label){say(label+' · '+Math.round(pos)+' / '+limit)}
function settle(y){pos=clamp(y,0,limit);paper.set(-pos);knob.set(pos,.31,.8);showPos('滚动位置')}
drag(view,e=>{start=prev=e.clientY;step=0;from=pos;pulling=false},e=>{
  const delta=(start-e.clientY)/screenUnit();
  if(!pulling&&Math.abs(delta)<4)return;
  pulling=true;const raw=from+delta;pos=clamp(raw,0,limit);
  const over=raw-pos,shown=pos+Math.sign(over)*64*(1-1/(1+.55*Math.abs(over)/64));
  paper.jump(-shown);knob.jump(shown);step=(prev-e.clientY)/screenUnit();prev=e.clientY;
  showPos(over?'越界阻力':'跟随');
},(_,canceled)=>{if(pulling)settle(pos+(canceled?0:step*8));pulling=false});
$('#up').onclick=()=>settle(pos-16);$('#down').onclick=()=>settle(pos+16);$('#home').onclick=()=>settle(0);
view.onkeydown=e=>{if(['ArrowUp','ArrowDown'].includes(e.key)){e.preventDefault();settle(pos+(e.key==='ArrowDown'?16:-16))}};
knob.jump(0);showPos('滚动位置');
""")

    layer_style = """
#surface{width:100%;display:grid;place-items:center}
#sheet{position:absolute;inset:auto 0 0;border:var(--u) solid white;background:black;color:white;z-index:1;padding:1.5625cqw;border-radius:var(--r)}
#sheet[data-edge=bottom]{border-radius:4.6875cqw 4.6875cqw 0 0;border-bottom:0;padding-bottom:0}
#sheet[data-edge=top]{inset:0 0 auto;border-radius:0 0 4.6875cqw 4.6875cqw;border-top:0;padding-top:0}
#sheet[data-edge=left],#sheet[data-edge=right]{inset:0 auto 0 0;width:64%;border-radius:0 4.6875cqw 4.6875cqw 0;border-left:0;display:grid;align-content:center}
#sheet[data-edge=right]{inset:0 0 0 auto;border:var(--u) solid white;border-right:none;border-radius:4.6875cqw 0 0 4.6875cqw}
#sheet .cap{font-size:5cqw}
.lcd #sheet button{height:11cqw;font-size:6.7cqw}
.lcd #sheet .box{height:13cqw;min-height:0}
.lcd #open{width:91%}
"""
    layer_script = MOTOR+ARROWS+"""
const surface=$('#surface'),sheet=$('#sheet'),openButton=$('#open');
const x=xTrack(sheet),y=yTrack(sheet);let isOpen=false,dx=0,dy=0,dialog=false,edge;
function slide(dest,cb){
  const track=dx?x:y;
  track.set(dest,dialog ? .29 : .39,dialog ? .75 : .85,0,cb);
}
function reveal(first,side='bottom'){
  const fresh=sheet.hidden||edge!==side;
  edge=side;dialog=side==='center';isOpen=true;surface.inert=true;
  sheet.dataset.edge=side;sheet.hidden=false;sheet.inert=false;
  const unit=screenUnit(),w=sheet.offsetWidth/unit,h=sheet.offsetHeight/unit;
  dx=side==='left'?-w-1:side==='right'?w+1:0;
  dy=side==='bottom'?h+1:side==='top'?-h-1:dialog?-(64+h)/2-1:0;
  if(fresh){x.jump(dx);y.jump(dy)}
  slide(0);first.focus({preventScroll:true});say('已打开 · '+side);
}
function closeLayer(message='已返回'){
  if(!isOpen)return;
  isOpen=false;sheet.inert=true;surface.inert=false;
  slide(dx||dy,()=>{if(!isOpen)sheet.hidden=true});
  openButton.focus({preventScroll:true});say(message);
}
document.addEventListener('keydown',e=>{
  if(!isOpen)return;
  if(e.key==='Escape'){e.preventDefault();closeLayer()}
  if(e.key==='Tab'){
    const keys=all('#sheet button:not([disabled])'),i=keys.indexOf(document.activeElement);
    if(!keys.length)return;e.preventDefault();keys[(i+(e.shiftKey?-1:1)+keys.length)%keys.length].focus({preventScroll:true});
  }
});
arrows(sheet);say('等待打开');
"""
    def layer(key,title,hint,diff,button,content,tools,css,script):
        show(key,title,hint+' 按 Esc 返回。',diff,
             '<div id="surface"><button id="open" class="box">'+button+'</button></div>'
             '<div id="sheet" role="dialog" aria-modal="true" aria-label="'+title+'" hidden inert>'+content+'</div>',
             tools,layer_style+css,script,layer_script)

    layer('select','底部单选列表','打开 Mode 更换速度。选中后自动收起，再次打开会定位当前项。',
        '使用三项固定菜单。为适应示例字体压缩行高，省略回调失败分支和长列表滚动。',
        'Mode <small id="value">Eco</small>',
        '<div class="cap">Mode</div><div class="rows" role="radiogroup" aria-label="模式">'+''.join('<button role="radio" aria-checked="false">'+s+'<i></i></button>' for s in ['Eco','Normal','Fast'])+'</div>',
        '',"""
.lcd #open{justify-content:space-between}#sheet i{width:6cqw;height:6cqw;border:var(--u) solid currentColor;border-radius:50%}
#sheet [aria-checked=true] i:after{content:"";display:block;width:3cqw;height:3cqw;margin:.72cqw;background:currentColor;border-radius:50%}
""","""
const rows=all('#sheet button');let chosen=0;
function mark(){rows.forEach((n,i)=>n.setAttribute('aria-checked',String(chosen===i)))}
mark();openButton.onclick=()=>reveal(rows[chosen]);
rows.forEach((n,i)=>n.onclick=()=>{chosen=i;mark();$('#value').textContent=n.textContent;closeLayer('已选择 · '+n.textContent)});
""")

    layer('drawer','四边抽屉','从屏外选择边缘，点按 Open。观察贴边一侧的轮廓与关闭方向。',
        '演示单个弹层，省去返回键按下预移和层间光标跳跃。',
        'Open','<div class="cap">Output</div><div class="rows"><button id="speaker">Speaker</button><button id="phones">Headset</button><button id="dismiss">Back</button></div>',
        '<label>滑入边缘<select id="edge"><option value="bottom">底边</option><option value="top">顶边</option><option value="left">左边</option><option value="right">右边</option></select></label>',
        '',"""
openButton.onclick=()=>reveal($('#speaker'),$('#edge').value);
$('#edge').onchange=()=>{if(isOpen)reveal($('#speaker'),$('#edge').value)};
for(const b of all('#sheet button'))b.onclick=()=>closeLayer(b.id==='dismiss'?'已返回':'输出 · '+b.textContent);
""")

    layer('dialog','确认对话框','点按 Apply，尝试成功和失败两条路径。失败时保留对话框。',
        '模拟快速回调。失败只显示行内错误与横抖，省略完整按钮换位。',
        'Apply','<div>Apply?</div><small id="message">Sound profile</small><div id="actions"><button class="box" id="cancel">Cancel</button><button class="box" id="ok">OK</button></div>',
        FAIL,"""
#sheet[data-edge=center]{inset:0 3.125cqw;height:fit-content;margin:auto;display:grid;text-align:center;gap:1.5625cqw}
#actions{display:flex;gap:1.5625cqw}#actions button{flex:1}
""","""
const bump=xTrack($('#ok'));
openButton.onclick=()=>{$('#message').textContent='Sound profile';reveal($('#cancel'),'center')};
$('#cancel').onclick=()=>closeLayer('已取消');
$('#ok').onclick=()=>{
  if($('#fail').checked){bump.set(0,.25,.45,-260);$('#message').textContent='Try again';say('提交失败 · 保留对话框')}
  else closeLayer('已应用');
};
""")
    layer('keyboard','临时编辑与软键盘','打开键盘，试用 Shift、123、退格与 OK。确认前只改预览。',
        '三排字符键，方向键按 DOM 顺序移动。保留单次 Shift、末端预览与返回丢弃。没有完整空间导航或外接键盘输入法。',
        'Edit','<div id="preview"></div><div id="keys"></div>','',"""
#sheet:has(#keys){padding:.78125cqw 1.5625cqw 0}
#preview{font:600 5.5cqw/1.3 monospace;padding:0 1.5625cqw;white-space:pre;border:var(--u) solid white;border-radius:1.5625cqw;overflow:hidden;text-overflow:clip}
#keys div{display:flex;gap:.78125cqw;margin-top:.78125cqw}
.lcd #keys button{flex:1 1 0;padding:0;border-radius:1.3cqw;justify-content:center;font:600 5.25cqw/1 Consolas,monospace;height:8.25cqw}
#keys #space{flex:4}#keys #switch,#keys #done{flex:1.5}#keys [aria-pressed=true]{text-decoration:underline}
""",r"""
const table=$('#keys'),preview=$('#preview');let saved='',buf='',shift=false,symbols=false;
function refresh(){
  preview.textContent=buf+'_';preview.scrollLeft=preview.scrollWidth;
  all('[data-char]').forEach(b=>b.textContent=shift?b.dataset.char.toUpperCase():b.dataset.char);
  $('#shift')?.setAttribute('aria-pressed',String(shift));
  say('编辑中 · '+Array.from(buf).length+' 个字符');
}
function build(){
  table.replaceChildren();
  const layout=symbols?['1234567890','-/:;()$&@',"=.,?!'\"#"]:['qwertyuiop','asdfghjkl','zxcvbnm'];
  function row(){return table.appendChild(document.createElement('div'))}
  function key(r,text,id,act){
    const b=document.createElement('button');b.textContent=text;
    if(id)b.id=id;else b.dataset.char=text;
    b.onclick=()=>{act();if(isOpen)refresh()};r.append(b);
  }
  layout.forEach((chars,i)=>{
    const r=row();
    if(i===2&&!symbols)key(r,'^','shift',()=>shift=!shift);
    for(const ch of chars)key(r,ch,'',()=>{buf+=shift?ch.toUpperCase():ch;if(/[a-z]/.test(ch))shift=false});
    if(i===2)key(r,'<','erase',()=>buf=Array.from(buf).slice(0,-1).join(''));
  });
  const r=row();key(r,symbols?'abc':'123','switch',()=>{symbols=!symbols;build();$('#switch').focus()});
  key(r,'space','space',()=>buf+=' ');
  key(r,'OK','done',()=>{saved=buf;openButton.textContent=Array.from(saved).slice(-12).join('')||'Edit';closeLayer('已提交 · '+(saved||'空'))});
}
openButton.onclick=()=>{buf=saved;shift=symbols=false;build();reveal($('#keys button'));refresh()};
""")

    show('toast','非模态消息替换','连续按 Save 或 Copy。提示在底部替换，底层按钮保持可操作。',
        '只演示短消息。每次更新有独立计时和退出清理。按钮行为只产生本地反馈。',
        '<div id="choices"><button class="box">Save</button><button class="box">Copy</button></div><div id="messages" aria-live="polite"></div>','',
        """
#choices{display:flex;gap:1.5625cqw;transform:translateY(-5cqw)}#messages{position:absolute;inset:0;pointer-events:none}
#messages small{border:var(--u) solid white;border-radius:var(--r);padding:1.5625cqw 4.6875cqw;position:absolute;bottom:3.125cqw;left:50%;translate:-50% 0;white-space:nowrap;background:black}
""","""
let current=null,index=0;
function notify(text){
  current?.close();const n=document.createElement('small');n.textContent=text+' '+(++index);$('#messages').append(n);
  const slide=yTrack(n),away=n.offsetHeight/screenUnit()+5;slide.jump(away);slide.set(0,.39,.85);
  const entry={close(){
    clearTimeout(timer);if(current===entry){current=null;say('提示已关闭')}
    slide.set(away,.39,.85,0,()=>n.remove());
  }};
  current=entry;const timer=setTimeout(()=>entry.close(),2000);
  say('当前 · '+n.textContent);
}
all('#choices button').forEach((b,i)=>b.onclick=()=>notify(i?'Copied':'Saved'));say('等待操作');
""")
