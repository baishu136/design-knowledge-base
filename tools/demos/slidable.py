"""Standalone behavioural reconstruction, drawn with HTML and CSS."""
def install(studies):
    studies['flutter-slidable.component.action-row']=dict(title='侧滑操作行',
      hint='向左拖动消息。点半程，再切换四种布局，比较操作按钮的起点、宽度和覆盖关系。',
      diff='独立 HTML，仅比较水平 LTR 右侧非删除面板。固定三个等权操作，采用自选配色。半程暂停、浏览器速度阈值和重定向是示例设计。未模拟 Flutter 手势竞争、滚动通知和真实业务操作。',
      html="""
<div class="stage"><section id="rowStudy" aria-label="滑动布局对照">
<div id="modes"><button id="behind">固定</button><button id="stretch">伸展</button><button id="scroll">整组</button><button id="drawer">抽屉</button></div>
<div id="mail">
<div id="cmds" inert>
<button aria-label="收藏"><svg viewBox="0 0 24 24"><path d="M6 4H18V21L12 17L6 21Z"/></svg>收藏</button>
<button aria-label="稍后"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 6V12L16 15"/></svg>稍后</button>
<button aria-label="归档"><svg viewBox="0 0 24 24"><path d="M3 4H21V9H3ZM5 9V20H19V9M10 13H14"/></svg>归档</button>
</div>
<div id="front" tabindex="0" role="button" aria-controls="cmds" aria-expanded="false" aria-label="滑动或用左右方向键开关操作">
<div class="avatar">N</div><div><strong>北岸设计组</strong><small>已更新本周的设计稿</small></div><time>09:42</time>
</div></div>
<div id="scale"><span></span></div><output id="metric"></output>
</section></div>
<div class="tools"><button id="openRow">展开</button><button id="halfRow">半程</button><button id="closeRow">收起</button></div>""",
      css="""
.stage{grid-template-columns:minmax(0,1fr);overflow:hidden}
#rowStudy{width:min(100%,376px);font-family:system-ui;container-type:inline-size}
#modes{display:flex;padding:4px;background:#262836;border-radius:12px;gap:2px;margin-bottom:22px}
#modes button{flex:1;min-width:0;min-height:30px;font-size:13px;border:0;background:transparent;color:#bdc4d0;border-radius:8px;padding:4px;box-shadow:none}
#modes button[aria-pressed=true]{background:#494f64;color:#fff}
#mail{height:86px;position:relative;overflow:hidden;border-radius:16px;background:#20232a}
#front,#cmds,#cmds button{position:absolute;right:0;top:0;height:100%}
#cmds{width:50%;overflow:hidden}
#cmds button{border:0;min-width:0;border-radius:0;padding:0;font:550 min(4cqw,12px) system-ui;color:white;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;overflow:hidden;white-space:nowrap;box-shadow:none}
#cmds button:nth-child(1){background:#147971}#cmds button:nth-child(2){background:#bb5a22}#cmds button:nth-child(3){background:#6651b6}
#cmds button:hover{filter:brightness(1.1)}#cmds svg{width:21px;height:21px;fill:none;stroke:white;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#front{width:100%;display:flex;align-items:center;padding:0 4.5cqw;gap:3.4cqw;box-sizing:border-box;color:#192532;background:#f5f8fa;user-select:none;cursor:grab}
#front:active{cursor:grabbing}#front:focus-visible,#cmds button:focus-visible{outline:3px solid #94bbec;outline-offset:-4px}
.avatar{display:grid;place-items:center;width:12cqw;aspect-ratio:1;border-radius:50%;font:700 6cqw Georgia;background:#d6e1fe;color:#385385}
#front strong{font-size:min(5cqw,16px)}#front small{display:block;font-size:min(4cqw,13px);color:#626d79;margin-top:5px}
#front time{font:12px monospace;margin-left:auto;color:#657080}
#scale{height:3px;width:50%;margin:14px 0 8px auto;background:#393c49;display:flex;justify-content:end}
#scale span{display:block;height:100%;background:#93b7fc}#metric{display:block;text-align:right;font-size:12px;color:#a1a9b9}
""",js="""
;(()=>{
 const row=$('#mail'),face=$('#front'),actions=$('#cmds'),modes=[...$('#modes').children];
 let mode='behind',p=0,grab=null,frame=0,chosen='';
 const bounded=x=>Math.min(1,Math.max(0,x));
 function paint(t){
   p=bounded(t);row.dataset.progress=p.toFixed(4);row.dataset.mode=mode;
   face.style.transform='translateX('+(-50*p)+'%)';face.setAttribute('aria-expanded',p===1);
   actions.inert=p<1;
   [...actions.children].forEach((n,j)=>{
     const width=mode==='stretch'?p/3:1/3,b=j/3;
     const x=mode==='stretch'?1-p+b*p:mode==='scroll'?1-p+b:mode==='drawer'?1-p+b*p:b;
     n.style.width=width*100+'%';n.style.left=x*100+'%';
   });
   $('#scale span').style.width=p*100+'%';
   $('#metric').textContent='面板 '+Math.round(p*100)+'% · 整行 '+Number((p*50).toFixed(1))+'%';
   say(chosen||modes.find(n=>n.id===mode).textContent+' · '+(p===1?'已展开':p===0?'已收起':'展开 '+Math.round(p*100)+'%'));
 }
 function choose(id){
   mode=id;chosen='';for(const n of modes)n.setAttribute('aria-pressed',n.id===id);paint(p);
 }
 function moveTo(dest,action=''){
   cancelAnimationFrame(frame);chosen=action;grab=null;
   const start=p,duration=ms(200),clock=performance.now();
   if(!duration||start===dest)return paint(dest);
   // Sample the CSS ease curve as common progress for all four layouts.
   function tick(now){
     const t=bounded((now-clock)/duration);
     let lo=0,hi=1;
     for(let i=0;i<16;i++){
       const z=(lo+hi)/2;
       if(.75*z*(1-z)+z*z*z<t)lo=z;else hi=z;
     }
     const s=(lo+hi)/2,k=.3*s*(1-s)*(1-s)+3*s*s*(1-s)+s*s*s;
     paint(t===1?dest:start+(dest-start)*k);
     if(t<1)frame=requestAnimationFrame(tick);
   }
   frame=requestAnimationFrame(tick);
 }
 for(const n of modes)n.onclick=()=>choose(n.id);
 $('#openRow').onclick=()=>moveTo(1);$('#closeRow').onclick=()=>moveTo(0);$('#halfRow').onclick=()=>moveTo(.5);
 for(const n of actions.children)n.onclick=()=>{face.focus();moveTo(0,'已模拟'+n.getAttribute('aria-label'))};
 drag(face,e=>{cancelAnimationFrame(frame);chosen='';grab={x:e.clientX,start:p,at:e.timeStamp,last:e.timeStamp,v:0,prev:e.clientX,width:row.getBoundingClientRect().width}},
   e=>{if(!grab)return;
    grab.v=(grab.prev-e.clientX)/Math.max(1,e.timeStamp-grab.last);grab.prev=e.clientX;grab.last=e.timeStamp;
    paint(grab.start+2*(grab.x-e.clientX)/grab.width);
   },(e,cancel)=>{
    if(!grab)return;
    const speed=e.timeStamp-grab.last>85?0:grab.v;
    const open=cancel?grab.start>=.5:Math.abs(speed)>.45?speed>0:p>=grab.start?p>=.5:p>.5;
    moveTo(open?1:0);
   });
 face.onkeydown=e=>{
   if(!['ArrowLeft','ArrowRight','Escape','Enter',' '].includes(e.key))return;
   e.preventDefault();moveTo(e.key==='ArrowLeft'?1:['Enter',' '].includes(e.key)?Number(p<1):0);
 };
 window.addEventListener('message',event=>{
   if(event.source!==parent||event.data?.type!=='slidable-mode')return;
   const target=modes[Number(event.data.code)-8701];
   if(target)choose(target.id);
 });
 choose('behind');
})();
""")
