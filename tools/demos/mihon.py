"""Mihon Web adaptations. Material dependency defaults are not asserted here."""
def register(add):
    add('adaptive-sheet','自适应面板','比较手机底部滑入和平板居中淡入。手机模式可下拖关闭。','保留 350ms、56dp 门槛与平板关闭立即回调。CSS 像素模拟 dp，未复现 Android 嵌套滚动、fling 或窗口 Insets。',
    """
    <div class="stage"><section class="card"><span class="tag">书库</span><h2>阅读顺序</h2><p id="sort">按添加时间</p>
    <button class="action" id="open">更改排序</button></section></div>
    <div class="tools"><label><input type="checkbox" id="tablet">平板布局</label><label><input type="checkbox" id="implicit" checked>允许隐式关闭</label></div>
    <dialog aria-labelledby="label"><div id="grip"></div><div class="row"><h2 id="label">排序依据</h2><button id="close" class="ghost">取消</button></div>
    <div class="stack"><button>按添加时间</button><button>按最近阅读</button><button>按标题排序</button></div></dialog>""",
    """
    .card h2{margin-top:18px}button{border-radius:30px}
    dialog{width:min(100%,460px);max-width:100%;background:#1e212a;inset:auto 0 0;margin:auto auto 0;border-radius:24px 24px 0 0;padding:12px 24px 26px;transition:transform .35s;animation:slide .35s;color:#f1f3f8;border:1px solid #303542}
    dialog.tablet{inset:0;margin:auto;border-radius:24px;max-height:calc(100dvh - 32px);animation:fade .35s}
    dialog .stack{margin-top:20px;gap:6px}dialog .stack button{background:transparent;text-align:left;justify-content:start;border:0;padding:12px 16px;color:#d6dce8}
    dialog .stack [aria-pressed=true]{background:#1f3359;color:#93c5fd}
    #grip{padding:10px;cursor:ns-resize;display:grid;place-items:center}#grip:after{content:"";height:4px;width:36px;border-radius:8px;background:#4b5263}
    @keyframes slide{from{transform:translateY(100%)}}@keyframes fade{from{opacity:0}}""",
    """
    const sheet=$('dialog'),grip=$('#grip'),tablet=$('#tablet'),implicit=$('#implicit');
    let y=0,dy=0,closing=false,count=0;
    function close(){
      if(closing||!sheet.open)return;
      closing=true;
      const finish=()=>{sheet.close();sheet.style.transform='';closing=false;say('关闭回调 '+(++count)+' 次 · '+$('#sort').textContent)};
      if(tablet.checked||motion.matches)return finish();
      sheet.style.transform='translateY(100%)';setTimeout(finish,350);
    }
    $('#open').onclick=()=>{
      sheet.classList.toggle('tablet',tablet.checked);grip.hidden=tablet.checked||!implicit.checked;
      all('.stack button').forEach(b=>b.setAttribute('aria-pressed',b.textContent===$('#sort').textContent));
      sheet.showModal();say(tablet.checked?'平板 · 透明度过渡':'手机 · 下拖 56 px 关闭');
    };
    $('#close').onclick=close;
    all('.stack button').forEach(b=>b.onclick=()=>{if(!closing){$('#sort').textContent=b.textContent;close()}});
    backdrop(sheet,()=>{if(implicit.checked)close()});
    drag(grip,e=>{y=e.clientY;dy=0;sheet.style.transition='none'},e=>{dy=Math.max(0,e.clientY-y);sheet.style.transform='translateY('+dy+'px)'},(_,cancel)=>{sheet.style.transition='';if(!cancel&&dy>=56)close();else sheet.style.transform=''});
    say('选择呈现方式后打开面板');""")

    add('collapsible-box','折叠说明','点击行标题或用空格展开，再次操作时可反向收起。','标题行使用 24 / 12px 内距，箭头即时换向。内容采用网页网格行与淡入近似 AnimatedVisibility，240ms 是演示值。',
    """
    <div class="stage"><section class="card"><div class="book row"><div class="cover"></div><div><small>书库 · 连载中</small><h2>沿海列车</h2><p>更新至第 24 话</p></div></div>
    <button id="heading" aria-controls="info" aria-expanded="false"><span>作品简介</span><svg viewBox="0 0 24 24" width="20" height="20" stroke="currentColor" fill="none" stroke-width="2"><path id="arrow" d="M6 9l6 6 6-6"/></svg></button>
    <div id="info" inert><div><p>回到故乡的夏天，摄影师搭上沿海慢车，沿途收集即将消失的车站故事。</p><p>日常　·　旅行　·　短篇</p></div></div>
    </section></div>""",
    """
    .card{overflow:hidden;padding:0}.book{justify-content:start;gap:18px;padding:24px}
    .cover{width:78px;height:102px;border-radius:9px;background:url("../../../../../assets/demo-images/coastal-train.jpg") center/cover;border:1px solid #ffffff1c;flex:none}
    #heading{display:flex;width:100%;justify-content:space-between;border:none;border-radius:0;padding:12px 24px;background:var(--soft);font-size:14px;font-weight:600}
    #heading:focus-visible{outline-offset:-4px}
    #info{display:grid;grid-template-rows:0fr;opacity:0;transition:grid-template-rows .24s,opacity .24s}
    #info>div{min-height:0;overflow:hidden}#info p{margin:16px 24px;line-height:1.85}
    #heading[aria-expanded=true]+#info{grid-template-rows:1fr;opacity:1}""",
    """
    const header=$('#heading');
    header.onclick=()=>{
      const expanded=header.getAttribute('aria-expanded')==='false';
      header.setAttribute('aria-expanded',expanded);$('#info').inert=!expanded;
      $('#arrow').setAttribute('d',expanded?'M6 15l6-6 6 6':'M6 9l6 6 6-6');
      say(expanded?'展开 · 箭头向上':'收起 · 箭头向下');
    };
    say('初始收起 · 状态由组件自己保存');""")

    add('combined-progress','复合环形进度','拖动进度条。数值为零显示未知进度，达到 100% 后环仍继续旋转。','确定分支按 2 秒线性旋转，零值分支以 SVG 模拟 Material 动画。进度插值和未知环的 CSS 时长仅供演示。',
    """
    <div class="stage"><section class="card"><div class="row"><div><h3>下载离线章节</h3><p id="state">正在下载</p></div>
      <div id="meter" role="progressbar" aria-label="章节下载进度"><svg width="96" height="96" viewBox="0 0 100 100" aria-hidden="true">
        <circle r="43" cx="50" cy="50" stroke="#24344d"/><circle id="arc" r="43" cx="50" cy="50" stroke="#60a5fa" pathLength="100" stroke-linecap="round"/>
      </svg><strong></strong></div></div>
      <input aria-label="模拟进度" id="progress" type="range" min="0" max="100" value="38">
      <div class="actions"><button data-value="0">未知</button><button data-value="65">65%</button><button data-value="100">完成</button></div>
    </section></div>""",
    """
    #meter{display:grid;place-items:center;color:var(--accent)}#meter>*{grid-area:1/1}
    svg[aria-hidden]{animation:spin 2s linear infinite;fill:none;stroke-width:7}
    #arc{stroke-dasharray:100;transition:stroke-dashoffset .25s}
    #meter.unknown svg{animation-duration:1.1s}#progress{width:100%;margin:28px 0 18px}button{border-radius:30px}""",
    """
    const bar=$('#meter'),v=$('#progress');
    function update(){
      const n=+v.value;bar.classList.toggle('unknown',!n);
      if(n)bar.setAttribute('aria-valuenow',n);else bar.removeAttribute('aria-valuenow');
      $('#arc').style.strokeDashoffset=100-(n||28);
      $('strong').textContent=n?n+'%':'…';$('#state').textContent=!n?'正在准备':n===100?'已完成':'正在下载';
      say(!n?'未知进度 · 未设置 aria-valuenow':n===100?'进度已满 · 组件继续挂载':'确定进度 · '+n+'%');
    }
    all('[data-value]').forEach(b=>b.onclick=()=>{v.value=b.dataset.value;update()});v.oninput=update;update();""")

    add('two-panel','双栏宽度分配','改变模拟窗口宽度与安全边距，或切换从右到左的布局方向。','按逻辑 dp 计算并等比例缩略显示。宽度超过 900dp 后首列封顶 450dp。滑杆只改变测试窗口，原组件没有分隔条拖拽。',
    """
    <div class="stage"><div class="frame"><div class="panes"><section><b>书库分类</b><h2 id="start"></h2><p>正在阅读</p><p>已收藏</p></section>
    <article><b>全部作品</b><h2 id="end"></h2><div class="covers"><i></i><i></i><i></i></div></article></div></div></div>
    <div class="tools"><label>窗口<input aria-label="窗口宽度" id="width" type="range" min="400" max="1400" step="10" value="1100"></label>
    <label>单边留空<input aria-label="单侧边距" id="inset" type="range" min="0" max="80" value="20"></label><label><input id="rtl" type="checkbox">RTL</label></div>""",
    """
    .frame{background:#12151d;outline:1px solid #2b3140;border-radius:16px;overflow:hidden;width:100%}
    .panes{display:grid;background:var(--card);min-height:236px}
    .panes>*{padding:clamp(8px,2vw,22px);min-width:0}.panes h2{margin:8px 0 24px;color:var(--accent);font-size:clamp(15px,3vw,23px)}
    section{background:var(--soft)}section p{margin-top:12px}.covers{display:flex;gap:6%}i{background:url("../../../../../assets/demo-images/coastal-train.jpg") center/cover;aspect-ratio:.72;width:29%;max-width:84px;border-radius:7px;border:1px solid #ffffff1c}
    i:nth-child(2){background-image:url("../../../../../assets/demo-images/ocean-arch.jpg")}i:nth-child(3){background-image:url("../../../../../assets/demo-images/ember-canyon.jpg")}
    .tools label{max-width:100%}""",
    """
    function layout(){
      const w=+$('#width').value,edge=+$('#inset').value,available=w-2*edge,a=Math.min(450,available/2),b=available-a;
      $('.frame').style.paddingInline=100*edge/w+'%';
      $('.panes').style.gridTemplateColumns=a+'fr '+b+'fr';$('.panes').dir=$('#rtl').checked?'rtl':'ltr';
      $('#start').textContent=a+' dp';$('#end').textContent=b+' dp';say(w+' − 2 × '+edge+' = '+available+' dp · 首列 '+a+' / 末列 '+b);
    }
    $('.tools').oninput=layout;layout();""")
