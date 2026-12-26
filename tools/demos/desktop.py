"""Browser studies for the Cherry Studio desktop component contracts."""
def register(add):
    add('button','操作按钮','切换按钮样式，提交后再试一次点击。','用原生 button 演示忙碌互斥与视觉变体。延迟模拟保存，不实现 Radix Slot 或真实写入。',
    """
    <div class="stage"><section class="card">
      <h3>保存对话模板</h3><p>周报摘要 · 个人工作区</p>
      <div class="row"><span class="muted" id="counter">尚未保存</span><button id="save"><span class="spin" hidden></span><span id="label">保存模板</span></button></div>
    </section></div>
    <div class="tools"><label>样式<select id="variant"><option value="default">默认</option><option value="outline">描边</option><option value="danger">危险</option><option value="link">链接</option></select></label>
    <label><input id="disable" type="checkbox">禁用</label><label><input id="invalid" type="checkbox">无效状态</label></div>""",
    """
    #save{font-size:13px;gap:6px;min-height:30px;padding:5px 10px;border-radius:6px;box-shadow:0 1px 2px #0001}
    #save.default{color:#101216;background:#e8ebf2;border-color:#e8ebf2}#save.default:hover{background:#fff}
    #save.danger{background:#c62832;color:white}#save.link{border-color:transparent;box-shadow:none;text-decoration:underline}
    #save[aria-invalid=true]{border-color:#e33b3b;box-shadow:0 0 0 3px #e33b3b33}""",
    """
    const save=$('#save');let busy=false,count=0;
    function update(){
      save.disabled=busy||$('#disable').checked;save.className=$('#variant').value;
      save.setAttribute('aria-invalid',$('#invalid').checked);
      save.setAttribute('aria-busy',busy);$('.spin').hidden=!busy;
      $('#label').textContent=busy?'保存中':'保存模板';
      say((busy?'正在保存':save.disabled?'禁止提交':'可以提交')+' · 已提交 '+count+' 次');
    }
    $('.tools').onchange=update;
    save.onclick=()=>{if(save.disabled)return;count++;busy=true;update();setTimeout(()=>{busy=false;$('#counter').textContent='已保存 '+count+' 次';update()},1200)};
    update();""")

    add('dialog','模态对话框','打开对话框，试试 Tab、Esc 和点击遮罩。','使用原生 dialog 管理焦点，模拟 Radix 的保留退出。未接入 Electron 键盘层。另一动效模式仅淡入，未额外添加缩放。',
    """
    <div class="stage"><section class="card row"><div><h3>阅读清单</h3><small id="note">8 条对话 · 未归档</small></div><button class="action" id="open">归档清单</button></section></div>
    <div class="tools"><label><input id="allow" type="checkbox" checked>点击遮罩关闭</label>
    <label>动效<select id="motion"><option>方向淡入</option><option>仅淡入</option></select></label></div>
    <dialog id="modal" aria-labelledby="question"><h2 id="question">归档这份清单？</h2><p>清单会从当前工作区移出，之后可在归档中找到。</p>
    <div class="actions"><button id="cancel">取消</button><button id="apply" class="action">确认归档</button></div></dialog>""",
    """
    dialog{border-radius:24px;padding:24px;max-width:min(424px,calc(100vw - 30px))}
    dialog[open]{animation:enter 260ms cubic-bezier(.16,1,.3,1)}
    dialog[open]::backdrop{background:#0008;animation:shade 220ms cubic-bezier(.16,1,.3,1)}
    dialog[open].exit,dialog[open].exit::backdrop{animation:shadeOut 200ms cubic-bezier(.4,0,1,1) both}
    dialog[open].exit{animation-name:leave;animation-direction:normal;pointer-events:none}
    @keyframes enter{from{opacity:0;transform:translateY(var(--delta))}}
    @keyframes leave{to{opacity:0;transform:translateY(var(--delta))}}
    @keyframes shade{from{opacity:0}to{opacity:1}}@keyframes shadeOut{to{opacity:0}}""",
    """
    const modal=$('#modal'), opener=$('#open');
    opener.onclick=()=>{modal.style.setProperty('--delta',$('#motion').selectedIndex?'0px':'16px');modal.showModal();$('#cancel').focus();say('模态已打开 · Tab 在窗口内循环')};
    function close(){
      if(!modal.open||modal.classList.contains('exit'))return;
      modal.classList.add('exit');say('退出中 · 保留节点');
      setTimeout(()=>{modal.close();modal.classList.remove('exit');opener.focus();say('窗口关闭 · 焦点已返回')},ms(200));
    }
    modal.oncancel=e=>{e.preventDefault();close()};
    modal.onclick=e=>{
      const b=modal.getBoundingClientRect();
      if(e.target===modal&&$('#allow').checked&&(e.clientX<b.x||e.clientX>b.right||e.clientY<b.y||e.clientY>b.bottom))close();
    };
    $('#cancel').onclick=close;
    $('#apply').onclick=()=>{if(!modal.classList.contains('exit'))$('#note').textContent='8 条对话 · 已归档';close()};
    say('窗口关闭 · 焦点在主页面');""")

    add('resource-pane','可调资源栏','拖动分隔线或按左右方向键调整宽度。输入筛选词后收起再展开。','以可滚动的桌面视口演示 540px 窄窗策略。CSS ease-in-out 近似 Motion，保留筛选和宽度至页面重置。未写入应用缓存。',
    """
    <div class="stage"><div class="window">
      <div class="bar row"><button id="toggle" aria-controls="pane">收起资源栏</button><small>工作区 / 资料库</small></div>
      <div class="workspace"><section id="pane"><div id="inside"><input aria-label="筛选资料" type="search" id="find" placeholder="筛选资料">
      <div class="list"><button>设计规范</button><button>阅读摘录</button><button>项目笔记</button></div></div>
      <div role="separator" aria-label="资源栏宽度" aria-valuemin="200" aria-valuemax="360" aria-orientation="vertical" tabindex="0" id="handle"></div></section>
      <article><h3>设计规范</h3><p>团队共享文档</p><i></i><i></i><i></i></article></div>
    </div></div>
    <div class="tools"><label><input type="checkbox" id="narrow">模拟窄窗 520px</label><button id="restore">恢复 240px</button></div>""",
    """
    .stage{display:block;overflow-x:auto;min-height:0;padding:16px}
    .window{min-width:540px;overflow:hidden;background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow)}
    .window.small{min-width:0;width:min(520px,100%)}
    .bar{padding:10px;border-bottom:1px solid var(--line)}.workspace{display:flex;height:275px;overflow:hidden}
    #pane{position:relative;flex:none;background:#15171e;transition:width .3s ease-in-out,opacity .3s}
    #inside{overflow:hidden;height:100%;padding-block:14px}#inside input,.list{margin:0 12px;width:calc(100% - 24px)}
    .list button{border:0;display:flex;width:100%;margin-top:6px;background:transparent;justify-content:start;color:#d6dbe6}
    .list button:hover{background:#252936}.list button[hidden]{display:none}
    #handle{position:absolute;inset:0 -5px 0 auto;width:10px;cursor:col-resize;background:linear-gradient(90deg,transparent 46%,var(--line) 46% 57%,transparent 57%)}
    #handle:hover,#handle:focus{background:#34d39955}
    article{padding:22px;flex:1;min-width:138px}i{display:block;height:9px;background:#262a36;margin-top:18px;border-radius:5px}i:last-child{width:70%}""",
    """
    let width=240,open=true,startX,initial,collapse=false;
    const pane=$('#pane'),handle=$('#handle'),toggle=$('#toggle');
    function paint(){
      pane.style.width=(open?width:0)+'px';pane.style.opacity=open?1:0;pane.inert=!open;
      handle.setAttribute('aria-valuenow',width);toggle.setAttribute('aria-expanded',open);
      toggle.textContent=open?'收起资源栏':'展开资源栏';
      say(open?'资源栏 '+width+' px · 范围 200 – 360 px':'已收起 · 保留筛选条件与内容节点')
    }
    toggle.onclick=()=>{open=!open;paint()};
    $('#narrow').onchange=e=>{$('.window').classList.toggle('small',e.target.checked);open=!e.target.checked;toggle.disabled=!open;paint()};
    $('#restore').onclick=()=>{width=240;open=!$('#narrow').checked;paint()};
    handle.onkeydown=e=>{if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();width=clamp(({Home:200,End:360,ArrowLeft:width-10,ArrowRight:width+10})[e.key],200,360);paint()};
    drag(handle,e=>{startX=e.clientX;initial=width;pane.style.transition='none';collapse=false},
      e=>{const dx=e.clientX-startX;collapse=initial+dx<200&&dx<=-200;width=clamp(Math.round(initial+dx),200,360);paint();if(collapse)say('松开以收起')},
      (_,cancel)=>{pane.style.transition='';if(cancel)width=initial;else if(collapse){open=false;width=240;toggle.focus()}paint()});
    $('#find').oninput=e=>all('.list button').forEach(b=>b.hidden=!b.textContent.includes(e.target.value));
    all('.list button').forEach(b=>b.onclick=()=>$('article h3').textContent=b.textContent);
    paint();""")

    add('sidebar-width-policy','侧栏宽度策略','慢慢拖动到 50 与 120 之间，观察松手前后的宽度。','滑杆模拟连续拖动，提交值保存在本页。隐藏时布局不绘制列，数值栏仍展示策略返回值。未模拟窗口存储。',
    """
    <div class="stage"><div class="shell">
      <aside><div><b>＋</b><span>新建话题</span></div><div><b>⌕</b><span>搜索</span></div><div><b>☆</b><span>收藏</span></div><div><b>☰</b><span>知识库</span></div></aside>
      <section><small>布局模式</small><h2 id="kind"></h2><p id="read"></p></section></div></div>
    <div class="tools"><button id="hide">隐藏</button><input type="range" id="width" aria-label="侧栏宽度" min="0" max="280" value="164"><button id="icons">图标</button><button id="full">完整</button></div>""",
    """
    .shell{display:flex;background:var(--card);border-radius:16px;overflow:auto;width:100%;border:1px solid var(--line)}
    aside{background:#14161c;flex:none;overflow:hidden;padding-block:14px;border-right:1px solid var(--line)}aside div{display:flex;align-items:center;height:45px;white-space:nowrap;color:#d6dce8}aside b{font-size:21px;width:50px;text-align:center;flex:none}
    section{min-width:130px;align-self:center;text-align:center;flex:1;padding:12px}section h2{margin:8px 0}""",
    """
    let saved=164;
    const range=$('#width');
    function show(){
      const width=+range.value,kind=width<20?'hidden':width<120?'icon':'full',display=kind==='icon'&&width<=50?50:width;
      $('aside').style.width=(kind==='hidden'?0:display)+'px';
      all('aside span').forEach(s=>s.hidden=kind!=='full');
      $('#kind').textContent=kind;
      $('#read').textContent='显示宽 '+display+' px';
      say('输入 '+width+' px · 已存 '+saved+' px');
    }
    function commit(){const x=+range.value;saved=x>50&&x<120?50:x;range.value=saved;show()}
    range.oninput=show;range.onchange=commit;
    for(const [id,v] of Object.entries({hide:0,icons:50,full:164}))$('#'+id).onclick=()=>{range.value=v;commit()};
    show();""")
