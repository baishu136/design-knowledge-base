"""Independent, local HTML simulations. No game, platform runtime or external assets."""
ART="""
.art{--sky:#7e6de6;--land:#161733;position:relative;isolation:isolate;overflow:hidden;color:white;
background-image:radial-gradient(circle at 73% 29%,#ffefba 0 7%,#ffcb8230 7.5%,transparent 24%),linear-gradient(164deg,var(--sky),#e9a17f 62%,var(--land))!important}
.art:before,.art:after{content:"";position:absolute;inset:19% 0 0;background:linear-gradient(150deg,#ffffff45,transparent 60%),var(--land);clip-path:polygon(0 34%,12% 24%,23% 43%,41% 12%,54% 36%,61% 28%,76% 54%,100% 12%,100% 100%,0 100%);z-index:-1}
.art:after{inset:50% 0 0;background:linear-gradient(transparent,#050c16),var(--land);clip-path:polygon(0 15%,18% 2%,56% 44%,84% 20%,100% 32%,100% 100%,0 100%)}
.art:nth-child(2){--sky:#19769c;--land:#0a3347}.art:nth-child(3){--sky:#dd693b;--land:#512e32}.art:nth-child(4){--sky:#359085;--land:#093f37}
"""
def register(add):
    add('primary-button','主按钮与启动原点','悬停、按住再松开。切换尺寸，观察按钮记录的起始矩形。','保留按压和聚焦缩放目标、300ms 阴影轨道。CSS 近似弹性，遮盖为局部演示，用矩形记录替代游戏启动与跨窗口交接。',
    """
    <div class="stage"><div id="banner" class="art"><small>探索世界　/　单人</small><h2>暮色山谷</h2>
    <button id="play"><svg width="17" height="17" viewBox="0 0 20 20"><path d="M4 2L18 10 4 18Z" fill="currentColor"/></svg>开始体验</button>
    <div id="veil" hidden>已记录启动位置</div></div></div>
    <div class="tools"><label>尺寸<select id="size"><option value="normal">标准</option><option value="compact">紧凑</option><option value="pill">胶囊</option><option value="large">大号</option></select></label><label><input id="disable" type="checkbox">禁用</label></div>""",
    ART+"""
    #banner{width:min(100%,600px);min-height:300px;border-radius:18px;display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-end;padding:28px}
    #banner small{color:white}#banner h2{font-size:30px;margin:4px 0 16px}
    #play{border:0;background:var(--act);color:var(--on);border-radius:12px;min-height:48px;padding:11px 18px;font-size:15px;font-weight:650;box-shadow:0 6px 16px #1a9fff40;transition:transform .23s cubic-bezier(.2,1.45,.45,1),box-shadow .3s cubic-bezier(.2,.8,.2,1)}
    #play:is(:hover,:focus-visible):enabled{transform:scale(1.02);box-shadow:0 14px 24px #1a9fff55}
    #play:is(:hover,:focus,:active):enabled:active{transform:scale(.955)}
    #play:disabled{background:#1a1d22;color:#9aa3af;border:1px solid #424952;opacity:1;box-shadow:none}
    #play.compact{padding:7px 10px;min-height:44px;font-size:12px}#play.pill{padding:8px 18px;border-radius:99px;min-height:40px}
    #play.large{padding:16px 25px;font-size:17px}#play.large svg{width:20px;height:20px}
    #veil{position:absolute;inset:0;display:grid;place-items:center;background:#1a9fff;color:#03111f;font-weight:bold;animation:flood .5s cubic-bezier(.2,.8,.2,1)}
    @keyframes flood{from{clip-path:circle(0 at var(--at))}to{clip-path:circle(130% at var(--at))}}""",
    """
    const play=$('#play'),veil=$('#veil');
    let busy=false;
    function update(){play.disabled=$('#disable').checked;play.className=$('#size').value;
      say(play.disabled?'禁用 · 无阴影':'最小高度 '+getComputedStyle(play).minHeight+' · 按压 0.955 / 聚焦 1.02')}
    $('.tools').onchange=update;
    play.onclick=()=>{
      if(busy)return;busy=true;
      const b=play.getBoundingClientRect(),host=$('#banner').getBoundingClientRect();
      veil.style.setProperty('--at',(b.left-host.left+b.width/2)+'px '+(b.top-host.top+b.height/2)+'px');
      play.style.opacity=0;veil.hidden=false;
      say('已记录原点 · '+[b.x,b.y,b.width,b.height].map(Math.round).join(' / ')+' px');
      setTimeout(()=>{busy=false;veil.hidden=true;play.style.opacity=''},ms(900));
    };
    update();""")

    add('tab-strip','肩键标签栏','使用 LB / RB 或左右方向键环绕选择。缩小窗口，查看选中项自动滚入视野。','键盘与按钮模拟手柄肩键。保留选中、聚焦和悬停的区分，未接入真实手柄或跨窗口焦点环。选中背景直接切换。',
    """
    <div class="stage"><section class="card">
      <div class="strip"><button id="prev" aria-label="上一个标签">LB</button><div role="tablist" aria-label="游戏库筛选" id="tabs"></div><button id="next" aria-label="下一个标签">RB</button></div>
      <div id="content" role="tabpanel"><small>游戏库</small><h2></h2><div class="posters"><i class="art"></i><i class="art"></i><i class="art"></i></div></div>
    </section></div>
    <div class="tools"><label><input id="compact" type="checkbox">紧凑模式</label><label><input id="bumpers" type="checkbox" checked>显示肩键</label></div>""",
    ART+"""
    .card{width:100%}.strip{display:flex;align-items:center;gap:6px;justify-content:center}.strip>button{width:44px;height:44px;font-size:12px;flex:none}
    #tabs{border:1px solid var(--line);border-radius:12px;display:flex;overflow:auto;padding:3px;background:var(--soft);scrollbar-width:none}
    #tabs button{font-size:14px;border:0;border-radius:9px;background:none;color:var(--muted);padding:12px 16px;white-space:nowrap;flex:none}
    #tabs.tight button,#tabs.compact button{padding-inline:10px}#tabs.compact button{padding-block:6px;font-size:12px}
    #tabs button:is(:focus-visible,:hover){background:#1a9fff29;color:var(--ink);outline-offset:-3px}
    #tabs button[aria-selected=true]{background:#1a9fff;color:#03111f;outline-color:white}
    #content{margin-top:24px}.posters{display:flex;gap:12px;margin-top:12px}.posters i{flex:1;aspect-ratio:1.6;border-radius:12px}""",
    """
    const names=['最近游玩','已安装','收藏','下载中','工具','全部游戏'],tabs=$('#tabs');let active=0;
    names.forEach((n,i)=>{const b=document.createElement('button');b.id='tab'+i;b.setAttribute('role','tab');b.setAttribute('aria-controls','content');b.textContent=n;b.onclick=()=>pick(i,true);tabs.append(b)});
    function pick(index,focus=false){
      active=(index+names.length)%names.length;
      Array.from(tabs.children).forEach((b,i)=>{b.setAttribute('aria-selected',active===i);b.tabIndex=i===active?0:-1});
      const chosen=tabs.children[active];if(focus)chosen.focus({preventScroll:true});
      chosen.scrollIntoView({inline:'nearest',block:'nearest',behavior:motion.matches?'instant':'smooth'});
      $('#content').setAttribute('aria-labelledby',chosen.id);$('h2').textContent=names[active];say('第 '+(active+1)+' / '+names.length+' 项 · '+names[active]);
    }
    $('#next').onclick=()=>pick(active+1);$('#prev').onclick=()=>pick(active-1);
    $('.strip').onkeydown=e=>{const i=({Home:0,End:names.length-1,ArrowLeft:active-1,ArrowRight:active+1})[e.key];if(i!==undefined){e.preventDefault();pick(i,true)}};
    $('.tools').onchange=()=>{tabs.classList.toggle('compact',$('#compact').checked);$('#next').hidden=$('#prev').hidden=!$('#bumpers').checked;pick(active)};
    new ResizeObserver(()=>{if(tabs.scrollWidth>tabs.clientWidth)tabs.classList.add('tight');pick(active)}).observe(tabs);pick(0);""")

    add('launcher-layout','启动器布局与缩放','更改导航方向和界面比例，观察实际可用区域。双屏模式优先使用侧栏。','在缩略画布中模拟布局。导航占位、窗口尺寸是本例输入。以 CSS 长度重新排版，未修改 Android Configuration 或字体缩放。',
    """
    <div class="stage"><div id="layout"><nav><button aria-pressed="true">首页</button><button>游戏</button><button>设置</button></nav>
    <section><small id="dp"></small><h2>首页</h2><div class="art"><b>暮色山谷</b></div></section></div></div>
    <div class="tools"><label>比例<select id="scale"><option>75</option><option>85</option><option selected>100</option><option>115</option><option>125</option><option>150</option></select>%</label>
    <label><input id="bottom" type="checkbox">底部导航</label><label><input id="dual" type="checkbox">双屏</label></div>""",
    ART+"""
    #layout{display:flex;width:100%;height:340px;overflow:auto;border-radius:14px;background:#101215;border:1px solid var(--line)}
    nav{display:flex;flex-direction:column;gap:.5em;justify-content:center;align-items:center;border-right:1px solid var(--line);padding:.55em;background:var(--soft)}
    #layout.bottom{flex-direction:column-reverse}#layout.bottom nav{flex-direction:row;border-right:none;border-top:1px solid var(--line)}
    nav button{font-size:.9em;padding:.6em;border:none;white-space:nowrap;background:transparent}
    section{flex:1;min-width:0;min-height:0;padding:1em}section h2{font-size:1.4em}section small{font-size:.82em}
    .art{margin-top:.6em;padding:1em;display:flex;align-items:end;height:62%;border-radius:1em}""",
    """
    function layout(){
      const k=+$('#scale').value/100,host=$('#layout'),dual=$('#dual').checked,bottom=$('#bottom').checked&&!dual;
      $('#bottom').disabled=dual;host.classList.toggle('bottom',bottom);host.style.fontSize=14*k+'px';
      const width=Math.round(host.clientWidth/k);
      $('#dp').textContent=width+' dp · '+(width<600?'窄窗':'宽窗');
      say((bottom?'底部导航':'侧栏导航')+' · 内容区 '+$('section').clientWidth+' × '+$('section').clientHeight+' px');
    }
    all('nav button').forEach(b=>b.onclick=()=>{all('nav button').forEach(a=>a.setAttribute('aria-pressed',a===b));$('h2').textContent=b.textContent});
    $('.tools').onchange=layout;new ResizeObserver(layout).observe($('#layout'));layout();""")

    add('focus-host','共享焦点环','鼠标移过卡片或按方向键切换焦点。按 Enter 选择，比较焦点与选中状态。','模拟单窗口四边弹簧的近距移动、30ms 尾边延迟及快速重定向。远距液滴、跨窗口回退、遮罩与 Android 帧时钟未移植。',
    """
    <div class="stage"><div id="grid" role="group" aria-label="游戏库">
      <button class="art">暮色山谷</button><button class="art">云端信笺</button><button class="art">夏日旅途</button><button class="art">森林来信</button><i id="ring"></i>
    </div></div><div class="tools"><label><input type="checkbox" id="snap">关闭动效</label></div>""",
    ART+"""
    #grid{position:relative;width:min(100%,520px);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
    #grid button{aspect-ratio:1.6;min-height:100px;justify-content:flex-start;align-items:flex-end;border-radius:15px;font-size:15px;border:1px solid #ffffff35;padding:14px;outline:none}
    #grid .art:hover,#grid .art[aria-pressed=true]{background-color:var(--land);color:white}
    #grid button[aria-pressed=true]:after{border-bottom:5px solid #52b5ff}#grid button[aria-pressed=true]{box-shadow:inset 0 0 0 1px #52b5ff}
    #ring{border:2px solid #52b5ff;background:#1a9fff24;position:absolute;pointer-events:none;border-radius:18px;box-shadow:0 0 22px #159cff27}""",
    """
    const host=$('#grid'),tiles=all('#grid button'),ring=$('#ring');
    const edges=Array.from({length:4},()=>({x:0,v:0,to:0}));let hot=-1,chosen=0,raf=0,last=0,previous=-Infinity;
    function draw(){
      const [l,t,r,b]=edges.map(e=>e.x);
      Object.assign(ring.style,{left:l+'px',top:t+'px',width:Math.max(0,r-l)+'px',height:Math.max(0,b-t)+'px'});
    }
    function frame(now){
      const dt=clamp((now-last)/1000,0,.1);last=now;let active=false;
      for(const e of edges){
        if(motion.matches||$('#snap').checked){e.x=e.to;e.v=0;continue}
        if(now<e.start){active=true;continue}
        const steps=Math.max(1,Math.ceil(dt/.004)),h=dt/steps;
        for(let i=0;i<steps;i++){e.v+=h*(e.k*(e.to-e.x)-2*e.z*Math.sqrt(e.k)*e.v);e.x+=e.v*h}
        if(Math.abs(e.x-e.to)<.3&&Math.abs(e.v)<3){e.x=e.to;e.v=0}else active=true;
      }
      draw();raf=active?requestAnimationFrame(frame):0;
    }
    function go(i,resize=false){
      if(hot===i&&!resize)return;
      const b=tiles[i],now=performance.now(),repeat=now-previous<180,coords=[b.offsetLeft-4,b.offsetTop-4,b.offsetLeft+b.offsetWidth+4,b.offsetTop+b.offsetHeight+4];
      edges.forEach((e,j)=>{
        const delta=coords[j]-e.to,lead=j<2?delta<0:delta>0;
        [e.z,e.k]=resize?[1,2400]:repeat?[.9,900]:Math.abs(delta)<1?[.7,520]:lead?[.62,700]:[.78,360];
        e.start=now+(!repeat&&!resize&&delta&&!lead?30:0);e.to=coords[j];
        if(hot===-1||motion.matches||$('#snap').checked){e.x=e.to;e.v=0}
      });
      hot=i;if(!resize)previous=now;draw();if(!raf){last=now;raf=requestAnimationFrame(frame)}
      say('焦点 '+b.textContent+' · 已选 '+tiles[chosen].textContent);
    }
    tiles.forEach((b,i)=>{
      b.onfocus=b.onpointerenter=()=>go(i);
      b.onclick=()=>{chosen=i;tiles.forEach((t,j)=>t.setAttribute('aria-pressed',j===i));go(i,true)};
      b.onkeydown=e=>{const delta=({ArrowLeft:-1,ArrowRight:1,ArrowUp:-2,ArrowDown:2})[e.key];if(delta){e.preventDefault();tiles[(i+delta+4)%4].focus()}};
    });
    tiles[0].setAttribute('aria-pressed',true);go(0);
    $('#snap').onchange=()=>go(hot,true);
    new ResizeObserver(()=>go(hot,true)).observe(host);
    window.onpagehide=()=>cancelAnimationFrame(raf);""")

    add('color-picker','HSV 取色器','点击编辑，拖动色轮或用方向键微调滑杆。试试输入 #fa6 和无效色值。','网页色轮采用 CSS 渐变，触控和 HEX 编辑独立于滑杆步长。展示原始颜色，不进行主题渐变对比度修正或系统写入。',
    """
    <div class="stage"><div class="card row"><div class="row"><span class="swatch" id="sample"></span><div><small>强调色</small><h3 id="current">#1A9FFF</h3></div></div><button id="edit">编辑</button></div></div>
    <dialog aria-labelledby="title"><h2 id="title">选择颜色</h2>
    <div class="colors"><div id="wheel" aria-hidden="true"><i></i></div>
      <div class="row"><div><small>当前</small><span id="old" class="swatch"></span></div><div><small>预览</small><span id="new" class="swatch"></span></div></div></div>
    <div class="stack"><label>色相<input type="range" id="hue" max="360" step="5"><b></b></label>
    <label>饱和<input type="range" id="sat" max="100" step="2"><b></b></label>
    <label>亮度<input type="range" id="val" max="100" step="2"><b></b></label>
    <input type="text" id="hex" aria-label="十六进制颜色" aria-describedby="hint" maxlength="12"><small id="hint">支持 3 或 6 位十六进制颜色</small>
    <div class="actions"><button id="cancel">取消</button><button class="action" id="apply">确定</button></div></div></dialog>""",
    """
    dialog{width:min(460px,calc(100vw - 24px))}.colors{display:flex;align-items:center;justify-content:center;gap:18px;flex-wrap:wrap;margin:16px 0}
    #wheel{width:168px;height:168px;border-radius:50%;position:relative;cursor:crosshair;background:radial-gradient(white,transparent 71%),conic-gradient(from 90deg,red,#ff0,#0f0,cyan,blue,#f0f,red)}
    #wheel i{position:absolute;width:15px;height:15px;border-radius:50%;transform:translate(-50%,-50%);border:2px solid white;box-shadow:0 0 0 2px #0009}
    .swatch{display:block;width:48px;height:48px;border:1px solid #ffffff40;border-radius:10px;background:#1a9fff}
    dialog input[type=range]{width:auto;min-width:0}dialog b{width:48px;text-align:right}
    #hex[aria-invalid=true]{border-color:#ff927e}#hex[aria-invalid=true]+small{color:#ff927e}""",
    """
    const dialog=$('dialog'),hex=$('#hex'),apply=$('#apply'),wheel=$('#wheel');
    let saved='#1A9FFF',draft,h,s,v;
    function paint(keepText=false){
      const c=v*s,x=c*(1-Math.abs((h/60)%2-1)),m=v-c;
      const rgb=[[c,x,0],[x,c,0],[0,c,x],[0,x,c],[x,0,c],[c,0,x]][Math.floor(h/60)%6];
      draft='#'+rgb.map(channel=>Math.round(255*(channel+m)).toString(16).padStart(2,'0')).join('').toUpperCase();
      if(!keepText)hex.value=draft;
      hex.setAttribute('aria-invalid','false');apply.disabled=false;
      $('#new').style.background=draft;
      Object.assign($('#wheel i').style,{background:draft,left:50+Math.cos(h*Math.PI/180)*50*s+'%',top:50+Math.sin(h*Math.PI/180)*50*s+'%'});
      all('dialog input[type=range]').forEach((el,i)=>{const num=Math.round([h,s*100,v*100][i]);el.value=num;el.nextElementSibling.textContent=num+(i?'%':'°')});
    }
    function parse(){
      let value=hex.value.trim().replace(/^#/,'');
      if(!/^(?:[a-f0-9]{3}|[a-f0-9]{6})$/i.test(value)){apply.disabled=true;hex.setAttribute('aria-invalid','true');return}
      if(value.length===3)value=Array.from(value,c=>c+c).join('');
      const [r,g,b]=value.match(/../g).map(n=>parseInt(n,16)/255);
      v=Math.max(r,g,b);const d=v-Math.min(r,g,b);s=v?d/v:0;
      h=d?(360+60*(v===r?(g-b)/d:v===g?2+(b-r)/d:4+(r-g)/d))%360:0;paint(true);
    }
    function pick(e){const b=wheel.getBoundingClientRect(),x=(e.clientX-b.x)/b.width*2-1,y=(e.clientY-b.y)/b.height*2-1;
      h=(Math.atan2(y,x)*180/Math.PI+360)%360;s=Math.min(1,Math.hypot(x,y));paint()}
    drag(wheel,pick,pick,()=>{});
    $('#hue').oninput=e=>{h=+e.target.value;paint()};$('#sat').oninput=e=>{s=e.target.value/100;paint()};$('#val').oninput=e=>{v=e.target.value/100;paint()};
    hex.oninput=parse;hex.onkeydown=e=>{if(e.key==='Enter')apply.click()};
    $('#edit').onclick=()=>{hex.value=saved;$('#old').style.background=saved;parse();dialog.showModal()};
    apply.onclick=()=>{saved=draft;$('#sample').style.background=saved;$('#current').textContent=saved;dialog.close();say('已应用 '+saved)};
    $('#cancel').onclick=()=>{dialog.close();say('保留原色 '+saved)};
    backdrop(dialog,()=>$('#cancel').click());say('当前强调色 '+saved);""")

    add('card-detail-host','卡片与详情过渡','点击封面进入详情，再返回并立即打开另一张，检查内容是否被旧回调清除。','普通分支按四边距离延时，进入使用欠阻尼、退出使用临界阻尼。示例取固定 900 ms 回收窗口，封面用 CSS 图形，未模拟 Painter 解码和另一个目标分支。',
    """
    <div class="stage"><div id="host">
      <div id="library"><h3>最近打开</h3><div id="tiles"><button class="art">暮色山谷</button><button class="art">云端信笺</button><button class="art">夏日旅途</button></div></div>
      <section hidden id="detail" class="art" aria-labelledby="title"><div><button id="back">← 返回</button><small>收藏库　 /　 已安装</small><h2 id="title"></h2><p>单人探索　·　云端存档</p></div></section><i id="skin" class="art" hidden></i>
    </div></div>""",
    ART+"""
    #host{width:100%;position:relative;overflow:hidden;border-radius:18px;background:var(--card)}
    #library{padding:20px;transition:transform .48s,opacity .32s .08s;min-height:310px}
    #library[inert]{transform:scale(.95);opacity:.2}#tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:16px}
    #tiles button{border-radius:12px;min-height:220px;align-items:end;padding:10px 4px}
    #detail,#skin{position:absolute;inset:0;pointer-events:none}
    #detail{display:flex;align-items:end;padding:24px}
    #detail:not([inert]){pointer-events:auto}
    #detail h2{font-size:30px}#detail p,#detail small{color:white}#back{position:absolute;top:20px;left:20px}
    #skin{z-index:2}""",
    """
    const page=$('#detail'),skin=$('#skin'),library=$('#library'),back=$('#back'),host=$('#host');
    let source,cleanup,task,margins,edges=[0,0,0,0],alpha=0,tileAlpha=0;
    function measure(){
      const a=source.getBoundingClientRect(),b=host.getBoundingClientRect();
      const k=new DOMMatrix(getComputedStyle(library).transform==='none'?'matrix(1,0,0,1,0,0)':getComputedStyle(library).transform).a;
      margins=[a.left-b.left,a.top-b.top,b.right-a.right,b.bottom-a.bottom].map((d,i)=>{
        const mid=(i%2?b.height:b.width)/2;return Math.max(0,mid+(d-mid)/k)
      });
    }
    function animateCard(enter){
      cancelAnimationFrame(task);clearTimeout(cleanup);
      const W=host.clientWidth,H=host.clientHeight,far=Math.max(...margins,1),start=performance.now();
      const initial=edges.slice(),a0=alpha,b0=tileAlpha;
      let cross=null;
      function ease(t){
        if(t<=0||t>=1)return clamp(t,0,1);
        let lo=0,hi=1;
        for(let i=0;i<16;i++){const u=(lo+hi)/2;if(.6*u*(1-u)+u**3<t)lo=u;else hi=u}
        return 2.4*lo*(1-lo)**2+3*lo**2*(1-lo)+lo**3;
      }
      function paint(now){
        const t=motion.matches?2000:Math.max(0,now-start);
        edges=margins.map((d,i)=>{
          const r=d/far,lag=Math.trunc((enter?150:120)*(1-r))+(enter?0:140);
          const u=Math.max(0,t-lag)/1000*Math.sqrt(enter?150+110*r:170+90*r);
          const b=Math.sqrt(.75)*u;
          return enter?1-(1-initial[i])*Math.exp(-u/2)*(Math.cos(b)+Math.sin(b)/Math.sqrt(3)):initial[i]*(1+u)*Math.exp(-u);
        });
        const mean=edges.reduce((s,x)=>s+clamp(x,0,1),0)/4;
        const [l,y,r,b]=edges.map((v,i)=>(margins[i]*(1-.05*mean)+(i%2?H:W)*.025*mean)*(1-v));
        const blob=Math.sin(Math.PI*mean);
        skin.style.inset=[y,r,b,l].map(n=>n+'px').join(' ');
        skin.style.borderRadius=12*(1-mean)*(1-blob)+Math.min(W-l-r,H-y-b)*.42*blob+'px';
        if(enter){
          if(cross===null&&edges.every(v=>v>=.995))cross=motion.matches?0:t;
          const passed=cross===null?0:t-cross;
          alpha=a0+(1-a0)*ease(passed/320);tileAlpha=1-ease((passed-60)/360);
        }else{
          alpha=a0*(1-ease(t/140));tileAlpha=(b0+(1-b0)*ease(t/140))*(1-ease((t-780)/120));
        }
        skin.style.opacity=tileAlpha;page.style.opacity=alpha;page.style.transform='translateY('+(14*(1-alpha))+'px)';
        if(t<900)task=requestAnimationFrame(paint);else skin.hidden=true;
      }
      skin.hidden=false;paint(start);
    }
    all('#tiles button').forEach(tile=>tile.onclick=()=>{
      source=tile;measure();edges=[0,0,0,0];alpha=0;tileAlpha=1;
      $('#title').textContent=tile.textContent;
      for(const prop of ['--sky','--land'])for(const node of [page,skin])node.style.setProperty(prop,getComputedStyle(tile).getPropertyValue(prop));
      page.hidden=false;page.inert=false;library.inert=true;animateCard(true);
      back.focus({preventScroll:true});say('详情 · '+tile.textContent+' · 网格已暂停输入');
    });
    function close(){
      if(page.inert||page.hidden)return;
      measure();page.inert=true;library.inert=false;animateCard(false);
      source.focus({preventScroll:true});say('返回中 · 暂时保留详情');
      cleanup=setTimeout(()=>{cancelAnimationFrame(task);skin.hidden=true;page.hidden=true;$('#title').textContent='';say('详情已释放 · 焦点回到卡片')},ms(900));
    }
    document.onkeydown=e=>{if(e.key==='Escape')close()};back.onclick=close;
    say('卡片网格 · 选择一个封面');""")

    add('lift-hero','升降详情面板','点击或向上拖动把手。试试慢拖、快速下甩和 Esc 返回。','用面板进度模拟拖动和释放，保留 12 项错峰、0.3 / 0.7 阈值与 600px/s 方向优先。简化升降轨迹和几何，不启动游戏，也不实现跨面板手势仲裁。',
    """
    <div class="stage"><div id="hero">
      <div class="art" id="cover"><small>探索世界　/　01</small><h2>暮色山谷</h2></div>
      <div id="scrim"></div>
      <section id="sheet"><button id="handle" aria-expanded="false" aria-controls="pieces">查看详情</button>
        <div id="pieces" inert></div>
      </section>
    </div></div>""",
    ART+"""
    #hero{position:relative;width:min(100%,560px);height:400px;overflow:hidden;border-radius:20px;--p:0;--step:55ms;--wait:380ms}
    #cover{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:end;padding:28px 22px 94px;transform:scale(calc(1 - .05 * var(--p)));border-radius:18px}
    #cover small{color:white}#cover h2{font-size:32px}#scrim{position:absolute;inset:0;background:black;opacity:calc(.42 * var(--p))}
    #sheet{position:absolute;inset:auto 12px 0;background:var(--card);height:332px;border-radius:18px 18px 0 0;transform:translateY(calc(270px - 270px * var(--p)))}
    #hero:not(.drag) :is(#sheet,#cover,#scrim){transition:transform .38s cubic-bezier(.2,.8,.2,1),opacity .26s}
    #handle{display:flex;flex-direction:column;min-height:62px;cursor:ns-resize;border:0;background:none;width:100%}
    #handle:before{content:"";width:32px;height:4px;background:#647387;border-radius:3px}
    #pieces{padding:0 16px 12px;display:grid;grid-template-columns:1fr 1fr;gap:7px 12px;overflow:auto;max-height:268px}
    #pieces span{border-bottom:1px solid var(--line);padding:5px 0;opacity:0;transform:translateY(10px);transition:opacity 90ms,transform 90ms}
    #hero.open #pieces span{transform:none;opacity:1;transition:opacity .22s cubic-bezier(.2,.8,.2,1),transform .22s;transition-delay:calc(var(--wait) + var(--i) * var(--step))}
    #pieces span:nth-child(odd){color:var(--muted)}""",
    """
    const hero=$('#hero'),handle=$('#handle'),pieces=$('#pieces');
    ['类型','开放探索','时长','12 小时','上次运行','昨天','存档','已同步','成就','16 / 30','支持','手柄'].forEach((text,i)=>{
      const s=document.createElement('span');s.style.setProperty('--i',i);s.textContent=text;pieces.append(s)
    });
    let open=false,y,from,progress=0,vy,prev,time,moved=false;
    function settle(next,afterDrag=false){
      open=next;progress=+open;hero.classList.remove('drag');hero.classList.toggle('open',open);
      hero.style.setProperty('--wait',afterDrag?'0ms':'380ms');hero.style.setProperty('--step',afterDrag?'35ms':'55ms');
      hero.style.setProperty('--p',progress);pieces.inert=!open;handle.setAttribute('aria-expanded',open);handle.textContent=open?'收起详情':'查看详情';
      say(open?'展开 · 12 项内容 · 间隔 '+(afterDrag?35:55)+' ms':'收起 · 向上拖动或点击把手');
    }
    drag(handle,e=>{from=+open;y=prev=e.clientY;time=e.timeStamp;vy=0;moved=false},
    e=>{if(Math.abs(e.clientY-y)<4&&!moved)return;moved=true;hero.classList.add('drag');
      vy=1000*(e.clientY-prev)/Math.max(1,e.timeStamp-time);prev=e.clientY;time=e.timeStamp;
      progress=clamp(from+(y-e.clientY)/270,0,1.04);hero.style.setProperty('--p',progress);say('拖动进度 '+Math.round(progress*100)+'%')},
    (e,cancel)=>{if(!moved)return;if(e.timeStamp-time>100)vy=0;settle(cancel?!!from:Math.abs(vy)>600?vy<0:progress>(from ? .7 : .3),true)});
    handle.onclick=e=>{if(!e.detail||!moved)settle(!open)};
    $('#scrim').onclick=()=>{if(open)settle(false)};
    document.onkeydown=e=>{if(e.key==='Escape')settle(false)};
    settle(false);""")
