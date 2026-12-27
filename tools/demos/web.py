"""Three original browser studies. No package imports or remote assets."""
from pathlib import Path

def install(studies):
    def add(key,title,hint,diff,scene,controls,css,js):
        studies[key]=dict(title=title,hint=hint,diff=diff,
            html='<div class="stage">'+scene+'</div><div class="tools">'+controls+'</div>',
            css='.stage{grid-template-columns:minmax(0,1fr);overflow:clip}'+css,js=js)
    add('sonner.component.toast-stack','可展开通知栈','悬停或点展开，向右或下方滑走第一条。也可用按钮模拟快速滑动。',
        '固定三条本地通知，使用无限时长。演示右下角方向与首条滑走。自动示范的跟手时间由示例指定，未模拟跨位置队列、倒计时和完整热键。',
        '<div id="stack" aria-label="通知列表"></div>',
        '<button id="expand" aria-expanded="false">展开</button><button id="swipe">滑走首条</button><button id="restore">还原</button>',"""
#stack{position:relative;width:min(356px,100%);height:252px;pointer-events:none;font:13px/1.5 system-ui}
#stack article{position:absolute;bottom:0;width:100%;color:#fdfdfd;background:#080808;border:1px solid #333;padding:16px;border-radius:8px;box-shadow:0 4px 12px #0002;pointer-events:auto;display:flex;align-items:center;gap:10px;transition:transform .4s,height .4s,opacity .4s;user-select:none;touch-action:none;cursor:grab}
#stack article:after{content:'';position:absolute;inset:-15px 0 0}
#stack article>*{transition:opacity .4s}#stack article.fold>*{opacity:0}
#stack strong{font-weight:500}#stack small{display:block;color:#ccc;font:400 13px/1.4 system-ui}
#stack i{width:16px;height:16px;border-radius:50%;font:700 12px/16px system-ui;text-align:center;color:#101214;background:#eee}
#stack article:first-child i{background:#8ae7b6}
""","""
const box=$('#stack'),expand=$('#expand'),swipe=$('#swipe');
let sticky=false,over=false,busy=false,anchor,axis,d=0,job,seq=0;
function layout(){
  let offset=0,open=sticky||over;
  const rows=all('#stack article');
  rows.forEach(n=>n.style.height='auto');
  const sizes=rows.map(n=>n.offsetHeight);
  rows.forEach((n,i)=>{
    n.style.zIndex=String(5-i);n.style.height=(open?sizes[i]:sizes[0])+'px';
    n.classList.toggle('fold',!open&&!!i);
    n.style.transform='translateY(-'+(open?offset:14*i)+'px) scale('+(open?1:1-i*.05)+')';
    offset+=sizes[i]+14;
  });
  expand.setAttribute('aria-expanded',open);expand.textContent=open?'收起':'展开';
  expand.disabled=rows.length<2;swipe.disabled=!rows.length||busy;
  say(rows.length?rows.length+' 条通知 · '+(open?'展开':'堆叠'):'通知已清空');
}
function go(n,dir,start){
  if(busy||!n)return;
  busy=true;swipe.disabled=true;const ticket=++seq;
  const end=start+(dir==='X'?n.offsetWidth:n.offsetHeight);
  const done=()=>{if(ticket!==seq)return;n.remove();busy=false;layout()};
  if(motion.matches)return done();
  const a=n.animate([{transform:'translate'+dir+'('+start+'px)',opacity:1},{transform:'translate'+dir+'('+end+'px)',opacity:0}],{duration:200,easing:'ease-out',fill:'forwards'});
  a.onfinish=done;
}
function restore(){
  ++seq;clearTimeout(job);busy=sticky=over=false;anchor=null;
  box.replaceChildren();
  for(const [icon,name,desc] of [['✓','文件已同步','旅行笔记 · 12 个项目'],['↗','链接已复制',''],['↓','下载完成','沿岸的夏天.pdf']]){
    const n=document.createElement('article');n.innerHTML='<i>'+icon+'</i><div><strong>'+name+'</strong><small>'+desc+'</small></div>';box.append(n);
    drag(n,e=>{if(n!==box.firstChild||busy)return;anchor=e;axis=null;d=0;n.style.transition='none'},
      e=>{if(!anchor||n!==box.firstChild)return;
        const x=e.clientX-anchor.clientX,y=e.clientY-anchor.clientY;
        if(!axis&&Math.max(Math.abs(x),Math.abs(y))>1)axis=Math.abs(x)>Math.abs(y)?'X':'Y';
        if(!axis)return;
        const raw=axis==='X'?x:y;d=raw>0?raw:raw/(1.5+Math.abs(raw)/20);
        n.style.transform='translate'+axis+'('+d+'px)';
      },(e,cancel)=>{if(!anchor||n!==box.firstChild)return;
        const speed=Math.abs(d)/Math.max(1,e.timeStamp-anchor.timeStamp);
        anchor=null;n.style.transition='';
        if(!cancel&&d>0&&(d>=45||speed>.11))go(n,axis,d);else layout();
      });
  }
  layout();
}
box.onmouseenter=()=>{if(!anchor&&!busy){over=true;layout()}};
box.onmouseleave=()=>{over=false;if(!anchor&&!busy)layout()};
expand.onclick=()=>{sticky=!sticky;layout()};
swipe.onclick=()=>{
  const n=box.firstChild;if(!n||busy||anchor)return;
  if(motion.matches)return go(n,'X',0);
  busy=true;swipe.disabled=true;
  const a=n.animate([{transform:'translateX(0)'},{transform:'translateX(56px)'}],{duration:260,easing:'ease-in'});
  const ticket=++seq;a.onfinish=()=>{if(seq===ticket){busy=false;go(n,'X',56)}};
};
$('#restore').onclick=restore;document.onkeydown=e=>{if(e.key==='Escape'){sticky=over=false;layout()}};
restore();
""")
    # The actual linear() parameter is extracted from the fixed MIT source, not a fitted substitute.
    base=Path(__file__).resolve().parents[3]/'source-repositories/number-flow'
    curve=(base/'packages/number-flow/src/lite.ts').read_text(encoding='utf8').split('easing: `')[1].split('`')[0]
    add('number-flow.component.number-display','分位数字读数','从 999 跨到 1,000，开启连续后加 100，观察相同的低位是否也转了一圈。',
        '独立 DOM 列模拟，仅支持非负整数。使用上游 MIT 曲线参数。按位测量替代内外反向缩放，快速重触发从上个目标重建，不含 SSR、货币格式和插件生命周期。',
        '<div id="meter"><div class="caption"><span>本月阅读</span><i>BOOKS</i></div><div id="line"><div id="digits" aria-hidden="true"></div><span>页</span></div><div class="ticks"></div></div>',
        '<button id="carry">进位 / 回退</button><button id="jump">＋100</button><button id="continuous" aria-pressed="false">连续关</button>',"""
#meter{width:min(100%,372px);background:#1b2421;color:#eff9da;border:1px solid #404c45;padding:24px;border-radius:22px;container-type:inline-size}
.caption{display:flex;justify-content:space-between;font-size:13px;color:#b8c4b9}.caption i{font:11px monospace;letter-spacing:.16em}
#line{display:flex;justify-content:center;align-items:baseline;margin:22px 0 20px;gap:6px;color:#bfd7bb}
#digits{font:550 min(21cqw,72px)/1 system-ui;font-variant-numeric:tabular-nums;display:flex;color:#e0ffa6;position:relative}
#digits b{position:relative;height:1.22em;display:grid;align-items:center;font-weight:inherit;overflow:hidden;mask-image:linear-gradient(transparent,#000 12% 88%,transparent)}
#digits u{visibility:hidden}#digits i{position:absolute;inset:0;display:grid;align-items:center;font-style:normal;text-align:center}
.ticks{height:8px;background:repeating-linear-gradient(90deg,#607b69 0 1px,transparent 1px 4%)}
#continuous[aria-pressed=true]{background:#d3fc90;color:#183122}
""","""
/* Curve parameter from Number Flow. @LICENSE_TEXT@ */
const curve='@EASE@',digits=$('#digits'),cont=$('#continuous');
let value=999,continuous=false;
function show(next,initial=false){
  const previous=value;value=next;
  const sign=Math.sign(value-previous),src=String(previous),dest=String(value);
  const rects=new Map([...digits.children].map(n=>[n.dataset.key,n.getBoundingClientRect()]));
  const ratio=digits.getBoundingClientRect().width/digits.offsetWidth||1;
  digits.replaceChildren();
  const changes=[];
  for(let i=dest.length-1;i>=0;i--){
    const a=Number(src.at(-1-i)??0),b=Number(dest.at(-1-i));
    let d=b-a;if(sign*d<0)d+=10*sign;
    if(!d&&continuous&&Math.floor(previous/10**(i+1))!==Math.floor(value/10**(i+1)))d=10*sign;
    changes.push([String(i),b,d]);
    if(i&&i%3===0)changes.push(['comma'+i,',',0]);
  }
  for(const [key,b,d] of changes){
    const n=document.createElement('b');n.dataset.key=key;n.dataset.travel=d;
    n.innerHTML='<u>'+b+'</u>';digits.append(n);
    const count=motion.matches||initial?0:Math.abs(d);
    for(let j=0;j<=count;j++){
      const el=document.createElement('i'),step=Math.sign(d)*j;
      el.textContent=b===','?',':(b-step+10)%10;
      n.append(el);el.style.transform='translateY('+(-step*100)+'%)';
    }
  }
  if(!motion.matches&&!initial){
    const boxes=[...digits.children].map(n=>n.getBoundingClientRect());
    [...digits.children].forEach((n,i)=>{
      const old=rects.get(n.dataset.key);
      if(old)n.animate([{transform:'translateX('+((old.left-boxes[i].left)/ratio)+'px)'},{transform:'none'}],{duration:900,easing:curve});
      else n.animate([{opacity:0},{opacity:1}],{duration:450,easing:'ease-out'});
      const d=Number(n.dataset.travel);
      if(d)for(const el of n.querySelectorAll('i'))el.animate([{transform:'translateY('+(d*100)+'%) '+el.style.transform},{transform:el.style.transform}],{duration:900,easing:curve});
    });
  }
  say(value.toLocaleString('en-US')+' 页 · '+(continuous?'连续':'按位'));
}
$('#carry').onclick=()=>show(value===999?1000:999);$('#jump').onclick=()=>show(value>=9899?999:value+100);
cont.onclick=()=>{continuous=!continuous;cont.setAttribute('aria-pressed',continuous);cont.textContent=continuous?'连续开':'连续关';say(continuous?'同值低位也滚动':'仅改变位滚动')};
show(999,true);
""".replace('@EASE@',curve).replace('@LICENSE_TEXT@',(base/'LICENSE.md').read_text(encoding='utf8').strip()))
    add('auto-animate.component.animated-list','自动让位列表','可置顶、插入或移除一行。观察删掉的行与让位的行如何交错。',
        '手动捕获同一批 DOM 变更前后的布局，仅做纵向位移。删除时保留视觉副本。上游还监听外部变更并处理滚动、尺寸和跨父级移动。',
        '<div id="items"></div>',
        '<button id="sort">末行置顶</button><button id="add">插入</button><button id="remove">移除首行</button>',"""
#items{position:relative;width:min(316px,100%);height:264px;display:flex;flex-direction:column;gap:8px;justify-content:flex-start;padding-top:4px}
.entry{border-radius:13px;background:#21232c;border:1px solid #ffffff19;display:flex;align-items:center;gap:13px;height:45px;padding:0 13px;box-sizing:border-box;color:#fafafa;font:500 14px system-ui;box-shadow:0 3px 8px #0002}
.entry b{display:grid;place-items:center;width:27px;height:27px;border-radius:8px;background:var(--ink);color:#15141d;font:700 12px monospace}
.entry span{margin-left:auto;letter-spacing:2px;color:#c6c5d3}
""","""
const items=$('#items'), labels=['Aurora','Cascade','Nimbus','Dusk','Lagoon','Orbit'], colors=['#a8e5f5','#edc1fa','#baffd1','#f7b593','#9db8ff','#f8e791'];
let serial=0;
function row(){
  const n=document.createElement('div'),i=serial++%labels.length;n.className='entry';n.style.setProperty('--ink',colors[i]);
  n.innerHTML='<b>'+String(serial).padStart(2,'0')+'</b>'+labels[i]+'<span>⠿</span>';return n;
}
const rows=()=>[...items.querySelectorAll('.entry:not([inert])')];
function change(type){
  const list=rows(),first=list[0],before=new Map(list.map(n=>{
    const style=getComputedStyle(n),matrix=new DOMMatrix(style.transform==='none'?undefined:style.transform);
    return [n,{top:n.offsetTop+matrix.m42,scale:matrix.m11,opacity:Number(style.opacity)}];
  }));
  for(const n of list)n.getAnimations().forEach(a=>a.cancel());
  if(type==='add'&&list.length<5)items.prepend(row());
  if(type==='sort')items.prepend(list.at(-1));
  if(type==='remove'&&list.length>1){
    if(!motion.matches){
      const ghost=first.cloneNode(true);ghost.inert=true;ghost.setAttribute('aria-hidden','true');
      Object.assign(ghost.style,{position:'absolute',top:before.get(first).top+'px',width:'100%',margin:'0',pointerEvents:'none',zIndex:'100'});
      items.append(ghost);const prior=before.get(first);const a=ghost.animate([{opacity:prior.opacity,transform:'scale('+prior.scale+')'},{opacity:0,transform:'scale(.98)'}],{duration:250,easing:'ease-out'});
      a.onfinish=a.oncancel=()=>ghost.remove();
    }
    first.remove();
  }
  const now=rows();
  if(!motion.matches)for(const n of now){
    if(before.has(n)){
      const prior=before.get(n),dy=prior.top-n.offsetTop;
      if(dy||prior.opacity<1||prior.scale!==1)n.animate([
        {transform:'translateY('+dy+'px) scale('+prior.scale+')',opacity:prior.opacity},
        {transform:'none',opacity:1}
      ],{duration:250,easing:'ease-in-out'});
    }else n.animate([{opacity:0,transform:'scale(.98)'},{opacity:0,transform:'scale(.98)',offset:.5},{opacity:1,transform:'scale(1)'}],{duration:375,easing:'ease-in'});
  }
  $('#add').disabled=now.length>=5;$('#sort').disabled=$('#remove').disabled=now.length<=1;
  say(now.length+' 项 · '+now[0].textContent.slice(2,-1)+' 在首位');
}
items.append(row(),row(),row());change('init');
for(const key of ['sort','add','remove'])$('#'+key).onclick=()=>change(key);
""")
