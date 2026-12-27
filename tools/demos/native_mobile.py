"""Independent browser studies of two native interactions. No external assets."""
def install(studies):
    studies['fluid-slider-android.component.fluid-slider']=dict(title='液滴数值滑条',
        hint='按住底条拖动，松开回落。可切换悬浮读数、试播横拖，或用方向键微调。',
        diff='独立 SVG 几何重写，固定 336×140 逻辑坐标。插值按 Android 14 参考曲线计算。示例重触发时只保留最新时钟，增强键盘支持，自动横拖节奏由示例设定。未模拟 Android 事件拦截与系统阴影。',
        html="""
<div class="stage"><div id="fluidStudy">
<svg viewBox="0 0 336 140" aria-hidden="true">
<rect y="84" width="336" height="56" rx="2" fill="#6168e7"/>
<g font-size="12" font-family="system-ui" dominant-baseline="central">
<text fill="white" x="8" y="112">0</text><text fill="white" text-anchor="end" x="328" y="112">100</text>
<g id="drop"><g fill="#6168e7" id="neck"><path id="bridge"/><circle id="rim" r="28"/></g>
<circle id="label" r="23" fill="white"/><text id="reading" text-anchor="middle" fill="black">50</text></g>
</g></svg>
<div id="trackHit" role="slider" tabindex="0" aria-label="数值" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"></div>
</div></div><div class="tools"><button id="lift" aria-pressed="false">抬起</button><button id="trace">演示横拖</button><button id="centerDrop">居中</button></div>""",
        css="""
.stage{grid-template-columns:minmax(0,1fr);overflow:hidden}
#fluidStudy{position:relative;width:min(100%,336px);padding:0;user-select:none}
#fluidStudy svg{display:block;width:100%;height:auto;overflow:visible}
#trackHit{position:absolute;inset:60% 0 0;cursor:ew-resize;touch-action:none;outline-offset:5px}
#trackHit:focus-visible{outline:2px solid #939cff}#lift[aria-pressed=true]{background:#6168e7;color:white}
""",js="""
;(()=>{
const hit=$('#trackHit'),switcher=$('#lift'),rise=61.6;
let value=.5,height=0,held=false,lastX=null,vertical=0,horizontal=0;
function paint(){
 const r=28,R=700,top=112-height,d=784-top;
 $('#drop').setAttribute('transform','translate('+(28+280*value)+' 0)');
 for(const name of ['#rim','#label'])$(name).setAttribute('cy',top);
 $('#reading').setAttribute('y',top);
 const number=Math.trunc(value*100+1e-7);
 $('#reading').textContent=number;hit.setAttribute('aria-valuenow',number);
 const visible=d>R-r&&d<=840;
 $('#neck').style.display=visible?'':'none';
 hit.dataset.height=height.toFixed(3);
 if(!visible)return;
 // Evaluate one side in coordinates relative to the vertical axis, then mirror it.
 const angle=c=>Math.acos(Math.max(-1,Math.min(1,c))),phase=Math.min(1,height/rise);
 const outer=angle((R-r)/d),overlap=d<R+r;
 const a=overlap?angle((R*R+d*d-r*r)/(2*R*d)):0;
 const b=overlap?angle((r*r+d*d-R*R)/(2*r*d)):0;
 const base=a+(outer-a)*(.25-.15*phase),cap=(Math.PI-b)*.6+outer*.4;
 const bx=R*Math.sin(base),rawY=784-R*Math.cos(base),by=rawY-Math.abs(rawY-84)*phase+1;
 const tx=r*Math.sin(cap),ty=top-r*Math.cos(cap);
 const k=Math.min(.4*2.4,Math.hypot(bx-tx,rawY-ty)/(R+r))*Math.min(1,2*d/(R+r));
 const p=bx-R*k*Math.cos(base),q=by-R*k*Math.sin(base),u=tx+r*k*Math.cos(cap),w=ty+r*k*Math.sin(cap);
 $('#bridge').setAttribute('d',['M',bx,by+2,'V',by,'C',p,q,u,w,tx,ty,'L',0,top,-tx,ty,'C',-u,w,-p,q,-bx,by,'V',by+2,'Z'].join(' '));
}
function announce(){say($('#reading').textContent+' / 100 · '+(held?'悬浮':'收起'))}
function lift(open){
 cancelAnimationFrame(vertical);held=open;switcher.setAttribute('aria-pressed',open);
 switcher.textContent=open?'放下':'抬起';
 const from=height,to=open?rise:0,start=performance.now(),duration=ms(400);
 function tick(now){
   const t=duration?Math.min(1,Math.max(0,(now-start)/duration)):1,u=t-1;
   const eased=open?1+u*u*(3*u+2):.5-.5*Math.cos(t*Math.PI);
   height=from+(to-from)*eased;paint();if(t<1)vertical=requestAnimationFrame(tick);
 }
 tick(start);announce();
}
function set(v){value=Math.min(1,Math.max(0,v));paint();announce()}
const local=e=>{const rect=hit.getBoundingClientRect();return (e.clientX-rect.left)*336/rect.width};
drag(hit,e=>{
 cancelAnimationFrame(horizontal);lastX=local(e);
 if(Math.abs(lastX-28-280*value)>28)set((lastX-28)/280);
 lift(true);
},e=>{if(lastX!==null){const x=local(e);set(value+(x-lastX)/280);lastX=x}},
()=>{lastX=null;lift(false)});
switcher.onclick=()=>{cancelAnimationFrame(horizontal);lift(!held)};
$('#centerDrop').onclick=()=>{cancelAnimationFrame(horizontal);set(.5);lift(false)};
hit.onkeydown=e=>{
 const dest={Home:0,End:1,ArrowLeft:value-.01,ArrowRight:value+.01,ArrowDown:value-.01,ArrowUp:value+.01};
 if(!Object.hasOwn(dest,e.key))return;
 e.preventDefault();cancelAnimationFrame(horizontal);set(dest[e.key]);if(!held)lift(true)
};
hit.onkeyup=hit.onblur=()=>{if(lastX===null)lift(false)};
$('#trace').onclick=()=>{
 cancelAnimationFrame(horizontal);lift(true);
 const start=performance.now(),duration=ms(1450),from=value;
 function sweep(now){
   const t=duration?Math.min(1,(now-start)/duration):1;
   const mix=(a,b,q)=>a+(b-a)*(.5-.5*Math.cos(q*Math.PI));
   set(t<.43?mix(from,.88,t/.43):mix(.88,.18,(t-.43)/.57));
   if(t<1)horizontal=requestAnimationFrame(sweep);else lift(false);
 }
 sweep(start);
};
set(.5);
})();
""")
    studies['paper-onboarding.component.intro-pages']=dict(title='扩散式引导分页',
        hint='左右滑动或点分页圆环。先看背景圆心，再看图标放大和新旧文字交替。',
        diff='使用 Demo 三组背景色，独立绘制图标与图文。以 420pt 宽为基准缩放，CSS 圆形裁切近似 Core Animation，位移按居中约束推导，未运行 UIKit。浏览器自定滑动阈值和快速切换清理策略，补充减少动态与键盘入口。',
        html="""
<div class="stage"><section id="paper" aria-label="漫游指南" tabindex="0">
<div id="flood"></div><div id="stories"></div><div id="pager" role="group" aria-label="分页"></div>
</section></div>
<div class="tools"><button id="paperPrev">上一页</button><button id="paperNext">下一页</button><button id="paperReplay">回到首页</button></div>""",
        css="""
.stage{grid-template-columns:minmax(0,1fr);overflow:hidden}
#paper{width:min(100%,270px);aspect-ratio:420/470;container-type:inline-size;border-radius:21px;overflow:hidden;position:relative;color:#fff;touch-action:pan-y;user-select:none;outline-offset:3px;font-family:system-ui}
#stories,#flood,.story{position:absolute;inset:0;pointer-events:none}
#stories{bottom:12.857cqw}.story{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.story svg{width:44.76cqw;height:44.76cqw;overflow:visible}
.story strong{display:block;margin:11.9cqw 0 2.38cqw;font:700 8.57cqw/1.1 system-ui;letter-spacing:.035em;color:white}
.story small{display:block;font:500 max(11px,3.33cqw)/1.4 system-ui;color:white}
#pager{position:absolute;left:50%;bottom:7.619cqw;opacity:.4;display:flex;align-items:center;gap:4.762cqw;height:7.143cqw;width:27.619cqw;margin-left:-13.81cqw}
#pager .point{min-width:0;min-height:0;flex-shrink:0;display:grid;place-items:center;padding:0;margin:0;border:.714cqw solid white;border-radius:50%;background:transparent;color:white;box-shadow:none;box-sizing:border-box;cursor:pointer;position:relative}
#pager .point:after{content:'';position:absolute;inset:-2cqw;border-radius:50%}
#pager .point svg{width:80%;height:80%;display:block}
""",js="""
;(()=>{
const board=$('#paper'),strip=$('#pager'),flood=$('#flood'),stories=$('#stories');
const pages=[
 ['启程','标记想去的地方','rgb(40% 56% 71%)','<circle cx="60" cy="60" r="40"/><path d="M60 11v9M60 100v9M11 60h9M100 60h9M77 37L68 66L43 83L52 54Z"/><circle cx="60" cy="60" r="3" fill="white"/>'],
 ['探索','沿着小路，发现新风景','rgb(40% 69% 71%)','<circle cx="85" cy="33" r="12"/><path d="M7 94L44 28L81 94H7M67 69L78 53L109 94H80M32 50L43 58L54 47M24 105H93"/>'],
 ['收藏','留下旅途中喜欢的瞬间','rgb(61% 56% 74%)','<rect x="13" y="28" width="94" height="68" rx="12"/><path d="M33 28L42 17H76L85 28M24 41H33M93 41H95"/><circle cx="60" cy="62" r="22"/><path d="M49 62A11 11 0 0 1 60 51"/>']
];
const icon=i=>'<svg viewBox="0 0 120 120" aria-hidden="true" stroke="white" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round">'+pages[i][3]+'</svg>';
let current=-1,ticket=0,active,leaving,anchor;
const dots=pages.map((data,i)=>{
 const n=document.createElement('button');n.className='point';n.setAttribute('aria-label',data[0]);n.innerHTML=icon(i);
 n.onclick=()=>go(i);strip.append(n);return n;
});
function go(i){
 if(i===current||i<0||i>=pages.length)return;
 const prior=current,serial=++ticket,animate=prior>=0&&!motion.matches;
 const target=dots[i],rect=target.getBoundingClientRect(),box=board.getBoundingClientRect();
 const x=(rect.left+rect.width/2-box.left)*board.clientWidth/box.width;
 const y=(rect.top+rect.height/2-box.top)*board.clientHeight/box.height;
 const scale=board.clientWidth/420,ink=pages[i][2];
 current=i;board.dataset.index=i;
 flood.getAnimations().forEach(a=>a.cancel());
 if(prior>=0)board.style.backgroundColor=pages[prior][2];
 flood.style.backgroundColor=ink;flood.hidden=false;
 const commit=()=>{if(serial===ticket){board.style.backgroundColor=ink;flood.hidden=true}};
 if(animate){
  const circle=r=>'circle('+r+'px at '+x+'px '+y+'px)';
  const end=1.5*Math.max(board.clientWidth,board.clientHeight);
  const a=flood.animate([{clipPath:circle(scale)},{clipPath:circle(end)}],{duration:500,easing:'ease-in'});
  a.onfinish=commit;
 }else commit();
 if(leaving)leaving.remove();
 if(active){
  leaving=active;const old=leaving;
  old.setAttribute('aria-hidden','true');
  const opacity=getComputedStyle(old).opacity;
  for(const n of [old,...old.children])n.getAnimations().forEach(a=>a.cancel());
  if(!animate)old.remove();else{
   const out=old.animate([{opacity},{opacity:0}],{duration:200,easing:'ease-out',fill:'forwards'});
   out.onfinish=()=>old.remove();
   [...old.children].forEach((node,j)=>node.animate([{transform:'none'},{transform:'translateY('+((j?-47.5:-62.5)*scale)+'px)'}],{duration:200,easing:'ease-out'}));
  }
 }
 active=document.createElement('div');active.className='story';
 active.innerHTML=icon(i)+'<strong>'+pages[i][0]+'</strong><small>'+pages[i][1]+'</small>';
 stories.append(active);
 if(animate){
  active.animate([{opacity:0},{opacity:1}],{duration:800,easing:'ease-out'});
  [...active.children].forEach((node,j)=>node.animate([{transform:'translateY('+((j?42.5:67.5)*scale)+'px)'},{transform:'none'}],{duration:800,easing:'ease-out'}));
 }
 strip.style.transition=animate?'transform 700ms ease-in-out':'none';
 strip.style.transform='translateX('+((1-i)*10)+'cqw)';
 dots.forEach((point,j)=>{
  const selected=j===i;
  point.setAttribute('aria-current',selected?'step':'false');
  point.style.transition=animate?'width 350ms ease-out,height 350ms ease-out,background-color 350ms ease-in-out':'none';
  point.style.height=point.style.width=(selected?44:16)/4.2+'cqw';
  if(selected||j===prior)point.style.backgroundColor=j===prior&&prior<i?'white':'transparent';
  point.firstChild.style.transition=animate?'opacity 350ms ease-in-out':'none';point.firstChild.style.opacity=selected?1:0;
 });
 $('#paperPrev').disabled=i===0;$('#paperNext').disabled=i===2;
 say((i+1)+' / 3 · '+pages[i][0]);
}
board.addEventListener('pointerdown',e=>{if(e.button!==0||e.target.closest('button'))return;anchor=e;board.setPointerCapture(e.pointerId)});
board.addEventListener('pointercancel',()=>anchor=null);
board.addEventListener('pointerup',e=>{
 if(!anchor||e.pointerId!==anchor.pointerId)return;const dx=e.clientX-anchor.clientX,dy=e.clientY-anchor.clientY;anchor=null;
 if(Math.abs(dx)>Math.max(30,Math.abs(dy)))go(current-Math.sign(dx));
});
board.onkeydown=e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();go(current+(e.key==='ArrowRight'?1:-1))}};
$('#paperPrev').onclick=()=>go(current-1);$('#paperNext').onclick=()=>go(current+1);$('#paperReplay').onclick=()=>go(0);
go(0);
})();
""")
