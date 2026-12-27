"""Independent offline reconstructions. No third-party scripts or images."""
def install(studies):
    studies['embla-carousel.component.snap-rail']=dict(
        title='吸附式轮播轨道',hint='向左拖动翻页，也可按方向键。首尾向外拉动，松开观察阻尼。',
        diff='固定三个等宽页，使用上游步频与阻尼计算重写。简化甩动采样和目标选择，按钮模拟外拖。未实现循环、自动焦点滚动与变宽页。卡面配色为示例自选。',
        html="""
<div class="stage"><section id="rail" tabindex="0" aria-label="风景轮播，左右方向键切换">
 <div id="belt"></div><div id="dots" aria-hidden="true"></div></section></div>
<div class="tools"><button id="back">上一页</button><button id="forward">下一页</button><button id="pull">外拉</button></div>""",
        css="""
.stage{overflow:hidden;grid-template-columns:minmax(0,1fr)}
#rail{width:min(100%,352px);touch-action:pan-y;cursor:grab;user-select:none;overflow:hidden;outline-offset:3px;border-radius:18px}
#rail:active{cursor:grabbing}#belt{display:flex;width:100%}#belt article{flex:0 0 100%;min-width:0;padding:0 5px;box-sizing:border-box}
#belt figure{position:relative;border-radius:18px;overflow:hidden;margin:0;isolation:isolate;aspect-ratio:1.62;background:var(--sky);color:var(--land)}
#belt svg{display:block;width:100%;height:100%;position:absolute;inset:0;z-index:-1}
#belt strong{display:block;font:600 clamp(20px,4vw,29px)/1.1 Georgia,serif;margin:7px 20px}
#belt small{display:block;padding:18px 20px 0;letter-spacing:.14em;font:11px monospace}
#dots{display:flex;gap:6px;justify-content:center;padding:15px 0 4px}#dots i{height:4px;border-radius:2px;width:15px;background:#727484}#dots i.on{background:#ffb97c}
""",js="""
;(()=>{
const rail=$('#rail'),belt=$('#belt'),dots=$('#dots');
for(const [i,[title,sky,land,sun]] of [['Sandstone','#ffca96','#713235','#ff7546'],['Glacier','#aee6fa','#213d65','#fffad4'],['Pine Valley','#c4e1ad','#174d49','#e8f890']].entries()){
  const n=document.createElement('article');
  n.innerHTML='<figure style="--sky:'+sky+';--land:'+land+'"><small>0'+(i+1)+' / LANDSCAPES</small><strong>'+title+'</strong><svg aria-hidden="true" viewBox="0 0 340 210" preserveAspectRatio="none"><circle cx="'+(254-i*13)+'" cy="76" r="42" fill="'+sun+'"/><g fill="currentColor"><path opacity=".32" d="M0 131L92 93L162 124L240 80L340 122V210H0Z"/><path opacity=".6" d="M0 146Q75 91 180 145T340 135V210H0Z"/><path d="M0 176Q80 214 179 160T340 123V210H0Z"/></g></svg></figure>';
  belt.append(n);dots.append(document.createElement('i'));
}
let x=0,prev=0,v=0,target=0,index=0,span=rail.clientWidth,duration=25,friction=.68,holding=false,pressed=null,raf=0,last=0,carry=0,timer;
const clamp=(n,min,max)=>Math.min(max,Math.max(min,n)),step=1000/60;
function draw(px){belt.style.transform='translate3d('+px+'px,0,0)'}
function mark(){
  rail.dataset.index=index;$('#back').disabled=index===0;$('#forward').disabled=index===2;
  [...dots.children].forEach((dot,i)=>{dot.classList.toggle('on',i===index);belt.children[i].setAttribute('aria-hidden',i!==index)});
  say('第 '+(index+1)+' / 3 页');
}
function update(){
  const edge=n=>clamp(n,-2*span,0);
  if(edge(x)!==x&&edge(target)!==target){
    const gap=target-x;
    target-=gap*clamp(Math.abs(x-edge(x))/(span*.5),.1,.99);
    if(!holding&&Math.abs(gap)<span*.1){target=edge(target);duration=25;friction=.68}
  }
  prev=x;v=(v+(target-x)/duration)*friction;x+=v;
}
function frame(now){
  carry+=last?Math.min(100,now-last):step;last=now;
  while(carry>=step){update();carry-=step}
  const rendered=prev+(x-prev)*carry/step;
  draw(rendered);
  if(!holding&&Math.abs(target-rendered)<.001&&Math.abs(v)<.001&&target<=0&&target>=-2*span){
    x=prev=target;v=raf=last=carry=0;draw(x);rail.dataset.rest='true';return;
  }
  raf=requestAnimationFrame(frame);
}
function run(){
  rail.dataset.rest='false';
  if(motion.matches){cancelAnimationFrame(raf);raf=last=carry=v=0;x=prev=target;draw(x);rail.dataset.rest='true';return}
  if(!raf)raf=requestAnimationFrame(frame);
}
function select(i,raw=0){
  clearTimeout(timer);holding=false;pressed=null;index=clamp(i,0,2);
  const distance=Math.abs(-span*index-target),f=distance&&Math.abs(raw)>distance?1-distance/Math.abs(raw):0;
  duration=25-10*f;friction=.68+f/50;target=-index*span;mark();run();
}
function hold(){clearTimeout(timer);holding=true;v=0;target=x;duration=.75;friction=.3}
drag(rail,e=>{hold();pressed={x:e.clientX,t:e.timeStamp,from:e.clientX,last:e.timeStamp}},
 e=>{if(!pressed)return;
 const dx=e.clientX-pressed.x;target+=dx*span/rail.getBoundingClientRect().width;pressed.x=e.clientX;pressed.last=e.timeStamp;
 if(e.timeStamp-pressed.t>170){pressed.t=e.timeStamp;pressed.from=e.clientX}
 run()},
 (e,cancel)=>{if(!pressed)return;
 const velocity=(pressed.x-pressed.from)/Math.max(1,e.timeStamp-pressed.t);
 const force=e.timeStamp-pressed.last<=170&&Math.abs(velocity)>.1?velocity*(e.pointerType==='mouse'?300:400):0;
 const next=Math.abs(force)>=clamp(span*.2,50,225)?index-Math.sign(force):Math.round(-(target+force)/span);
 select(cancel?index:next,force)});
$('#forward').onclick=()=>select(index+1);$('#back').onclick=()=>select(index-1);
$('#pull').onclick=()=>{
 const end=index===2?2:0;select(end);
 if(motion.matches)return;
 hold();const start=performance.now();
 function pull(){if(!holding)return;target+=(end?-1:1)*span*.075;run();
 if(performance.now()-start<300)timer=setTimeout(pull,25);else select(end)}
 pull();
};
rail.onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();select(index+(e.key==='ArrowRight'?1:-1))}};
new ResizeObserver(()=>{if(span!==rail.clientWidth){span=rail.clientWidth;select(index)}}).observe(rail);
select(0);
})();
""")
    studies['panzoom.component.zoom-viewport']=dict(
        title='焦点缩放视窗',hint='在图内滚轮缩放或拖动平移。定点放大时观察橙色圆心，点击复位还原。',
        diff='示例使用原创 SVG 路线作为 HTML 层内容。实现滚轮、单指、按钮及复位，无多指、contain 或 SVG 元素本身的原点分支。定点按钮用六个滚轮步长显示同一锚点。',
        html="""
<div class="stage"><div id="windowMap" tabindex="0" aria-label="路线图。用加减键缩放、方向键平移、零键复位">
<div id="layerMap"><svg viewBox="0 0 360 220" aria-hidden="true" preserveAspectRatio="none">
<defs><pattern id="tile" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M0 0H36V36H0Z" fill="#eee7d3" stroke="#fffaf1" stroke-width="4"/></pattern></defs>
<path fill="url(#tile)" d="M0 0H360V220H0Z"/><path d="M307 -10Q195 90 272 144T248 240H360V0Z" fill="#94d4eb"/>
<path d="M0 144H100V220H0ZM116 20H175V72H116Z" fill="#a6d1a0"/>
<path d="M-10 65L134 126L360 172M40 220L180 0" stroke="#fffaf1" stroke-width="10" fill="none"/>
<path d="M42 181H128V107L252 66" stroke="#153d56" stroke-linejoin="round" stroke-width="5" fill="none"/>
<circle cx="42" cy="181" r="7" fill="#153d56" stroke="white" stroke-width="3"/>
<circle id="pin" cx="252" cy="66" r="10" fill="#f65d36" stroke="white" stroke-width="4"/>
<text x="168" y="55" fill="#173b56" font-size="12" font-weight="700">Pier 07</text></svg></div>
<output id="pct"></output></div></div>
<div class="tools"><button id="minusView" aria-label="缩小">−</button><button id="plusView" aria-label="放大">＋</button><button id="focusPoint">定点放大</button><button id="homeView">复位</button></div>""",
        css="""
.stage{grid-template-columns:minmax(0,1fr);overflow:hidden}
#windowMap{position:relative;border-radius:16px;overflow:hidden;width:min(100%,360px);aspect-ratio:360/220;touch-action:none;cursor:grab;background:#2c3943;user-select:none}
#windowMap:active{cursor:grabbing}#layerMap,#layerMap svg{width:100%;height:100%;display:block;transform-origin:50% 50%}
#pct{position:absolute;left:12px;top:12px;background:#123142;color:white;padding:6px 10px;border-radius:7px;font:600 13px monospace;pointer-events:none}
""",js="""
const viewportMap=$('#windowMap'),layerMap=$('#layerMap');
let scaleMap=1,panX=0,panY=0,grab;
function paintMap(animate){
 layerMap.style.transition=animate&&!motion.matches?'transform 200ms ease-in-out':'none';
 layerMap.style.transform='scale('+scaleMap+') translate('+panX+'px,'+panY+'px)';
 viewportMap.dataset.scale=scaleMap;
 $('#pct').textContent=Math.round(scaleMap*100)+'%';
 $('#plusView').disabled=$('#focusPoint').disabled=scaleMap>=4;
 $('#minusView').disabled=scaleMap<=.125;
 say('当前倍率 '+scaleMap.toFixed(2)+' ×');
}
function magnify(exponent,q){
 const to=Math.max(.125,Math.min(4,scaleMap*Math.exp(exponent)));
 if(q){panX+=q.x*(1/to-1/scaleMap);panY+=q.y*(1/to-1/scaleMap)}
 scaleMap=to;paintMap(!q);
}
function localPoint(e){
 const r=viewportMap.getBoundingClientRect();
 return {x:((e.clientX-r.left)/r.width-.5)*viewportMap.clientWidth,y:((e.clientY-r.top)/r.height-.5)*viewportMap.clientHeight};
}
viewportMap.addEventListener('wheel',e=>{
 if(e.ctrlKey||e.metaKey)return;
 e.preventDefault();magnify((e.deltaY||e.deltaX)<0?.3/3:-.3/3,localPoint(e));
},{passive:false});
drag(viewportMap,e=>{grab=localPoint(e)},e=>{if(!grab)return;
 const now=localPoint(e);panX+=(now.x-grab.x)/scaleMap;panY+=(now.y-grab.y)/scaleMap;grab=now;paintMap(false);
},()=>{grab=null});
$('#plusView').onclick=()=>magnify(.3);$('#minusView').onclick=()=>magnify(-.3);
$('#focusPoint').onclick=()=>magnify(.6,{x:viewportMap.clientWidth*.2,y:-viewportMap.clientHeight*.2});
$('#homeView').onclick=()=>{panX=panY=0;scaleMap=1;paintMap(true)};
viewportMap.onkeydown=e=>{
 const key=e.key;
 if(key==='+'||key==='=')magnify(.3);else if(key==='-')magnify(-.3);else if(key==='0')$('#homeView').click();
 else if(['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(key)){
 panX+=((key==='ArrowRight')-(key==='ArrowLeft'))*18/scaleMap;
 panY+=((key==='ArrowDown')-(key==='ArrowUp'))*18/scaleMap;paintMap(false);
 }else return;
 e.preventDefault();
};
paintMap(false);
""")
