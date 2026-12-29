"""Self-contained browser studies, no upstream scripts or artwork."""
def install(studies):
    studies['driver-js.component.guided-spotlight']=dict(title='分步聚焦提示',
        hint='切换步骤，观察遮罩和说明卡的节奏。点击「受阻提示」查看轻摇，Esc 可退出。',
        diff='独立实现，仅在固定小面板中演示两步引导。保留逐帧更新与半程换卡，省略跨窗口滚动、DOM 遮挡处理和宿主焦点陷阱。受阻由按钮模拟，减少动态时保留原位外圈反馈。',
        html="""
<div class="stage"><div id="tourDemo">
 <div id="workspace">
  <div id="barDemo"><strong id="draftTitle">周报草稿 <span>⌄</span></strong><strong id="publishDemo">分享 ↗</strong></div>
  <div class="chartLabel">本周访问</div><div class="totalDemo">12,864 <b>+18%</b></div>
  <svg viewBox="0 0 320 88" aria-hidden="true"><path fill="#dfdcfa" d="M0 76L46 50L78 64L124 29L170 48L215 17L267 36L320 4V88H0Z"/><path fill="none" stroke="#6553c0" stroke-width="3" d="M0 76L46 50L78 64L124 29L170 48L215 17L267 36L320 4"/></svg>
  <div class="week">MON　 TUE　 WED　 THU　 FRI　 SAT　 SUN</div>
 </div>
 <svg id="veil" aria-hidden="true"><path fill="black" fill-opacity=".7" fill-rule="evenodd"/></svg>
 <div id="coach" role="status"><div id="tipBody"><b></b><p></p></div><div id="stepCount"></div></div>
</div></div>
<div class="tools"><button id="stepTour">下一步</button><button id="warnTour">受阻提示</button><button id="quitTour">退出</button></div>""",
        css="""
.stage{grid-template-columns:minmax(0,1fr);overflow:hidden}
#tourDemo{width:min(100%,370px);height:258px;position:relative;overflow:hidden;border-radius:15px;background:#fcfcff;font-family:system-ui;color:#282538;container-type:inline-size}
#workspace{padding:21px 20px}#barDemo{display:flex;align-items:center;justify-content:space-between}
#draftTitle{font-size:15px;line-height:24px}#draftTitle span{color:#807b97}
#publishDemo{background:#6553c0;color:white;font:600 13px/1.4 system-ui;border-radius:7px;padding:9px 12px}
.chartLabel{color:#756f83;margin-top:27px;font-size:12px}.totalDemo{font:bold 24px system-ui}.totalDemo b{font:600 12px system-ui;color:#0b8662}
#workspace svg{width:100%;height:83px;display:block}.week{font:2.95cqw monospace;text-align:center;color:#625874;white-space:nowrap}
#veil{width:100%;height:100%;position:absolute;inset:0;pointer-events:none}
#coach{position:absolute;top:89px;box-sizing:border-box;width:min(250px,92%);padding:15px;background:#fff;color:#2d2d2d;border-radius:5px;font-family:"Helvetica Neue",Inter,system-ui,sans-serif}
#coach:before{content:"";position:absolute;left:var(--arrow);top:-7px;border:7px solid transparent;border-top:0;border-bottom:7px solid white}
#tipBody b{display:block;font-size:19px;line-height:1.5;font-weight:700}#tipBody p{margin:5px 0 14px;font-size:14px;line-height:1.45;color:#2d2d2d}
#stepCount{color:#777484;font-size:12px;text-align:right}
""",js="""
;(()=>{
 const area=$('#tourDemo'),veil=$('#veil'),coach=$('#coach'),targets=[$('#draftTitle'),$('#publishDemo')];
 let index=0,rect=null,frame=0,shake,open=true,shown=-1;
 const steps=[['切换文档','从这里选择想要查看的草稿。'],['分享周报','确认内容后，就可以邀请协作者。']];
 const bounds=()=>{
   const a=area.getBoundingClientRect(),b=targets[index].getBoundingClientRect();
   return [(b.x-a.x)*area.clientWidth/a.width,(b.y-a.y)*area.clientHeight/a.height,b.width*area.clientWidth/a.width,b.height*area.clientHeight/a.height];
 };
 function paint(r){
   const [x,y,w,h]=[r[0]-10,r[1]-10,r[2]+20,r[3]+20],k=Math.floor(Math.min(5,w/2,h/2));
   const path=['M0 0 H',area.clientWidth,'V',area.clientHeight,'H0Z','M',x+k,y,'h',w-2*k,'q',k,0,k,k,'v',h-2*k,'q',0,k,-k,k,'h',2*k-w,'q',-k,0,-k,-k,'v',2*k-h,'q',0,-k,k,-k,'Z'];
   veil.firstElementChild.setAttribute('d',path.join(' '));
   veil.dataset.x=r[0].toFixed(2);
 }
 function showTip(fade){
   shown=index;coach.hidden=false;coach.dataset.step=index;
   $('#tipBody b').textContent=steps[index][0];$('#tipBody p').textContent=steps[index][1];$('#stepCount').textContent=(index+1)+' / 2';
   const [x,,w]=bounds(),mid=x+w/2;
   const left=Math.max(10,Math.min(area.clientWidth-coach.offsetWidth-10,mid-coach.offsetWidth/2));
   coach.style.left=left+'px';coach.style.setProperty('--arrow',mid-left-7+'px');
   if(fade&&!motion.matches)coach.animate([{opacity:0},{opacity:1}],{duration:400,easing:'ease'});
 }
 function step(i,first=false){
   cancelAnimationFrame(frame);coach.getAnimations().forEach(a=>a.cancel());
   index=i;open=true;shown=-1;coach.hidden=true;veil.style.display="block";
   $('#stepTour').textContent=i?'上一步':'下一步';$('#warnTour').disabled=true;$('#quitTour').disabled=false;
   say('步骤 '+(i+1)+' · '+steps[i][0]);
   const start=performance.now(),duration=first?0:ms(400);
   if(first&&!motion.matches)veil.animate([{opacity:0},{opacity:1}],{duration:400,easing:'ease-in-out'});
   function tick(now){
     const t=duration?Math.max(0,Math.min(1,(now-start)/duration)):1;
     const f=t<.5?2*t*t:1-2*(1-t)**2,goal=bounds();
     rect=t===1||!rect?goal:rect.map((x,j)=>x+(goal[j]-x)*f);paint(rect);
     if(shown!==index&&t>=.5){showTip(true);$('#warnTour').disabled=false}
     if(t<1)frame=requestAnimationFrame(tick);
   }
   tick(start);
 }
 function exit(){
   if(!open)return;
   cancelAnimationFrame(frame);coach.getAnimations().forEach(a=>a.cancel());veil.getAnimations().forEach(a=>a.cancel());
   coach.hidden=true;veil.style.display="none";open=false;$('#stepTour').textContent='重启';$('#warnTour').disabled=$('#quitTour').disabled=true;
   $('#stepTour').focus();say('引导已退出');
 }
 $('#stepTour').onclick=()=>open?step(1-index):step(0,true);
 $('#quitTour').onclick=exit;
 document.addEventListener('keydown',e=>{if(e.key==='Escape')exit()});
 $('#warnTour').onclick=()=>{
   if(!open||coach.hidden)return;
   shake?.cancel();const reduced=motion.matches;
   const frames=reduced?[{boxShadow:'0 0 0 3px #f59e0b'},{boxShadow:'0 0 0 3px transparent'}]:
     [0,-6,6,-3,3,0].map(x=>({transform:'translateX('+x+'px)',easing:'ease-in-out'}));
   shake=coach.animate(frames,{duration:500,easing:reduced?'ease-out':'linear'});
   coach.dataset.feedback=reduced?'ring':'shake';say('请先完成当前操作');
 };
 new ResizeObserver(()=>{if(open){rect=bounds();paint(rect);if(shown===index)showTip(false)}}).observe(area);
 step(0,true);
})();
""")
    studies['rough-notation.component.inline-markup']=dict(title='行内手绘标注',
        hint='选择回笔、高亮或接力。切换反向查看每行首笔的变化，缩放窗口观察重新折行。',
        diff='独立 SVG 重写。使用确定性贝塞尔线近似 Rough.js 的随机手绘，保留行宽与笔长两级分时以及默认双笔。按钮从头重播，反向只改变绘制方向。',
        html="""
<div class="stage"><div id="notePaper">
<svg id="paperInk" aria-hidden="true"></svg>
<div id="paperWords">
<div class="noteMeta"><span>FIELD NOTES</span><span>№ 08</span></div>
<h2><span id="headingInk">观察与记录</span></h2>
<p><span id="passageInk">傍晚的光越过窗台，落在摊开的笔记本上，照亮了页角的一朵花。</span>我用一条线，记住今天的颜色。</p>
</div></div></div>
<div class="tools"><button id="writeLine">回笔</button><button id="writeWash">高亮</button><button id="writeBoth">接力</button><button id="writeReverse" aria-pressed="false">反向</button><button id="eraseInk">清空</button></div>""",
        css="""
.stage{grid-template-columns:minmax(0,1fr);overflow:hidden}
#notePaper{position:relative;width:min(352px,100%);background:#fbf6e8;color:#272f40;border-radius:7px;box-shadow:0 8px 15px #0002;container-type:inline-size}
#paperWords{position:relative;padding:7cqw 8cqw 9cqw}
#paperInk{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.noteMeta{color:#877866;font:600 11px monospace;letter-spacing:.14em;border-bottom:1px solid #ded4c4;padding-bottom:13px;display:flex;justify-content:space-between}
#paperWords h2{font:700 clamp(21px,8cqw,29px)/1.25 Georgia,serif;color:#202c3c;margin:18px 0 19px}
#paperWords p{font:500 clamp(15px,5cqw,18px)/1.98 system-ui;color:#364051;margin:0}
#writeReverse[aria-pressed=true]{background:#f6d972;color:#181923}
""",js="""
;(()=>{
 const sheet=$('#notePaper'),svg=$('#paperInk'),reverse=$('#writeReverse');
 let rtl=false,mode='both',lastWidth=sheet.clientWidth;
 function draw(which,play=true){
   mode=which;svg.replaceChildren();
   const box=sheet.getBoundingClientRect(),sx=sheet.clientWidth/box.width,sy=sheet.clientHeight/box.height;
   const names=which==='both'?['line','wash']:which==='none'?[]:[which];
   const rows=[];
   names.forEach((style,group)=>{
     const ranges=[...$(style==='line'?'#headingInk':'#passageInk').getClientRects()].filter(r=>r.width>0);
     const total=ranges.reduce((s,r)=>s+r.width,0);let start=group*800;
     for(const r of ranges){
       const time=800*r.width/total;
       rows.push({style,x:(r.left-box.left)*sx,y:(r.top-box.top)*sy,w:r.width*sx,h:r.height*sy,start,time});start+=time;
     }
   });
   for(const row of rows){
     const {style,x,y,w,h,start,time}=row,mark=style==='wash';
     const mid=y+(mark?h*.5:h+5),paths=[];
     for(let j=0;j<2;j++){
       const back=(j===1)!==rtl,begin=back?x+w:x,delta=back?-w:w;
       const pen=document.createElementNS('http://www.w3.org/2000/svg','path');
       const base=mid+(j?1:-.6),bend=(mark?3:2)*(j?-1:1);
       pen.setAttribute('d',['M',begin,base,'c',delta*.32,bend,delta*.74,-bend*1.4,delta,.6].join(' '));
       pen.setAttribute('fill','none');pen.setAttribute('stroke',mark?'#ffdd69':'#ca4a35');
       pen.setAttribute('stroke-width',mark?.95*h:2);pen.dataset.kind=style;pen.dataset.back=String(back);
       svg.append(pen);paths.push(pen);
     }
     const lengths=paths.map(n=>n.getTotalLength());let delay=start;
     paths.forEach((pen,j)=>{
       const L=lengths[j],duration=time*L/(lengths[0]+lengths[1]);
       pen.dataset.duration=duration;pen.dataset.delay=delay;
       if(play&&!motion.matches){
         pen.style.strokeDasharray=L;
         pen.animate([{strokeDashoffset:L},{strokeDashoffset:0}],{duration,delay,easing:'ease-out',fill:'both'});
       }
       delay+=duration;
     });
   }
   say(({line:'下划线',wash:'多行高亮',both:'先回笔，再高亮',none:'已清空'})[mode]+(mode==='none'?'':rtl?' · 从右向左':' · 从左向右'));
 }
 $('#writeLine').onclick=()=>draw('line');$('#writeWash').onclick=()=>draw('wash');
 $('#writeBoth').onclick=()=>draw('both');$('#eraseInk').onclick=()=>draw('none');
 reverse.onclick=()=>{rtl=!rtl;reverse.setAttribute('aria-pressed',rtl);draw(mode==='none'?'both':mode)};
 new ResizeObserver(()=>{if(sheet.clientWidth!==lastWidth){lastWidth=sheet.clientWidth;draw(mode,false)}}).observe(sheet);
 draw('both',false);
})();
""")
