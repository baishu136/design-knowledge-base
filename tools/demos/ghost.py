"""Independent Web studies for Ghost Downloader 3 desktop Fluent components."""


def register(add):
    add(
        'task-card',
        'TaskCard 任务卡片与多选工作台',
        '点击不同区域体验分热区语义（点已完成文件名打开、点详情行看信息、点空白选中）；支持 Shift 范围选与校验进度环。',
        '独立 Web 复现 app/view/cards/task_cards.py 与 task_page.py 的 60 px 卡片、多态按钮、16 px 内嵌校验环与悬浮命令栏；不含真实文件 I/O、Shell COM 拖拽与虚拟回收内存释放。',
        """
        <div class="stage gd-stage">
          <div id="list" class="gd-list"></div>
          <div id="bar" class="gd-cmd" hidden>
            <span id="sel-cnt">已选 0 项</span>
            <button id="bulk-pause" type="button">暂停所选</button>
            <button id="bulk-clear" type="button">取消多选</button>
          </div>
        </div>
        <div class="tools">
          <button id="multi">切换多选模式</button>
          <button id="verify">切换首项校验环</button>
        </div>""",
        """
        .gd-stage{display:flex;flex-direction:column;gap:12px;align-items:stretch;justify-content:center;position:relative}
        .gd-list{display:grid;gap:8px;width:100%}
        .t-card{position:relative;min-height:60px;padding:8px 12px 12px;border-radius:8px;background:var(--card);border:1px solid var(--line);display:flex;align-items:center;gap:10px;cursor:pointer;overflow:hidden}
        .t-card.sel{border-color:#4cc2ff;box-shadow:inset 0 0 0 1px #4cc2ff;background:#4cc2ff14}
        .t-chk{width:18px;height:18px;flex:none}
        .t-ico{width:34px;height:34px;border-radius:7px;background:#142c42;color:#7dd3fc;display:grid;place-items:center;font-weight:700;font-size:12px;flex:none}
        .t-meta{min-width:0;flex:1;display:grid;gap:2px}
        .t-name{font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;justify-self:start;background:none;border:0;min-height:0;padding:0;cursor:pointer;color:var(--ink)}
        .t-name.done:hover{text-decoration:underline;color:#7dd3fc}
        .t-info{font-size:12px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;justify-self:start;background:none;border:0;min-height:0;padding:0;font-weight:400}
        .t-acts{display:flex;gap:6px;flex:none}
        .t-acts button{width:32px;height:32px;min-height:0;padding:0;border-radius:6px;position:relative}
        .t-bar{position:absolute;left:4px;right:4px;bottom:2px;height:4px;border-radius:2px;background:#0067c0;transform-origin:left}
        .t-bar.paused{background:#9d5d00}
        .ring-svg{width:16px;height:16px}
        .gd-cmd{align-self:center;display:flex;align-items:center;gap:10px;padding:7px 14px;border-radius:10px;background:var(--card);border:1px solid var(--line);box-shadow:0 8px 28px #0002;font-size:13px}""",
        """
        const tasks=[
          {id:'1',name:'Ghost-Downloader-4.7.1.zip',ext:'ZIP',status:'running',pct:64,info:'48.20 MB/s · 剩余 12s · 124.50 MB',verifying:false},
          {id:'2',name:'Ubuntu-24.04-desktop.iso',ext:'ISO',status:'paused',pct:38,info:'已暂停 · 2.15 GB / 5.60 GB',verifying:false},
          {id:'3',name:'Design-Spec-Archive.pdf',ext:'PDF',status:'done',pct:100,info:'已完成 · 18.40 MB · 点击文件名打开',verifying:false},
        ];
        const sel=new Set();let multi=false,anchor=0;
        function render(){
          const list=$('#list');list.replaceChildren();
          tasks.forEach((t,idx)=>{
            const card=document.createElement('div');card.className='t-card'+(sel.has(t.id)?' sel':'');
            card.innerHTML=`${multi?`<input class="t-chk" type="checkbox" ${sel.has(t.id)?'checked':''} aria-label="选择 ${t.name}">`:''}<div class="t-ico">${t.ext}</div><div class="t-meta"><button class="t-name ${t.status==='done'?'done':''}" type="button">${t.name}</button><button class="t-info" type="button">${t.verifying?'校验 SHA-256 中 · 72%':t.info}</button></div><div class="t-acts"><button class="act-main" type="button" title="${t.status==='running'?'暂停':t.status==='paused'?'继续':'打开文件'}">${t.status==='running'?'❚❚':t.status==='paused'?'▶':'↗'}</button><button class="act-chk" type="button" title="${t.verifying?'取消校验':'校验文件'}">${t.verifying?'<svg class="ring-svg" viewBox="0 0 20 20"><circle cx="10" cy="10" r="8" fill="none" stroke="#ccc" stroke-width="2"/><circle cx="10" cy="10" r="8" fill="none" stroke="#0067c0" stroke-width="2" stroke-dasharray="36 50" transform="rotate(-90 10 10)"/><rect x="7" y="7" width="6" height="6" rx="1.5" fill="#0067c0"/></svg>':'✓'}</button></div>${t.status!=='done'?`<i class="t-bar ${t.status==='paused'?'paused':''}" style="transform:scaleX(${t.pct/100})"></i>`:''}`;
            card.onclick=e=>{
              if(e.target.closest('.t-acts'))return;
              if(e.target.closest('.t-name')&&t.status==='done'){say('点击已完成文件名 · 打开 '+t.name);return}
              if(e.target.closest('.t-info')){say('点击信息行 · 打开详情抽屉（'+t.name+'）');return}
              multi=true;
              if(e.shiftKey){const [a,b]=[Math.min(anchor,idx),Math.max(anchor,idx)];for(let i=a;i<=b;i++)sel.add(tasks[i].id)}
              else{if(sel.has(t.id))sel.delete(t.id);else sel.add(t.id);anchor=idx}
              render();say('已选 '+sel.size+' 项（Shift+点击支持范围选择）');
            };
            card.querySelector('.act-main').onclick=e=>{
              e.stopPropagation();
              if(t.status==='done'){say('打开已完成文件 · '+t.name);return}
              t.status=t.status==='running'?'paused':'running';
              t.info=t.status==='running'?'48.20 MB/s · 运行中':'已暂停 · 断点已保留';
              render();say(t.name+' · '+(t.status==='running'?'继续下载':'已暂停'));
            };
            card.querySelector('.act-chk').onclick=e=>{
              e.stopPropagation();t.verifying=!t.verifying;render();
              say(t.name+(t.verifying?' · 校验中（16 px 内嵌进度环）':' · 已取消校验'));
            };
            list.append(card);
          });
          $('#bar').hidden=sel.size===0;$('#sel-cnt').textContent='已选 '+sel.size+' 项';
        }
        $('#multi').onclick=()=>{multi=!multi;if(!multi)sel.clear();render();say(multi?'多选模式已开启':'已退出多选模式')};
        $('#verify').onclick=()=>{tasks[0].verifying=!tasks[0].verifying;render();say(tasks[0].verifying?'首项开启 16 px 校验环':'首项关闭校验环')};
        $('#bulk-pause').onclick=()=>{tasks.forEach(t=>{if(sel.has(t.id)&&t.status==='running'){t.status='paused';t.info='已批量暂停'}});render();say('已暂停所选任务')};
        $('#bulk-clear').onclick=()=>{sel.clear();multi=false;render();say('已清空多选')};
        render();say('定高 60 px 卡片 · 支持分热区点击与 Shift 多选');""",
    )

    add(
        'segmented-progress-bar',
        'SegmentedProgressBar 多线程分段进度条',
        '点击推进分段下载或拆分新线程，观察 16 ms 指数趋近（0.25）平滑生长与相邻分块自动融合。',
        '独立复现 features/http_pack/cards.py 的 FILL_EASING=0.25、16 ms 补间、相邻重叠合并及运行/暂停/错误语义色。',
        """
        <div class="stage">
          <section class="card seg-card">
            <div class="row"><h3>HTTP 多线程分块下载</h3><span id="pct" class="tag">0%</span></div>
            <p id="meta">4 个 Range 分块 · 指数系数 0.25 / 16 ms</p>
            <div class="bar-track" aria-label="分段进度条" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
              <canvas id="seg-cv" width="380" height="8"></canvas>
            </div>
            <div class="row" style="margin-top:14px"><small id="spans">合并段数：4</small><small id="state-lbl">运行中</small></div>
          </section>
        </div>
        <div class="tools">
          <button id="step" class="action">推进一次采样</button>
          <button id="split">窃取/拆分新分块</button>
          <select id="mode" aria-label="状态色"><option value="run">运行中（主题色）</option><option value="pause">暂停（#9D5D00）</option><option value="err">错误（#C42B1C）</option></select>
        </div>""",
        """
        .seg-card{width:min(100%,420px)}
        .bar-track{width:100%;height:8px;border-radius:4px;background:#292e3b;overflow:hidden;padding:2px 0}
        #seg-cv{display:block;width:100%;height:4px}""",
        """
        const cv=$('#seg-cv'),ctx=cv.getContext('2d'),TOTAL=1000;
        let segs=[{start:0,end:250,pos:80,shown:80},{start:250,end:500,pos:310,shown:310},{start:500,end:750,pos:560,shown:560},{start:750,end:1000,pos:820,shown:820}];
        let mode='run',timer=0;
        const colors={run:'#0067c0',pause:'#9D5D00',err:'#C42B1C'};
        function merged(){
          const raw=segs.filter(s=>s.shown>s.start).map(s=>[s.start,s.shown]).sort((a,b)=>a[0]-b[0]);
          const out=[];
          for(const [a,b] of raw){if(out.length&&a<=out.at(-1)[1]+1)out.at(-1)[1]=Math.max(out.at(-1)[1],b);else out.push([a,b])}
          return out;
        }
        function draw(){
          ctx.clearRect(0,0,cv.width,cv.height);ctx.fillStyle=colors[mode];
          const sp=merged();
          for(const [a,b] of sp){
            const x=a/TOTAL*cv.width,w=Math.max(2,(b-a)/TOTAL*cv.width);
            ctx.beginPath();ctx.roundRect(x,0,w,4,2);ctx.fill();
          }
          const done=segs.reduce((s,x)=>s+(x.pos-x.start),0),p=Math.round(done/TOTAL*100);
          $('#pct').textContent=p+'%';$('.bar-track').setAttribute('aria-valuenow',String(p));
          $('#spans').textContent='活跃分块 '+segs.length+' · 融合段 '+sp.length;
        }
        function tick(){
          let active=false;
          for(const s of segs){
            const d=s.pos-s.shown;
            if(d>1&&!motion.matches){s.shown+=d*.25;active=true}else s.shown=s.pos;
          }
          draw();
          if(!active){clearInterval(timer);timer=0}
        }
        function kick(){if(!timer)timer=setInterval(tick,16);tick()}
        $('#step').onclick=()=>{
          segs.forEach(s=>{s.pos=Math.min(s.end,s.pos+55)});kick();
          say('1 Hz 采样更新 · 16 ms 指数平滑补间并自动融合');
        };
        $('#split').onclick=()=>{
          const big=segs.find(s=>s.end-s.pos>60);
          if(!big){say('已无足够剩余空间拆分');return}
          const mid=Math.round((big.pos+big.end)/2);
          segs.push({start:mid,end:big.end,pos:mid+35,shown:mid});big.end=mid;kick();
          say('新增子线程分块 ['+mid+', '+segs.at(-1).end+'] · 从起点平滑生长');
        };
        $('#mode').onchange=e=>{mode=e.target.value;$('#state-lbl').textContent={run:'运行中',pause:'已暂停',err:'出错'}[mode];draw();say('状态色切换 · '+$('#state-lbl').textContent)};
        draw();say('初始 4 分块已就位 · 点击推进采样');""",
    )

    add(
        'acrylic-popup-stack',
        'PopupStack 桌面亚克力堆叠弹窗',
        '推送通知或任务卡片观察 333 ms 滑入、250 ms 队列重排与 167 ms 滑出；可向右拖拽卡片超过 1/3 宽度关闭。',
        '独立复现 app/platform/desktop_notification.py 的 333/167/250 ms 三段曲线、长驻沉底队列与右滑 width/3 阈值；用网页半透明背景模拟 Win11 Accent Acrylic，不含操作系统窗口置顶。',
        """
        <div class="stage pop-stage">
          <div id="stack" class="pop-stack" aria-live="polite"></div>
        </div>
        <div class="tools">
          <button id="add-note" class="action">推送通知</button>
          <button id="add-task">推送长驻任务卡</button>
          <button id="dismiss-top">关闭顶项</button>
        </div>""",
        """
        .pop-stage{
          position:relative;display:block;min-height:330px;overflow:hidden;
          background:
            radial-gradient(ellipse 68% 58% at 32% 45%,#2e7de9aa,transparent 65%),
            radial-gradient(ellipse 52% 48% at 68% 60%,#7b52d999,transparent 62%),
            radial-gradient(circle at 20% 82%,#38bdf866,transparent 48%),
            linear-gradient(145deg,#0f1a33,#182b52 55%,#121c34);
        }
        .pop-stage::after{
          content:"";position:absolute;inset:auto 0 0;height:28px;
          background:rgba(16,20,30,.72);backdrop-filter:blur(10px);border-top:1px solid #ffffff1a;pointer-events:none;
        }
        .pop-stack{position:absolute;right:12px;bottom:34px;width:min(calc(100% - 24px),340px);height:280px;pointer-events:none}
        .pop{position:absolute;right:0;bottom:0;width:100%;padding:12px 14px;border-radius:8px;background:rgba(28,33,44,.76);color:#f3f6fb;backdrop-filter:blur(18px) saturate(1.4);border:1px solid rgba(255,255,255,.16);box-shadow:0 12px 32px #0006;pointer-events:auto;touch-action:pan-y;user-select:none;transition:transform 250ms cubic-bezier(.55,.55,0,1)}
        .pop.enter{transform:translateX(calc(100% + 16px))}
        .pop.in{transition:transform 333ms cubic-bezier(0,0,0,1)}
        .pop.out{transition:transform 167ms cubic-bezier(1,0,1,1);transform:translateX(calc(100% + 24px))!important;pointer-events:none}
        .pop-hd{display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#b8c3d6;margin-bottom:4px}
        .pop-x{width:24px;height:24px;min-height:0;padding:0;border:0;background:transparent;color:#d6deeb;opacity:.65}
        .pop:hover .pop-x,.pop:focus-within .pop-x{opacity:1}
        .pop strong{display:block;font-size:13px;color:#fff}.pop small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#c3cede}
        .pop-bar{height:3px;border-radius:2px;background:#4cc2ff;margin-top:8px;width:62%}""",
        """
        const stack=$('#stack');let seq=0;const items=[];
        function arrange(){
          const ordered=[...items.filter(i=>i.long),...items.filter(i=>!i.long)];
          let y=0;
          ordered.forEach(item=>{
            item.y=y;
            if(!item.exiting)item.el.style.transform=`translate(0px, ${-y}px)`;
            y+=item.el.offsetHeight+8;
          });
        }
        function removeItem(item,reason){
          if(item.exiting)return;item.exiting=true;
          const idx=items.indexOf(item);if(idx>=0)items.splice(idx,1);
          item.el.classList.remove('in');item.el.classList.add('out');
          item.el.style.transform=`translate(calc(100% + 24px), ${-item.y}px)`;
          arrange();say(reason+' · 167 ms 滑出，其余 250 ms 重排');
          setTimeout(()=>item.el.remove(),ms(180));
        }
        function push(isLong){
          if(items.length>=3){const old=items.find(i=>!i.long)||items[0];removeItem(old,'超上限淘汰旧项')}
          const id=++seq,el=document.createElement('article');el.className='pop enter';
          el.innerHTML=`<div class="pop-hd"><span>Ghost Downloader · ${isLong?'长驻任务':'通知'} #${id}</span><button class="pop-x" type="button" aria-label="关闭">×</button></div><strong>${isLong?'Linux-Kernel.tar.xz · 62%':'下载已完成'}</strong><small>${isLong?'34.8 MB/s · 沉底优先保留':'Archive-'+id+'.zip 已保存至下载目录'}</small>${isLong?'<div class="pop-bar"></div>':''}`;
          const item={id,el,long:isLong,y:0,exiting:false};
          items.push(item);stack.append(el);
          el.querySelector('.pop-x').onclick=()=>removeItem(item,'点击关闭');
          let sx=0,dx=0;
          drag(el,e=>{sx=e.clientX;dx=0;el.style.transition='none'},
            e=>{dx=Math.max(0,e.clientX-sx);el.style.transform=`translate(${dx}px, ${-item.y}px)`},
            (_,cancel)=>{
              el.style.transition='';
              if(!cancel&&dx>el.offsetWidth/3)removeItem(item,'右滑超 1/3 宽度关闭');
              else{el.style.transform=`translate(0px, ${-item.y}px)`;if(dx>4)say('右滑不足 1/3 · 250 ms 回弹')}
            });
          arrange();
          el.style.transform=`translate(calc(100% + 16px), ${-item.y}px)`;
          requestAnimationFrame(()=>{el.classList.remove('enter');el.classList.add('in');el.style.transform=`translate(0px, ${-item.y}px)`});
          say('新增'+(isLong?'长驻任务卡（沉底）':'短时通知（叠顶）')+' · 333 ms 滑入');
        }
        $('#add-note').onclick=()=>push(false);$('#add-task').onclick=()=>push(true);
        $('#dismiss-top').onclick=()=>{const top=items.findLast(i=>!i.long)||items.at(-1);if(top)removeItem(top,'关闭顶项')};
        push(true);push(false);""",
    )

    add(
        'dual-mode-task-draft-dialog',
        'TaskDraftDialog 双模态任务草稿对话框',
        '在“主窗遮罩”与“独立置顶窗口”间热切换，保留已解析草稿；点击文件名可原位重命名（仅选主干不含扩展名）。',
        '独立复现 app/view/dialogs/task_draft.py 的内容树无损迁移、置顶 PinButton 与 EditableLabel 行内主干选区；不含真实网络链接解析。',
        """
        <div class="stage drf-stage">
          <div id="shell" class="drf-shell mask">
            <div id="titlebar" class="drf-tb" hidden>
              <span>新建下载任务 · 独立窗口</span>
              <button id="pin" type="button" aria-pressed="false">置顶</button>
            </div>
            <div id="content" class="drf-body">
              <textarea id="urls" rows="2" aria-label="下载链接">https://example.invalid/release-4.7.1.zip</textarea>
              <div class="drf-row">
                <span class="tag">HTTP</span>
                <button id="fname" class="ed-lbl" type="button">release-4.7.1.zip</button>
                <input id="fedit" type="text" hidden aria-label="编辑文件名">
                <small>124.50 MB</small>
              </div>
              <div class="actions"><button id="commit" class="action" type="button">立即下载</button></div>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="swap" class="action">切换为独立窗口</button>
        </div>""",
        """
        .drf-stage{background:transparent}
        .drf-shell{width:min(100%,460px);background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 16px 46px #0006;overflow:hidden}
        .drf-shell.standalone{border-radius:4px;border-color:#4cc2ff88}
        .drf-shell.pinned{box-shadow:0 0 0 2px #4cc2ff,0 16px 40px #0006}
        .drf-tb{display:flex;align-items:center;justify-content:space-between;height:34px;padding:0 10px;background:var(--soft);border-bottom:1px solid var(--line);font-size:12px;font-weight:600}
        #pin{min-height:24px;padding:2px 8px;font-size:12px}
        .drf-body{padding:14px;display:grid;gap:10px}
        #urls{width:100%;font:12px/1.5 Consolas,monospace;padding:8px;border:1px solid var(--line);border-radius:6px;resize:none}
        .drf-row{display:flex;align-items:center;gap:8px;min-height:35px;padding:4px 8px;border-radius:6px;background:var(--soft)}
        .ed-lbl{position:relative;border:0;background:transparent;padding:2px 0;min-height:0;font-weight:600;margin-right:auto}
        .ed-lbl::after{content:"";position:absolute;left:0;bottom:0;height:1px;width:100%;background:currentColor;transform-origin:left;transform:scaleX(0);transition:transform 150ms cubic-bezier(.22,1,.36,1)}
        .ed-lbl:hover::after,.ed-lbl:focus-visible::after{transform:scaleX(1)}
        #fedit{flex:1;padding:3px 6px;font-size:13px}""",
        """
        const shell=$('#shell'),tb=$('#titlebar'),pin=$('#pin'),fname=$('#fname'),fedit=$('#fedit');
        let standalone=false,pinned=false,committed=0;
        $('#swap').onclick=()=>{
          standalone=!standalone;
          shell.classList.toggle('standalone',standalone);shell.classList.toggle('mask',!standalone);
          tb.hidden=!standalone;if(!standalone){pinned=false;shell.classList.remove('pinned');pin.setAttribute('aria-pressed','false')}
          $('#swap').textContent=standalone?'切回主窗遮罩':'切换为独立窗口';
          say((standalone?'独立窗口态':'主窗遮罩态')+' · 草稿与文件名状态完整保留');
        };
        pin.onclick=()=>{pinned=!pinned;pin.setAttribute('aria-pressed',String(pinned));shell.classList.toggle('pinned',pinned);say(pinned?'独立窗口已置顶（HWND_TOPMOST）':'已取消置顶')};
        fname.onclick=()=>{
          const name=fname.textContent,dot=name.lastIndexOf('.');
          fedit.value=name;fname.hidden=true;fedit.hidden=false;fedit.focus();
          fedit.setSelectionRange(0,dot>0?dot:name.length);
          say('行内编辑 · 已自动仅选中主干（不含扩展名）');
        };
        function closeEdit(save){
          if(fedit.hidden)return;
          if(save&&fedit.value.trim())fname.textContent=fedit.value.trim();
          fedit.hidden=true;fname.hidden=false;fname.focus();
          say(save?'已更新文件名 · '+fname.textContent:'已按 Esc 撤销重命名');
        }
        fedit.onkeydown=e=>{if(e.key==='Enter')closeEdit(true);else if(e.key==='Escape')closeEdit(false)};
        fedit.onblur=()=>closeEdit(true);
        $('#commit').onclick=()=>{committed++;say('已提交草稿 · '+fname.textContent+'（第 '+committed+' 次）')};
        say('主窗遮罩态 · 悬停文件名见 150 ms 下划线');""",
    )

    add(
        'collapsible-setting-group-nav',
        'CollapsibleSettingCardGroup 设置组与目录',
        '点击组标题以 200 ms OutCubic 折叠展开，支持上移/下移调序、关键词跨组过滤与左侧目录锚点跳转。',
        '独立复现 app/view/components/setting_card_group.py 的 200 ms 折叠、164 px 目录联动与组序调整；未模拟 Qt CardPaintFilter 事件拦截。',
        """
        <div class="stage sg-stage">
          <div class="sg-layout">
            <nav id="sg-nav" aria-label="设置分组"></nav>
            <div id="sg-list" class="sg-list"></div>
          </div>
        </div>
        <div class="tools">
          <input id="sg-find" type="search" placeholder="搜索设置项（如 代理 / 线程）" aria-label="搜索设置项">
        </div>""",
        """
        .sg-stage{display:block;padding:14px;min-height:0;overflow-x:clip}
        .sg-layout{display:grid;grid-template-columns:132px minmax(0,1fr);gap:12px;width:100%;min-width:0}
        @media(max-width:480px){.sg-layout{grid-template-columns:minmax(0,1fr)}}
        #sg-nav{display:grid;align-content:start;gap:4px;min-width:0}
        #sg-nav button{justify-content:start;font-size:13px;min-height:32px;padding:4px 10px;border-color:transparent;background:transparent}
        #sg-nav button[aria-current=true]{background:var(--wash);color:var(--accent);font-weight:650}
        .sg-list{display:grid;gap:8px;min-width:0}
        .sg-card{background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden;min-width:0}
        .sg-hd{display:flex;align-items:center;gap:6px;padding:8px 10px;cursor:pointer;min-width:0}
        .sg-title{font-weight:600;margin-right:auto;border:0;background:none;min-height:0;padding:2px 0;justify-content:start;min-width:0}
        .sg-hd .mv{width:26px;height:26px;min-height:0;padding:0;font-size:12px;flex:none}
        .sg-chev{transition:transform 200ms cubic-bezier(.22,1,.36,1);display:inline-block;flex:none}
        .sg-card.open .sg-chev{transform:rotate(180deg)}
        .sg-body{overflow:hidden;transition:height 200ms cubic-bezier(.22,1,.36,1)}
        .sg-item{padding:8px 12px;border-top:1px solid var(--line);font-size:13px;display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
        .sg-item[hidden]{display:none}
        #sg-find{width:min(100%,260px)}""",
        """
        const groups=[
          {id:'dl',title:'下载引擎',open:true,items:['最大并发线程数（32）','默认保存目录']},
          {id:'net',title:'网络与代理',open:false,items:['系统代理与 SOCKS5','TLS 指纹模拟']},
          {id:'app',title:'外观与通知',open:false,items:['Windows 11 Mica 材质','右下角亚克力弹出栈']},
        ];
        let active='dl';
        function render(query=''){
          const q=query.trim().toLowerCase(),nav=$('#sg-nav'),list=$('#sg-list');
          nav.replaceChildren();list.replaceChildren();
          groups.forEach((g,idx)=>{
            const hits=g.items.filter(t=>!q||t.toLowerCase().includes(q)||g.title.toLowerCase().includes(q));
            if(q&&!hits.length)return;
            const expanded=q?true:g.open;
            const nb=document.createElement('button');nb.type='button';nb.textContent=g.title;nb.setAttribute('aria-current',String(active===g.id));
            nb.onclick=()=>{active=g.id;g.open=true;render($('#sg-find').value);say('目录跳转并展开 · '+g.title)};
            nav.append(nb);
            const card=document.createElement('section');card.className='sg-card'+(expanded?' open':'');
            card.innerHTML=`<div class="sg-hd"><button class="sg-title" type="button" aria-expanded="${expanded}">${g.title}</button><button class="mv up" type="button" aria-label="上移 ${g.title}" ${idx===0?'disabled':''}>↑</button><button class="mv dn" type="button" aria-label="下移 ${g.title}" ${idx===groups.length-1?'disabled':''}>↓</button><span class="sg-chev" aria-hidden="true">⌄</span></div><div class="sg-body" style="height:${expanded?'auto':'0px'}" ${expanded?'':'inert'}>${g.items.map(t=>`<div class="sg-item" ${q&&!t.toLowerCase().includes(q)&&!g.title.toLowerCase().includes(q)?'hidden':''}><span>${t}</span><small>已配置</small></div>`).join('')}</div>`;
            const body=card.querySelector('.sg-body');
            card.querySelector('.sg-title').onclick=()=>{
              const prev=body.getBoundingClientRect().height;g.open=!g.open;active=g.id;
              card.classList.toggle('open',g.open);card.querySelector('.sg-title').setAttribute('aria-expanded',String(g.open));
              body.inert=!g.open;
              if(motion.matches){body.style.height=g.open?'auto':'0px'}
              else{
                const full=body.scrollHeight;
                body.style.height=(g.open?prev:full)+'px';body.offsetHeight;
                body.style.height=(g.open?full:0)+'px';
                setTimeout(()=>{if(g.open)body.style.height='auto'},210);
              }
              all('#sg-nav button').forEach(b=>b.setAttribute('aria-current',String(b.textContent===g.title)));
              say(g.title+(g.open?' · 200 ms OutCubic 展开':' · 200 ms 折叠'));
            };
            card.querySelector('.up').onclick=()=>{if(idx>0){[groups[idx-1],groups[idx]]=[groups[idx],groups[idx-1]];render($('#sg-find').value);say('已上移 · '+g.title)}};
            card.querySelector('.dn').onclick=()=>{if(idx<groups.length-1){[groups[idx+1],groups[idx]]=[groups[idx],groups[idx+1]];render($('#sg-find').value);say('已下移 · '+g.title)}};
            list.append(card);
          });
          if(!list.children.length)list.innerHTML='<p style="padding:14px">无匹配设置项</p>';
        }
        $('#sg-find').oninput=e=>{render(e.target.value);say(e.target.value?'已按关键词展开命中分组':'已恢复分组折叠状态')};
        render();say('点击分组折叠展开，或输入关键词跨组检索');""",
    )

    add(
        'range-trim-slider',
        'RangeSlider 双柄视频裁剪滑块',
        '拖动两个手柄靠近观察气泡防碰撞避让；点击时间戳原位输入秒数；悬停轨道查看模拟帧预览。',
        '独立复现 app/view/components/range_slider.py 的 HANDLE_SIZE=22、中点对称外推气泡避让（最小间距 2 px）、点击原位输入与离散帧去重预览；缩略图为本地矢量模拟。',
        """
        <div class="stage rs-stage">
          <div id="rs-box" class="rs-box">
            <div id="rs-prev" class="rs-prev" hidden><canvas id="pv-cv" width="160" height="90"></canvas><small id="pv-ts"></small></div>
            <div class="rs-bubbles">
              <button id="b0" class="rs-bub" type="button">00:30</button>
              <button id="b1" class="rs-bub" type="button">02:10</button>
              <input id="b-ed" type="text" hidden aria-label="输入时间（秒）">
            </div>
            <div id="rs-rail" class="rs-rail">
              <span id="rs-act" class="rs-act"></span>
              <span id="h0" class="rs-h" role="slider" tabindex="0" aria-label="起点时间" aria-valuemin="0" aria-valuemax="180" aria-valuenow="30"><i></i></span>
              <span id="h1" class="rs-h" role="slider" tabindex="0" aria-label="终点时间" aria-valuemin="0" aria-valuemax="180" aria-valuenow="130"><i></i></span>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="collide">靠拢测试防碰撞</button>
          <button id="spread">恢复 00:30 – 02:10</button>
        </div>""",
        """
        .rs-stage{padding-top:118px}
        .rs-box{position:relative;width:min(100%,380px);user-select:none}
        .rs-prev{position:absolute;top:-106px;width:164px;padding:2px;border-radius:6px;background:var(--card);border:1px solid var(--line);box-shadow:0 6px 20px #0002;pointer-events:none;text-align:center}
        .rs-prev canvas{display:block;border-radius:4px;width:100%;height:auto}
        .rs-bubbles{position:relative;height:28px;margin-bottom:4px}
        .rs-bub{position:absolute;top:0;min-height:24px;height:24px;padding:0 8px;font-size:12px;border-radius:4px;font-variant-numeric:tabular-nums}
        #b-ed{position:absolute;top:0;width:58px;height:24px;padding:0 6px;font-size:12px;border-radius:4px;z-index:3}
        .rs-rail{position:relative;height:22px;display:flex;align-items:center;cursor:pointer;touch-action:none}
        .rs-rail::before{content:"";width:100%;height:4px;border-radius:2px;background:#3a3f4f}
        .rs-act{position:absolute;height:4px;border-radius:2px;background:#4cc2ff}
        .rs-h{position:absolute;top:0;width:22px;height:22px;border-radius:50%;background:#1f232e;border:1px solid #4d546a;box-shadow:0 2px 6px #0007;display:grid;place-items:center;translate:-50% 0;cursor:grab}
        .rs-h i{width:10px;height:10px;border-radius:50%;background:#4cc2ff}""",
        """
        const MAX=180,rail=$('#rs-rail'),h0=$('#h0'),h1=$('#h1'),b0=$('#b0'),b1=$('#b1'),bed=$('#b-ed'),prev=$('#rs-prev'),ctx=$('#pv-cv').getContext('2d');
        let s=30,e=130,editing=-1,lastFrame=-1;
        const fmt=v=>String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0');
        function render(){
          const w=rail.clientWidth||340,x0=s/MAX*w,x1=e/MAX*w;
          h0.style.left=x0+'px';h1.style.left=x1+'px';
          $('#rs-act').style.left=x0+'px';$('#rs-act').style.width=Math.max(0,x1-x0)+'px';
          h0.setAttribute('aria-valuenow',String(s));h1.setAttribute('aria-valuenow',String(e));
          b0.textContent=fmt(s);b1.textContent=fmt(e);
          const w0=b0.offsetWidth||48,w1=b1.offsetWidth||48;
          let bx0=clamp(x0-w0/2,0,w-w0),bx1=clamp(x1-w1/2,0,w-w1);
          if(bx0+w0+2>bx1){const mid=(x0+x1)/2;bx0=clamp(mid-w0-1,0,w-w0-w1-2);bx1=clamp(bx0+w0+2,w0+2,w-w1)}
          b0.style.left=bx0+'px';b1.style.left=bx1+'px';
          say('裁剪区间 '+fmt(s)+' – '+fmt(e)+'（共 '+(e-s)+' 秒）');
        }
        function showPreview(sec,px){
          if(sec===lastFrame)return;lastFrame=sec;
          const hue=(sec*2)%360;
          ctx.fillStyle=`hsl(${hue} 45% 22%)`;ctx.fillRect(0,0,160,90);
          ctx.fillStyle=`hsl(${(hue+40)%360} 70% 62%)`;ctx.beginPath();ctx.arc(24+sec/MAX*112,45,16,0,Math.PI*2);ctx.fill();
          $('#pv-ts').textContent='预览帧 · '+fmt(sec);
          prev.hidden=false;prev.style.left=clamp(px-82,0,(rail.clientWidth||340)-164)+'px';
        }
        let active=-1;
        function valFromX(clientX){const r=rail.getBoundingClientRect();return clamp(Math.round((clientX-r.left)/r.width*MAX),0,MAX)}
        drag(rail,ev=>{
          const v=valFromX(ev.clientX);active=Math.abs(v-s)<=Math.abs(v-e)?0:1;
          if(active===0)s=Math.min(v,e);else e=Math.max(v,s);render();
        },ev=>{
          const v=valFromX(ev.clientX);
          if(active===0)s=Math.min(v,e);else e=Math.max(v,s);render();
        },()=>{active=-1});
        rail.onmousemove=ev=>{const r=rail.getBoundingClientRect(),px=ev.clientX-r.left;showPreview(valFromX(ev.clientX),px)};
        rail.onmouseleave=()=>{prev.hidden=true;lastFrame=-1};
        [b0,b1].forEach((b,idx)=>b.onclick=()=>{
          editing=idx;bed.value=String(idx?e:s);bed.style.left=b.style.left;bed.hidden=false;bed.focus();bed.select();
        });
        function finishEdit(save){
          if(editing<0)return;
          const n=parseInt(bed.value,10);
          if(save&&!isNaN(n)){if(editing===0)s=clamp(n,0,e);else e=clamp(n,s,MAX)}
          editing=-1;bed.hidden=true;render();
        }
        bed.onkeydown=ev=>{if(ev.key==='Enter')finishEdit(true);else if(ev.key==='Escape')finishEdit(false)};
        bed.onblur=()=>finishEdit(true);
        [h0,h1].forEach((h,idx)=>h.onkeydown=ev=>{
          const d=ev.key==='ArrowRight'||ev.key==='ArrowUp'?5:ev.key==='ArrowLeft'||ev.key==='ArrowDown'?-5:0;
          if(!d)return;ev.preventDefault();if(idx===0)s=clamp(s+d,0,e);else e=clamp(e+d,s,MAX);render();
        });
        $('#collide').onclick=()=>{s=88;e=92;render();say('两柄靠拢 · 气泡对称外推保持 ≥2 px 间隙')};
        $('#spread').onclick=()=>{s=30;e=130;render()};
        render();window.addEventListener('resize',render);""",
    )
