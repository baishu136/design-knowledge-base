"""Touch-first CherryUI interaction studies, adapted to pointer and keyboard input."""
def register(add):
    add('button','移动操作按钮','按住按钮观察透明度，松开启动加载。试试切换外形或禁用。','用 CSS 和本地计时器表现按下、忙碌和禁用。未使用 RN Pressable、原生 Spinner 或网络请求。',
    """
    <div class="stage"><section class="card"><h2>导出对话</h2><p>项目笔记 · 12 条消息</p>
    <button id="export"><span class="spin" hidden></span><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg><span id="name">导出 Markdown</span></button>
    </section></div>
    <div class="tools"><label><input id="pill" type="checkbox">胶囊外形</label><label><input id="disabled" type="checkbox">禁用</label></div>""",
    """
    #export{background:#e8ebf2;color:#101216;gap:8px;padding:10px 16px;font-size:16px;width:100%;border:0;border-radius:12px;line-height:24px}
    #export:active:enabled{opacity:.8}#export.pill{border-radius:999px}""",
    """
    let loading=false,n=0;const button=$('#export');
    function render(){
      button.disabled=loading||$('#disabled').checked;button.setAttribute('aria-busy',loading);
      button.classList.toggle('pill',$('#pill').checked);
      $('.spin').hidden=!loading;$('#export svg').style.display=loading?'none':'';
      $('#name').textContent=loading?'正在导出':'导出 Markdown';
      say((loading?'加载中':button.disabled?'已禁用':n?'模拟导出完成':'就绪')+' · 本次提交 '+n+' 次');
    }
    $('.tools').onchange=render;
    button.onclick=()=>{if(button.disabled)return;n++;loading=true;render();setTimeout(()=>{loading=false;render()},1300)};
    render();""")

    add('switch','开关与触摸范围','切换任一选项，观察三种尺寸的开关。打开辅助线可查看额外的点击范围。','Android / Web 路径切换对齐方向，无滑动插值。用外侧 8px 内边距模拟 hitSlop，不涉及 iOS 原生控件。',
    """
    <div class="stage"><section class="card"><h3>对话偏好</h3><div id="switches"></div></section></div>
    <div class="tools"><label><input id="bounds" type="checkbox">标出点击范围</label><label><input id="lock" type="checkbox">禁用全部</label></div>""",
    """
    #switches .row{padding:13px 0 7px}#switches .row+.row{border-top:1px solid var(--line);margin-top:6px}
    button[role=switch]{padding:8px;border:0;background:none!important;border-radius:12px}
    .show button[role=switch]{outline:1px dashed #34d399}
    .track{display:flex;background:#3a3e4d;border-radius:40px;padding:2px}
    [aria-checked=true] .track{justify-content:flex-end;background:#10b981}
    .thumb{border-radius:50%;background:#f4f6fa;border:1px solid #0004;box-shadow:0 1px 3px #0006;aspect-ratio:1;height:100%}""",
    """
    for(const [i,[name,w,h]] of [['自动生成标题',44,24],['发送前确认',48,28],['显示时间',36,20]].entries()){
      const row=document.createElement('div');row.className='row';
      row.innerHTML='<div><b>'+name+'</b><br><small>'+w+' × '+h+'</small></div><button role="switch" aria-label="'+name+'" aria-checked="'+(i!==1)+'"><span class="track" style="width:'+w+'px;height:'+h+'px"><span class="thumb"></span></span></button>';
      const btn=row.querySelector('button');
      btn.onclick=()=>{const on=btn.getAttribute('aria-checked')==='false';btn.setAttribute('aria-checked',on);say(name+' · '+(on?'开启':'关闭'))};
      $('#switches').append(row);
    }
    $('#bounds').onchange=e=>$('#switches').classList.toggle('show',e.target.checked);
    $('#lock').onchange=e=>{all('[role=switch]').forEach(b=>b.disabled=e.target.checked);say(e.target.checked?'全部禁用':'已允许切换')};
    say('启用后拇指直接对齐右侧');""")

    add('menu','锚定操作菜单','点击右侧更多按钮，切换置顶状态。可在展开过程中快速再次点击。','CSS 以实测菜单尺寸驱动宽高与模糊。用浏览器焦点、ResizeObserver 和 Esc 替代原生 Overlay 及软键盘事件。未覆盖向上展开。',
    """
    <div class="stage"><section class="card">
      <div class="row"><div><b id="topic">年度阅读计划</b><br><small id="meta">刚刚更新 · 18 条消息</small></div>
      <button id="anchor" aria-label="更多操作" aria-haspopup="menu" aria-expanded="false" aria-controls="panel">•••</button></div>
      <div id="panel" hidden inert><div id="items" role="menu" aria-label="对话操作">
        <button role="menuitemcheckbox" aria-checked="false" id="pin"><b>◇</b>置顶对话</button>
        <button role="menuitem" id="copy"><b>⧉</b>创建副本</button>
        <button role="menuitem" disabled><b>↗</b>分享链接</button>
        <button role="menuitem" id="remove"><b>×</b>移除对话</button>
      </div></div></section></div>""",
    """
    .stage{min-height:410px;align-items:start;padding-top:48px}.card{position:relative}
    #anchor{border-radius:50%;width:38px;height:38px;border:1px solid var(--line);background:var(--soft);color:var(--ink)}
    #panel{--p:0;position:absolute;top:calc(100% - 8px);right:14px;overflow:hidden;border-radius:18px;background:#22252f;box-shadow:0 14px 40px #0008,0 0 0 1px #ffffff1c;z-index:5}
    #items{--p:inherit;display:grid;gap:2px;width:min(208px,calc(100vw - 80px));padding:8px;max-height:480px;overflow:auto}
    #items button{justify-content:flex-start;border:0;background:transparent;color:var(--ink);min-height:42px}#items button:hover:enabled{background:#ffffff12}#items b{width:20px;font-size:18px}
    #items [aria-checked=true]:after{content:"✓";margin-left:auto;color:var(--accent)}#remove{color:#f87171}
    @property --p{syntax:"<number>";inherits:true;initial-value:0}
    #panel{width:calc(32px + (var(--w) - 32px)*var(--p));height:calc(32px + (var(--h) - 32px)*var(--p));opacity:calc(4 * var(--p));transition:--p 250ms cubic-bezier(.22,1,.36,1)}
    #panel.on{--p:1;transition:--p 350ms cubic-bezier(.34,1.25,.64,1)}
    #items{opacity:var(--p);transform:translateX(calc(40px - 40px * var(--p))) scale(calc(.97 + .03 * var(--p)));filter:blur(max(0px,calc(2px - 2px * var(--p))))}
    #panel[hidden]{display:none}""",
    """
    const a=$('#anchor'),menu=$('#panel'),items=$('#items'),entries=all('#items button:enabled');
    let opened=false,timer,copies=0;
    function measure(){
      if(items.offsetHeight){menu.style.setProperty('--w',items.offsetWidth+'px');menu.style.setProperty('--h',items.offsetHeight+'px')}
    }
    new ResizeObserver(measure).observe(items);
    function show(value,message){
      clearTimeout(timer);opened=value;a.setAttribute('aria-expanded',opened);
      if(opened){
        menu.hidden=false;menu.inert=false;measure();menu.offsetHeight;menu.classList.add('on');entries[0].focus({preventScroll:true});
        say('展开 · '+ms(350)+' ms · '+items.offsetWidth+' × '+items.offsetHeight+' px');
      }else{
        menu.inert=true;menu.classList.remove('on');a.focus({preventScroll:true});
        timer=setTimeout(()=>{menu.hidden=true},ms(250));say(message||'已关闭 · 退出期间禁止操作');
      }
    }
    a.onclick=()=>show(!opened);
    document.addEventListener('pointerdown',e=>{if(opened&&!menu.contains(e.target)&&!a.contains(e.target))show(false)});
    document.onkeydown=e=>{
      if(!opened)return;
      if(e.key==='Escape'||e.key==='Tab')show(false);
      if(['ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();entries[(entries.indexOf(document.activeElement)+(e.key==='ArrowDown'?1:2))%3].focus()}
    };
    $('#pin').onclick=e=>{const b=e.currentTarget,on=b.getAttribute('aria-checked')!=='true';b.setAttribute('aria-checked',on);$('#topic').textContent=(on?'已置顶 · ':'')+'年度阅读计划';show(false,on?'已置顶':'取消置顶')};
    $('#copy').onclick=()=>show(false,'模拟创建副本 '+(++copies));
    $('#remove').onclick=()=>{$('#meta').textContent='已模拟移除';show(false,'没有更改真实对话')};
    say('点击 ••• 展开 · Esc 关闭');""")

    add('bottom-sheet','多档底部面板','打开面板，拖动把手或选择高度档位。按 Esc 或点击遮罩退出。','用 HTML dialog 与 Pointer Events 模拟原生停靠点。过渡时长与释放阈值为 Web 演示值，不推断原生动画、键盘或安全区行为。',
    """
    <div class="stage"><section class="card"><h2>导出设置</h2><p>选择面板首次打开的高度。</p>
    <div class="row"><select aria-label="初始高度" id="size"><option value=".4">紧凑 · 40%</option><option selected value=".6">中等 · 60%</option><option value=".8">大 · 80%</option><option value="1">全高 · 100%</option></select>
    <button id="open" class="action">打开面板</button></div></section></div>
    <div class="tools"><label><input id="dismiss" type="checkbox" checked>允许手势和遮罩关闭</label></div>
    <dialog aria-label="面板高度"><button id="grip" aria-label="拖动或点击切换高度"></button><header class="row"><h2>导出设置</h2><button id="close">关闭</button></header>
    <section class="stack"><p id="level"></p><div class="actions" id="stops"></div>
    <label><input type="checkbox" checked>保留消息时间</label><label><input type="checkbox">包含引用内容</label><label><input type="checkbox">导出附件列表</label></section>
    <button class="action" id="done">完成</button></dialog>""",
    """
    dialog[open]{display:flex;flex-direction:column;gap:10px;position:fixed;inset:auto 0 0;margin:auto auto 0;width:min(100%,720px);max-width:none;max-height:calc(100dvh - 12px);padding:8px 20px 20px;border-radius:32px 32px 0 0;transition:height .24s ease-out;animation:rise .24s ease-out}
    @keyframes rise{from{transform:translateY(100%)}}
    #grip{width:70px;align-self:center;background:none;min-height:22px;cursor:ns-resize;border:none}#grip:after{content:"";width:34px;height:4px;background:#555a6a;border-radius:5px}
    dialog section{flex:1;overflow:auto;align-content:start;padding:4px}dialog header{margin:0}
    #stops{justify-content:start}#done{min-height:42px}""",
    """
    const sheet=$('dialog'),grip=$('#grip'),stops=[.4,.6,.8,1],available=()=>innerHeight-12;
    let current=.6,y,h,moved=false,closed=0;
    function snap(value){current=value;sheet.style.height=Math.round(available()*value)+'px';
      $('#level').textContent='当前档位 '+Math.round(value*100)+'% · '+sheet.style.height;
      all('#stops button').forEach((b,i)=>b.setAttribute('aria-pressed',value===stops[i]));say($('#level').textContent)}
    function close(){if(!sheet.open)return;sheet.close();say('关闭回调 '+(++closed)+' 次 · 上次档位 '+Math.round(current*100)+'%')}
    stops.forEach(v=>{let b=document.createElement('button');b.textContent=v*100+'%';b.onclick=()=>snap(v);$('#stops').append(b)});
    $('#open').onclick=()=>{grip.hidden=!$('#dismiss').checked;sheet.showModal();snap(+$('#size').value)};
    backdrop(sheet,()=>{if($('#dismiss').checked)close()});
    $('#done').onclick=$('#close').onclick=close;
    drag(grip,e=>{y=e.clientY;h=sheet.offsetHeight;moved=false;sheet.style.transition='none'},e=>{
      moved=Math.abs(y-e.clientY)>3;sheet.style.height=clamp(h+y-e.clientY,80,available())+'px';
    },(_,cancel)=>{const r=sheet.offsetHeight/available();sheet.style.transition='';
      if(cancel)return snap(current);
      if(r<.27)return close();
      snap(stops.reduce((a,b)=>Math.abs(a-r)<Math.abs(b-r)?a:b))});
    grip.onclick=e=>{if(!e.detail||!moved)snap(stops[(stops.indexOf(current)+1)%4])};
    window.onresize=()=>{if(sheet.open)snap(current)};
    say('面板关闭 · 4 个停靠点');""")

    add('sidebar-column','自适应侧栏','切换窗口条件，观察文件栏、折叠铰链和收起偏好的优先级。','以缩略窗口模拟固定场景。窄窗使用覆盖层，宽窗普通侧列为 280 点，铰链为演示坐标。未模拟设备传感器、导航栈或系统滑动手势。',
    """
    <div class="stage"><div class="screen">
      <aside><h3 id="side">对话</h3><p>最近访问</p><b>读书笔记</b><b>本周计划</b><b>参考资料</b></aside>
      <article><button id="toggle">收起</button><div class="chat"><h3>今天想了解什么？</h3><span>输入消息…</span></div></article>
    </div></div>
    <div class="tools"><label><input type="checkbox" id="wide" checked>宽窗</label><label><input type="checkbox" id="collapsed">偏好收起</label><label><input type="checkbox" id="fold">竖向铰链</label><label><input type="checkbox" id="files">文件占列</label></div>""",
    """
    .screen{width:100%;display:flex;position:relative;background:var(--card);overflow:hidden;border:1px solid var(--line);border-radius:20px;min-height:290px}
    aside{flex:none;background:#14161c;padding:16px 10px;overflow:hidden;white-space:nowrap;border-right:1px solid var(--line)}
    aside p{margin:18px 0 8px}aside b{display:block;padding:6px 0;font-weight:400;color:#d6dce8}
    article{flex:1;min-width:0;text-align:center;padding:12px;display:flex;flex-direction:column}article button{align-self:flex-start}article .chat{margin:auto 0}article span{display:block;margin-top:24px;border:1px solid var(--line);background:#14161c;padding:10px;text-align:left;color:var(--muted);border-radius:18px}
    .small{max-width:380px}.small aside{position:absolute;inset:0 auto 0 0;box-shadow:0 0 0 500px #0007}.small article button{align-self:flex-end}""",
    """
    const wide=$('#wide'),collapsed=$('#collapsed'),files=$('#files'),fold=$('#fold'),side=$('aside'),toggle=$('#toggle');
    let overlay=false;
    function render(){
      const mode=!wide.checked?'overlay':files.checked?'yielded':fold.checked?'fold':collapsed.checked?'collapsed':'permanent';
      $('.screen').classList.toggle('small',!wide.checked);
      $('#side').textContent=mode==='yielded'?'文件':'对话';
      side.hidden=mode==='collapsed'||mode==='overlay'&&!overlay;
      side.style.width=mode==='overlay'?'min(400px,100% - 64px)':mode==='fold'?'46%':'35%';
      side.style.borderRight=mode==='fold'?'10px solid #27292b':'';
      toggle.hidden=['yielded','fold'].includes(mode);
      toggle.textContent=mode==='overlay'?(overlay?'关闭':'打开'):mode==='collapsed'?'展开':'收起';
      say(({overlay:'overlay · 覆盖侧栏，保留 64 点',yielded:'yielded · 文件面板优先',fold:'permanent · 避开铰链，忽略收起偏好',collapsed:'collapsed · 收起',permanent:'permanent · 常驻侧栏'})[mode]);
    }
    toggle.onclick=()=>{if(wide.checked)collapsed.checked=!collapsed.checked;else overlay=!overlay;render()};
    $('.tools').onchange=()=>{overlay=false;render()};
    document.onkeydown=e=>{if(e.key==='Escape'&&overlay){overlay=false;render()}};
    render();""")
