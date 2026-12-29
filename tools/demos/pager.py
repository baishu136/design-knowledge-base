"""Independent browser adaptations of scroll-position tracks."""
def install(studies):
    art="""
    function landscape(i){
      const [sky,light,far,near,ink]=[
      ['#c9dfda','#fff2bf','#8db7ad','#448c88','#174b58'],
      ['#ffcfa9','#ffedb0','#d28666','#af564a','#563543'],
      ['#b8d6f3','#fff4c9','#829ec7','#566fa9','#253760'],
      ['#ffd08c','#fff8da','#eba464','#d36048','#692f40'],
      ['#bae1d7','#fffabc','#8dbaa4','#367c7a','#16434d'],
      ['#e5c8ee','#fff7ea','#b099c1','#8969a2','#462f61'],
      ['#ffbdac','#fff0ba','#e68a7c','#954963','#3d2a48']][i];
      const sun=95+(i*79)%222, peak=66+(i*57)%205;
      return '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true" width="100%" height="100%">'+
      '<rect width="400" height="300" fill="'+sky+'"/><circle cx="'+sun+'" cy="98" r="42" fill="'+light+'"/>'+
      '<path fill="'+far+'" d="M0 147 L'+peak+' 63 l66 60 42 -28 119 72 H0 Z"/>'+
      '<path fill="'+light+'" d="M'+(peak-19)+' '+(63+19*84/peak)+' L'+peak+' 63 l26 24 -23 -8 -6 5Z"/>'+
      '<path fill="'+near+'" d="M0 170 Q80 97 190 163 Q320 112 400 135 V195 H0Z"/>'+
      '<rect y="182" width="400" height="120" fill="'+far+'"/>'+
      Array.from({length:12},(_,j)=>'<rect x="'+(sun-40+Math.sin(j*2)*14+j*2)+'" y="'+(184+j*5)+'" width="'+(78-4*j)+'" height="2" fill="'+light+'"/>').join('')+
      '<path fill="'+ink+'" d="M0 160 Q48 193 115 201 L0 211 V227 Q120 214 200 241 Q278 204 400 184 V300 H0Z"/>'+
      '<path d="M190 80q6 -5 13 2q4 -8 12 -8m12 -12q4 -3 8 1q3 -5 7 -5" stroke="'+ink+'" stroke-width="2" fill="none"/></svg>'
    }
    """.rstrip()
    studies['fs-pager-view.component.transform-pager']=dict(title='山湖图册 · 九种翻页',
        hint='左右拖动，或用方向键翻页。停在半程再切换模式，比较旋转边、页距与重叠顺序。',
        diff='按 Swift 位置公式独立重写横向七页，固定 pt 近似映射到 CSS px。使用自绘风景和 CSS 阴影。按钮用 660 ms 平滑步进，释放按最近页吸附，保留七张卡并由视口裁切，未模拟 UIKit 惯性、无限循环、自动翻页、原生复用与命中测试。减少动态时按钮直达。GIF 录制每组首种模式。',
        html="""
<div class="stage"><div id="album">
<div class="legend"><b id="styleName"></b><span id="pageRead"></span></div>
<div tabindex="0" role="group" aria-label="风景图册，左右方向键翻页" id="land"></div>
<div id="ticks" aria-hidden="true"></div></div></div>
<div class="tools"><select id="viewType" aria-label="切换翻页方式">
<option value="cover">封面透视</option><option value="cube">共边翻转</option>
<option value="wheel">正向摩天轮</option><option value="reverse">反向摩天轮</option>
<option value="overlap">重叠卡列</option><option value="linear">线性卡列</option>
<option value="zoom">缩出让位</option><option value="depth">深度显露</option><option value="fade">原位淡换</option>
</select><button id="prevPage">上一页</button><button id="nextPage">下一页</button><button id="halfPage">停在半程</button>
<input id="scrub" aria-label="连续页位置" type="range" min="0" max="6" step=".01" value="3"></div>""",
        css="""
#album{width:min(100%,620px);user-select:none}
#land{isolation:isolate;height:clamp(208px,38vw,280px);overflow:hidden;position:relative;cursor:grab;outline-offset:2px;background:#253746}
#land:active{cursor:grabbing}#land:focus-visible{outline:2px solid #79abff}
#land article{position:absolute;box-shadow:0 0 5px #000b;pointer-events:none}
#land article span{position:absolute;bottom:0;left:0;width:100%;padding:0 8px;background:#0009;color:white;font:16px/24px system-ui;text-align:left}
#land article svg,#plate svg{display:block}
.legend{display:flex;justify-content:space-between;align-items:center;padding:0 0 10px;font:13px system-ui;letter-spacing:.04em}
#pageRead{font:12px ui-monospace,monospace}
#ticks{display:flex;gap:6px;justify-content:center;margin-top:12px}
#ticks i{background:#8d99a6;width:6px;height:6px;border-radius:50%}
#ticks i.here{background:#ee8257}
#viewType,#alignDots{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:7px}
#scrub{width:min(100%,340px)}
""",js=";(()=>{"+art+"""
const land=$('#land'), picker=$('#viewType'),scrub=$('#scrub'),modes=['cover','cube','wheel','overlap','zoom','depth','fade'];
const cards=['云岬','红岩','远峰','日照','碧湾','雾谷','暮色'].map((name,i)=>{
 const card=document.createElement('article');
 card.innerHTML=landscape(i)+'<span>0'+(i+1)+'　'+name+'</span>';land.append(card);
 $('#ticks').append(document.createElement('i'));return card
});
let t=3,w,h,S,mode,raf=0,grab=null;
const clamp=v=>Math.min(6,Math.max(0,v));
function layout(){
 const W=land.clientWidth,H=land.clientHeight;
 mode=picker.value;land.dataset.mode=mode;
 const [x,y,k]=({cover:[220,170,1-Math.sin(3*Math.PI/16)],cube:[W*.9,H*.9,1],
 wheel:[180,140,.85],reverse:[180,140,.85],overlap:[W*.6,H*.75,.61],linear:[W*.6,H*.75,.87]})[mode]||[W,H,1];
 w=x;h=y;S=w*k;
 for(const c of cards)Object.assign(c.style,{width:w+'px',height:h+'px',left:(W-w)/2+'px',top:(H-h)/2+'px'});
 $('#styleName').textContent=picker.selectedOptions[0].textContent;
 render(t)
}
function render(v){
 t=clamp(v);scrub.value=t;land.dataset.page=t.toFixed(3);
 $('#pageRead').textContent=(t+1).toFixed(2)+' / 07';
 cards.forEach((c,i)=>{
 const p=i-t,a=Math.abs(p),R=Math.PI;
 let x=S*p,y=0,r='',opacity=1,z=0;
 if(mode==='cover'){
 const q=Math.min(1,Math.max(-1,-p));
 r='perspective(500px) rotateY('+(67.5*Math.sin(q*R/2))+'deg) translateZ('+(-S*.5*Math.abs(q))+'px)';
 z=100-Math.trunc(Math.abs(q))
 }else if(mode==='cube'){
 const d=(p<0?1:-1)*w/2;
 x+=d;r='perspective(500px) rotateY('+(p*90)+'deg) translateX('+(-d)+'px)';
 opacity=a<1?1:0;z=Math.trunc((1-p)*10)
 }else if(mode==='wheel'||mode==='reverse'){
 const sign=mode==='wheel'?1:-1,T=sign*14*S/(2*R),theta=sign*p*2*R/14;
 if(a<=5){x=T*Math.sin(theta);y=T*(1-Math.cos(theta));r='rotate('+theta+'rad)';z=Math.trunc(4-10*a)}
 opacity=a<.5?1:.6
 }else if(mode==='linear'||mode==='overlap'){
 r='scale('+Math.max(.65,1-.35*a)+')';opacity=1-.4*a;z=Math.trunc((1-a)*10)
 }else if(mode==='zoom'){
 const s=Math.max(.85,1-a);
 x+=Math.sign(p)*(h-S/2)*(1-s);r='scale('+s+')';opacity=a<=1?.6+.4*(s-.85)/.15:0
 }else if(mode==='depth'){
 if(p>0){x=0;r='scale('+(1-.5*p)+')';opacity=1-p}else{z=1;opacity=p>=-1?1:0}
 }else{x=0;opacity=1-a;z=1}
 c.style.transform='translate('+x+'px,'+y+'px) '+r;
 c.style.opacity=opacity;c.style.zIndex=z;
 c.style.visibility=opacity<=0?'hidden':'visible';
 c.setAttribute('aria-hidden',String(i!==Math.round(t)));
 $('#ticks').children[i].classList.toggle('here',i===Math.round(t))
 })
}
function stop(){cancelAnimationFrame(raf);raf=0}
function note(){say($('#styleName').textContent+' · 页位置 '+(t+1).toFixed(2)+' · 步长 '+S.toFixed(1)+' px')}
function go(target){
 stop();grab=null;const start=t,to=clamp(target),time=performance.now(),duration=ms(660);
 function frame(now){
 const u=duration?Math.min(1,Math.max(0,(now-time)/duration)):1;
 render(start+(to-start)*u*u*(3-2*u));
 if(u<1)raf=requestAnimationFrame(frame);else note()
 }
 frame(time)
}
$('#nextPage').onclick=()=>go(Math.floor(t)+1);
$('#prevPage').onclick=()=>go(Math.ceil(t)-1);
$('#halfPage').onclick=()=>{stop();render(Math.min(5,Math.floor(t))+.5);note()};
scrub.oninput=()=>{stop();render(+scrub.value);note()};
picker.onchange=()=>{stop();layout();note()};
land.onkeydown=e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();$(e.key==='ArrowRight'?'#nextPage':'#prevPage').click()}};
drag(land,e=>{stop();grab={x:e.clientX,t}},e=>{if(grab)render(grab.t+(grab.x-e.clientX)/S)},(e,cancel)=>{if(grab)go(cancel?grab.t:Math.round(t))});
window.addEventListener('message',ev=>{
 if(ev.source!==parent||ev.data?.type!=='pager-mode')return;
 const m=modes[Number(ev.data.code)-3801];if(m){picker.value=m;picker.onchange()}
});
layout();note();new ResizeObserver(layout).observe(land);
})();""")
    studies['fs-pager-view.component.page-indicator']=dict(title='只读分页指示器',
        hint='通过外部控件切换当前页，调整点径与对齐。比较奇偶页数下的点阵中心。',
        diff='以 CSS 圆点复现默认填充和整数定位公式。采用示例左右各 20 pt 内缩，网页增加中心辅助线和外部输入，不模拟图片、路径覆盖及 Core Animation 隐式动作。',
        html="""
<div class="stage"><div id="plate"><div id="poster"></div><div id="bullets" role="img"></div></div></div>
<div class="tools"><button id="advance">下一页</button><button id="parity">切换 5 / 6 页</button>
<select id="alignDots" aria-label="圆点对齐"><option value="center">居中</option><option value="right">靠右</option><option value="left">靠左</option></select>
<label>点径 <input id="dotSize" type="range" min="6" max="16" value="6"></label></div>""",
        css="""
#plate{position:relative;width:min(100%,386px);height:238px;background:#263344}
#poster,#poster svg{display:block;width:100%;height:100%}
#bullets{position:absolute;inset:auto 20px 0;height:46px;pointer-events:none}
#bullets:before{content:'';position:absolute;left:50%;height:100%;border-left:1px dashed #ffffff70}
#bullets i{position:absolute;top:50%;transform:translateY(-50%);border-radius:50%;background:gray}
#bullets .on{background:white}
#alignDots{background:var(--card);color:inherit;border-radius:8px;padding:8px}
""",js=";(()=>{"+art+"""
const panel=$('#bullets');let page=0,n=5;
function draw(){
 const d=Number($('#dotSize').value),a=$('#alignDots').value,W=panel.clientWidth,L=n*d+(n-1)*6;
 const x=a==='left'?0:a==='right'?W-L:W/2-Math.floor(n/2)*d-6*Math.floor((n-1)/2);
 panel.innerHTML=Array.from({length:n},(_,i)=>'<i class="'+(i===page?'on':'')+'" style="width:'+d+'px;height:'+d+'px;left:'+(x+i*(d+6))+'px"></i>').join('');
 panel.setAttribute('aria-label','第 '+(page+1)+' 页，共 '+n+' 页');
 $('#poster').innerHTML=landscape(page);
 say(panel.getAttribute('aria-label')+' · 点径 '+d+' px · 中心偏移 '+(x+(L-W)/2)+' px')
}
$('#advance').onclick=()=>{page=(page+1)%n;draw()};
$('#parity').onclick=()=>{n=11-n;page=Math.min(page,n-1);draw()};
$('#alignDots').onchange=$('#dotSize').oninput=draw;
draw();new ResizeObserver(draw).observe(panel)
})();""")
