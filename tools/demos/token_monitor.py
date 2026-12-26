"""Independent Web studies for Token Monitor desktop components."""


def register(add):
    add(
        'edge-dock-rail-and-card',
        '贴边凹弧停靠轨与弹出详情卡',
        '切换轨道单元格观察详情气泡与尖尾经闭式阻尼弹簧（0.5s / 0.86）定位与 160 ms 交叉淡入；支持切换悬浮胶囊与拉手收缩。',
        '独立 Web 复现 edgeDock/geometry.js、shapes.js、cardSpring.js 与 cardSwitch.js 的 64 px 凹弧轨道、280 px 气泡卡、0.5 s / 0.86 解析弹簧、160 ms 幽灵交叉淡入与 160 ms 胶囊变形；以单页容器近似多窗体非激活宿主与 OS 原生模糊遮罩。',
        """
        <div class="stage ed-stage">
          <div id="ed-desk" class="ed-desk">
            <div id="ed-card" class="ed-card" aria-live="polite">
              <svg class="ed-card-bg" viewBox="0 0 232 132" preserveAspectRatio="none" aria-hidden="true">
                <path id="ed-card-path" d="M18,2 H200 A18,18 0 0 1 218,20 V48 Q218,57 228,64 Q218,71 218,80 V112 A18,18 0 0 1 200,130 H18 A18,18 0 0 1 2,112 V20 A18,18 0 0 1 18,2 Z"/>
              </svg>
              <div id="ed-card-slot" class="ed-card-slot"></div>
            </div>
            <div id="ed-rail" class="ed-rail" role="tablist" aria-label="Edge Dock 停靠轨">
              <svg class="ed-rail-bg" viewBox="0 0 64 252" preserveAspectRatio="none" aria-hidden="true">
                <path id="ed-rail-path" d="M64,0 Q64,24 44,24 H20 A18,18 0 0 0 2,42 V210 A18,18 0 0 0 20,228 H44 Q64,228 64,252 Z"/>
              </svg>
              <button id="cell-0" class="ed-cell" type="button" role="tab" aria-selected="true" data-idx="0">
                <svg class="ed-ring" viewBox="0 0 40 40"><circle class="tr" cx="20" cy="20" r="15"/><circle class="fg" cx="20" cy="20" r="15" style="--p:.76;--c:#cc7c5e"/></svg>
                <span>76%</span>
              </button>
              <button id="cell-1" class="ed-cell" type="button" role="tab" aria-selected="false" data-idx="1">
                <svg class="ed-ring" viewBox="0 0 40 40"><circle class="tr" cx="20" cy="20" r="15"/><circle class="fg" cx="20" cy="20" r="15" style="--p:.42;--c:#49a3b0"/></svg>
                <span>42%</span>
              </button>
              <button id="cell-2" class="ed-cell" type="button" role="tab" aria-selected="false" data-idx="2">
                <svg class="ed-ring" viewBox="0 0 40 40"><circle class="tr" cx="20" cy="20" r="15"/><circle class="fg" cx="20" cy="20" r="15" style="--p:.91;--c:#b7ead4"/></svg>
                <span>68/s</span>
              </button>
            </div>
            <button id="ed-peek" class="ed-peek" type="button" hidden aria-label="唤醒停靠轨"></button>
          </div>
        </div>
        <div class="tools">
          <button id="next-cell" class="action">切换下一项</button>
          <button id="float-toggle">切换悬浮胶囊</button>
          <button id="peek-toggle">收起为边缘拉手</button>
        </div>""",
        """
        .ed-stage{display:block;padding:12px;min-height:0}
        .ed-desk{position:relative;height:278px;width:100%;border-radius:16px;background:linear-gradient(135deg,#1d232b,#2a313a);overflow:hidden;color:#eef5fb}
        .ed-rail{position:absolute;right:0;top:13px;width:64px;height:252px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:28px 4px;transition:transform 160ms cubic-bezier(.33,1,.68,1),right 160ms ease}
        .ed-rail.floating{right:10px}
        .ed-rail.hidden{transform:translateX(72px);pointer-events:none}
        .ed-rail-bg,.ed-card-bg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
        .ed-rail-bg path,.ed-card-bg path{fill:rgba(48,52,56,.86);stroke:rgba(238,245,251,.18);stroke-width:1.2}
        .ed-cell{position:relative;z-index:1;width:54px;height:60px;min-height:0;padding:4px;border:0;border-radius:12px;background:transparent;color:#eef5fb;display:grid;place-items:center;gap:2px;font:600 10px/1 ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums}
        .ed-cell:hover:enabled{background:rgba(255,255,255,.08)}
        .ed-cell[aria-selected=true]{background:rgba(183,234,212,.14);color:#b7ead4}
        .ed-ring{width:34px;height:34px;transform:rotate(-90deg)}
        .ed-ring circle{fill:none;stroke-width:3.2;stroke-linecap:round}
        .ed-ring .tr{stroke:rgba(255,255,255,.14)}
        .ed-ring .fg{stroke:var(--c);stroke-dasharray:94.25;stroke-dashoffset:calc(94.25 * (1 - var(--p)));transition:stroke-dashoffset 420ms cubic-bezier(.2,.8,.2,1)}
        .ed-cell[aria-selected=true] .ed-ring .fg{filter:drop-shadow(0 0 3px var(--c))}
        .ed-card{position:absolute;right:70px;top:0;width:min(220px,calc(100% - 82px));height:126px;padding:12px 22px 12px 14px;transition:opacity 150ms ease}
        .ed-card.floating{right:80px}
        .ed-card.out{opacity:0;pointer-events:none}
        .ed-card-slot{position:relative;z-index:1;height:100%}
        .ed-body{position:absolute;inset:0;display:grid;align-content:space-between}
        .ed-body strong{font-size:13px;color:#eef5fb}.ed-body small{color:#a3adbb;font-size:11px;font-variant-numeric:tabular-nums}
        .ed-bar{height:5px;border-radius:3px;background:rgba(255,255,255,.12);overflow:hidden}
        .ed-bar i{display:block;height:100%;border-radius:3px;background:var(--c);width:var(--w)}
        .ed-peek{position:absolute;right:0;top:95px;width:10px;height:88px;min-height:0;padding:0;border:0;border-radius:6px 0 0 6px;background:rgba(183,234,212,.68);transition:width 140ms ease,height 140ms ease}
        .ed-peek:hover{width:12px}""",
        """
        const items=[
          {name:'Claude Code · 5h 配额',meta:'剩余 76% · 2h 14m 后重置',pct:'76%',color:'#cc7c5e',detail:'Opus 4 / Sonnet · 2 活跃会话',y:14},
          {name:'Codex · 周配额',meta:'剩余 42% · 周四重置',pct:'42%',color:'#49a3b0',detail:'gpt-5-codex · 1 活跃会话',y:74},
          {name:'Live Rate · 实时燃速',meta:'68.4 tok/s · 3.9K TPM',pct:'91%',color:'#b7ead4',detail:'MacBook Pro + WinPC 同步',y:134},
        ];
        const card=$('#ed-card'),slot=$('#ed-card-slot'),rail=$('#ed-rail'),railPath=$('#ed-rail-path'),peek=$('#ed-peek'),cells=all('.ed-cell');
        const DOCK_D='M64,0 Q64,24 44,24 H20 A18,18 0 0 0 2,42 V210 A18,18 0 0 0 20,228 H44 Q64,228 64,252 Z';
        const FLOAT_D='M44,24 A18,18 0 0 1 62,42 V210 A18,18 0 0 1 44,228 H20 A18,18 0 0 1 2,210 V42 A18,18 0 0 1 20,24 Z';
        let active=0,curY=items[0].y,velY=0,springJob=0,floating=false,collapsed=false;
        function makeBody(item){
          const d=document.createElement('div');d.className='ed-body';
          d.innerHTML=`<div><strong>${item.name}</strong><small style="display:block;margin-top:2px">${item.meta}</small></div><div class="ed-bar"><i style="--w:${item.pct};--c:${item.color}"></i></div><small>${item.detail}</small>`;
          return d;
        }
        function springY(dest){
          cancelAnimationFrame(springJob);
          if(motion.matches){curY=dest;velY=0;card.style.transform=`translateY(${curY}px)`;return}
          const y0=curY,v0=velY,t0=performance.now(),w=2*Math.PI/.5,z=.86,wd=w*Math.sqrt(1-z*z);
          const d0=y0-dest,b=(v0+z*w*d0)/wd;
          function tick(now){
            const elapsed=now-t0,t=elapsed/1000;
            if(elapsed>=650||motion.matches){curY=dest;velY=0;card.style.transform=`translateY(${curY}px)`;springJob=0;return}
            const e=Math.exp(-z*w*t),c=Math.cos(wd*t),s=Math.sin(wd*t);
            curY=dest+e*(d0*c+b*s);
            velY=e*((-z*w*d0+wd*b)*c+(-z*w*b-wd*d0)*s);
            card.style.transform=`translateY(${curY.toFixed(2)}px)`;
            springJob=requestAnimationFrame(tick);
          }
          springJob=requestAnimationFrame(tick);
        }
        function select(idx,animate=true){
          active=idx;cells.forEach((c,i)=>c.setAttribute('aria-selected',String(i===idx)));
          const item=items[idx],fresh=makeBody(item),prev=slot.lastElementChild;
          if(animate&&prev&&!motion.matches){
            const ghost=prev.cloneNode(true);ghost.setAttribute('aria-hidden','true');ghost.inert=true;
            slot.replaceChildren(ghost,fresh);
            ghost.animate([{opacity:1},{opacity:0}],{duration:160,easing:'ease-in-out',fill:'both'}).onfinish=()=>ghost.remove();
            fresh.animate([{opacity:0},{opacity:1}],{duration:160,easing:'ease-in-out',fill:'both'});
          }else slot.replaceChildren(fresh);
          if(animate)springY(item.y);else{curY=item.y;card.style.transform=`translateY(${curY}px)`}
          say('聚焦 '+item.name+' · 0.5 s / 0.86 弹簧滑移 + 160 ms 幽灵淡入');
        }
        cells.forEach((c,i)=>c.onclick=()=>select(i,true));
        $('#next-cell').onclick=()=>select((active+1)%items.length,true);
        $('#float-toggle').onclick=()=>{
          floating=!floating;rail.classList.toggle('floating',floating);card.classList.toggle('floating',floating);
          railPath.setAttribute('d',floating?FLOAT_D:DOCK_D);
          $('#float-toggle').textContent=floating?'吸附回凹弧边缘':'切换悬浮胶囊';
          say(floating?'已脱离边缘变形为悬浮胶囊（160 ms）':'已吸附回贴边凹弧轨');
        };
        function setCollapsed(next){
          collapsed=next;rail.classList.toggle('hidden',collapsed);card.classList.toggle('out',collapsed);peek.hidden=!collapsed;
          $('#peek-toggle').textContent=collapsed?'唤醒展开轨道':'收起为边缘拉手';
          say(collapsed?'已收起为 10×88 边缘拉手':'已唤醒贴边停靠轨（150 ms 滑入）');
        }
        $('#peek-toggle').onclick=()=>setCollapsed(!collapsed);
        peek.onclick=()=>setCollapsed(false);
        select(0,false);say('贴边凹弧轨就绪 · 切换格位体验解析弹簧与幽灵交叉淡入');""",
    )

    add(
        'macos-notch-panel',
        '灵动刘海交互面板',
        '在静默、悬停微探头与展开态间切换，观察欠阻尼展开（0.45 / 0.62）与临界阻尼收起（0.42 / 1.0）、10 px 渐清晰模糊与三页切换。',
        '独立 Web 复现 notch/controller.js（NOTCH_SPRINGS）、geometry.js 与 notch.css 的四态解析弹簧、clamp(0,1,p*1.4-0.2) 透明映射、blur((1-p)*10px) 与 7 日柱 40 ms 错峰弹起；无 macOS 硬件摄像头安全区探测与 AppKit 遮罩。',
        """
        <div class="stage nt-stage">
          <div class="nt-screen">
            <div id="nt-shell" class="nt-shell" data-mode="resting" style="--p:0;--op:0">
              <div class="nt-summary" id="nt-sum">
                <span class="nt-ear"><i>●</i> Claude</span>
                <span class="nt-cam" aria-hidden="true"></span>
                <span class="nt-ear r">128.4K</span>
              </div>
              <div id="nt-body" class="nt-body" inert>
                <div class="nt-band" role="tablist" aria-label="刘海页面">
                  <button id="tab-home" type="button" role="tab" aria-selected="true" data-tab="0">Home</button>
                  <button id="tab-limits" type="button" role="tab" aria-selected="false" data-tab="1">Limits</button>
                  <button id="tab-sessions" type="button" role="tab" aria-selected="false" data-tab="2">Sessions</button>
                </div>
                <div id="nt-pages" class="nt-pages">
                  <section class="nt-page" data-page="0">
                    <div class="nt-kpi"><b>128.4K</b><small>今日 Token · $1.82</small></div>
                    <div class="nt-bars" id="nt-bars">
                      <i style="--i:0;--h:44%"></i><i style="--i:1;--h:68%"></i><i style="--i:2;--h:52%"></i><i style="--i:3;--h:88%"></i><i style="--i:4;--h:73%"></i><i style="--i:5;--h:95%"></i><i style="--i:6;--h:62%"></i>
                    </div>
                  </section>
                  <section class="nt-page" data-page="1" hidden>
                    <div class="nt-lims">
                      <div><small>Claude 5h</small><b>76%</b></div>
                      <div><small>Codex Week</small><b>42%</b></div>
                      <div><small>Cursor Pro</small><b>89%</b></div>
                    </div>
                  </section>
                  <section class="nt-page" data-page="2" hidden>
                    <div class="nt-sess"><span>● design-kb-sync · 68 tok/s</span><span>○ docs-refactor · 4m 前</span></div>
                  </section>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="btn-peek">悬停微探头</button>
          <button id="btn-open" class="action">展开刘海面板</button>
        </div>""",
        """
        .nt-stage{display:block;padding:12px;min-height:0}
        .nt-screen{
          position:relative;height:256px;width:100%;border-radius:16px;overflow:hidden;
          display:flex;justify-content:center;align-items:flex-start;border:1px solid #ffffff1c;
          background:
            radial-gradient(circle at 20% 85%,#3b599855,transparent 48%),
            radial-gradient(circle at 82% 28%,#8b478944,transparent 44%),
            radial-gradient(circle at 52% 96%,#1e7b7040,transparent 50%),
            linear-gradient(160deg,#121826,#1d2438 52%,#0f131d);
        }
        .nt-screen::before{
          content:"   Token Monitor     File   View                                      98%  22:14";
          position:absolute;inset:0 14px auto;height:26px;display:flex;align-items:center;
          font:600 10.5px/1 "SF Pro Text","Segoe UI",sans-serif;color:#dbe4f3b5;white-space:pre;
          overflow:hidden;pointer-events:none;background:linear-gradient(180deg,#080a1055,transparent);
        }
        .nt-shell{position:relative;width:calc(184px + (min(100% - 20px, 396px) - 184px) * var(--p));height:calc(34px + 186px * var(--p));border-radius:0 0 calc(12px + 22px * var(--p)) calc(12px + 22px * var(--p));background:#090b0f;color:#eef5fb;border:0.75px solid rgba(255,255,255,.16);border-top:0;box-shadow:0 calc(8px * var(--p)) calc(26px * var(--p)) rgba(0,0,0,.62),inset 0 -0.75px 0 rgba(255,255,255,.12);overflow:hidden}
        .nt-summary{position:absolute;inset:0 12px auto;height:34px;display:grid;grid-template-columns:1fr 34px 1fr;align-items:center;font:600 11px/1 ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums;opacity:calc(1 - var(--op));transform:translateY(calc(-3px * var(--op)));pointer-events:none}
        .nt-ear i{font-style:normal;color:#b7ead4}.nt-ear.r{text-align:right}
        .nt-cam{width:12px;height:12px;border-radius:50%;background:radial-gradient(circle at 38% 35%,#354b6e,#0d1118 65%);box-shadow:inset 0 0 0 1px #ffffff1f;margin:auto}
        .nt-body{position:absolute;inset:12px 16px 14px;display:grid;grid-template-rows:32px 1fr;gap:10px;opacity:var(--op);filter:blur(calc((1 - var(--cp,0)) * 10px));transform:scale(calc(.94 + .06 * var(--cp,0)));transform-origin:top center}
        .nt-band{display:flex;gap:6px;align-items:center}
        .nt-band button{min-height:26px;padding:3px 10px;border:0;border-radius:999px;background:transparent;color:#a3adbb;font-size:12px}
        .nt-band button[aria-selected=true]{background:rgba(255,255,255,.14);color:#eef5fb}
        .nt-pages{min-height:0}
        .nt-page{height:100%;display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:end}
        .nt-page[hidden]{display:none}
        .nt-kpi b{display:block;font:500 28px/1.05 "SF Pro Display","Segoe UI",sans-serif;font-variant-numeric:tabular-nums}
        .nt-kpi small{color:#a3adbb;font-size:11px}
        .nt-bars{height:76px;display:grid;grid-template-columns:repeat(7,1fr);gap:5px;align-items:end}
        .nt-bars i{display:block;height:var(--h);border-radius:4px 4px 2px 2px;background:linear-gradient(180deg,#73bdf5,#4d94cf);transform-origin:bottom}
        .nt-lims{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;align-self:center}
        .nt-lims div{padding:10px 8px;border-radius:10px;background:rgba(255,255,255,.07);text-align:center}
        .nt-lims small{display:block;color:#a3adbb;font-size:10px}.nt-lims b{font:400 22px/1.1 "SF Pro Display","Segoe UI",sans-serif;font-variant-numeric:tabular-nums}
        .nt-sess{grid-column:1/-1;display:grid;gap:8px;align-self:center;font:12px/1.4 ui-monospace,Consolas,monospace;color:#dce4ee}""",
        """
        const shell=$('#nt-shell'),body=$('#nt-body'),tabs=all('.nt-band button'),pages=all('.nt-page'),bars=all('#nt-bars i');
        const SPR={open:{r:.45,z:.62},close:{r:.42,z:1},peek:{r:.32,z:.68},unpeek:{r:.3,z:1}};
        let mode='resting',p=0,v=0,job=0;
        function apply(val){
          p=val;const cp=clamp(p,0,1),op=clamp(p*1.4-.2,0,1);
          shell.style.setProperty('--p',p.toFixed(4));
          shell.style.setProperty('--cp',cp.toFixed(4));
          shell.style.setProperty('--op',op.toFixed(4));
        }
        function animateTo(target,spec){
          cancelAnimationFrame(job);
          if(motion.matches){apply(target);v=0;return}
          const p0=p,v0=v,t0=performance.now(),w=2*Math.PI/spec.r,z=spec.z,d0=p0-target;
          function tick(now){
            const t=(now-t0)/1000;
            if(t>1.4||motion.matches){apply(target);v=0;job=0;return}
            let next,nv;
            if(z>=1){
              const e=Math.exp(-w*t),c2=v0+w*d0;
              next=target+e*(d0+c2*t);nv=e*(c2-w*(d0+c2*t));
            }else{
              const wd=w*Math.sqrt(1-z*z),e=Math.exp(-z*w*t),b=(v0+z*w*d0)/wd;
              next=target+e*(d0*Math.cos(wd*t)+b*Math.sin(wd*t));
              nv=e*((-z*w*d0+wd*b)*Math.cos(wd*t)+(-z*w*b-wd*d0)*Math.sin(wd*t));
            }
            apply(next);v=nv;
            if(Math.abs(next-target)<.001&&Math.abs(nv)<.01){apply(target);v=0;job=0;return}
            job=requestAnimationFrame(tick);
          }
          job=requestAnimationFrame(tick);
        }
        function setMode(next){
          const prev=mode;mode=next;shell.dataset.mode=mode;
          const isOpen=mode==='open';body.inert=!isOpen;
          $('#btn-open').textContent=isOpen?'收起刘海面板':'展开刘海面板';
          const target=mode==='open'?1:mode==='peek'?.14:0;
          const spec=mode==='open'?SPR.open:mode==='peek'?SPR.peek:prev==='peek'?SPR.unpeek:SPR.close;
          animateTo(target,spec);
          if(isOpen&&!motion.matches){
            bars.forEach((b,i)=>b.animate([{transform:'scaleY(.08)',opacity:.2},{transform:'scaleY(1)',opacity:1}],{duration:700,delay:120+i*40,easing:'cubic-bezier(.3,1.2,.4,1)',fill:'both'}));
          }
          say({resting:'静默态 · 临界阻尼收起（0.42 / 1.0），主体 inert',peek:'微探头 · 欠阻尼微扩（0.32 / 0.68）',open:'展开态 · 欠阻尼展开（0.45 / 0.62）+ 10 px 焦散渐显'}[mode]);
        }
        tabs.forEach((t,i)=>t.onclick=()=>{
          tabs.forEach((b,k)=>b.setAttribute('aria-selected',String(k===i)));
          pages.forEach((pg,k)=>pg.hidden=k!==i);
          say('刘海页面切换 · '+t.textContent);
        });
        $('#btn-peek').onclick=()=>setMode(mode==='peek'?'resting':'peek');
        $('#btn-open').onclick=()=>setMode(mode==='open'?'resting':'open');
        say('静默态 · 双耳显示活跃摘要，点击展开体验解析弹簧');""",
    )

    add(
        'accessible-searchable-select',
        '原生代理可搜索无障碍下拉选择器',
        '点击或按空格打开拥有 12 项的模型选择器（达 ≥12 阈值自动激活搜索），支持方向键、回车、Esc 与表单禁用/无效态。',
        '独立 Web 复现 selectControl.js 的原生 <select hidden> 真相源代理、12 项自动搜索阈值、上下空间翻转定位与完整 ARIA combobox 键盘协议。',
        """
        <div class="stage">
          <div class="card sel-card">
            <label for="sel-trig" style="display:block;margin-bottom:8px;font-weight:600">默认监控模型（12 项自动开启搜索）</label>
            <select id="native-sel" hidden>
              <option value="claude-opus-4">Claude Opus 4 · Anthropic</option>
              <option value="claude-sonnet-4">Claude Sonnet 4 · Anthropic</option>
              <option value="claude-haiku-3.5">Claude 3.5 Haiku · Anthropic</option>
              <option value="gpt-5-codex">GPT-5 Codex · OpenAI</option>
              <option value="o3-pro">o3-pro · OpenAI</option>
              <option value="gemini-2.5-pro">Gemini 2.5 Pro · Google</option>
              <option value="gemini-2.5-flash">Gemini 2.5 Flash · Google</option>
              <option value="deepseek-r1">DeepSeek R1 · DeepSeek</option>
              <option value="deepseek-v3">DeepSeek V3 · DeepSeek</option>
              <option value="qwen3-coder">Qwen3 Coder · Alibaba</option>
              <option value="grok-3">Grok 3 · xAI</option>
              <option value="llama-4-maverick">Llama 4 Maverick · Meta</option>
            </select>
            <div class="sel-wrap">
              <button id="sel-trig" class="sel-trig" type="button" role="combobox" aria-haspopup="listbox" aria-expanded="false" aria-controls="sel-list">
                <span id="sel-val">Claude Opus 4 · Anthropic</span>
                <span aria-hidden="true">⌄</span>
              </button>
              <div id="sel-pop" class="sel-pop" hidden>
                <input id="sel-search" type="search" placeholder="过滤 12 个模型…" aria-label="过滤选项">
                <div id="sel-list" class="sel-list" role="listbox"></div>
                <div id="sel-empty" class="sel-empty" role="status" hidden>无匹配模型</div>
              </div>
            </div>
            <small id="native-echo" style="display:block;margin-top:10px">原生 select.value = claude-opus-4</small>
          </div>
        </div>
        <div class="tools">
          <label><input type="checkbox" id="inv">模拟无效态（aria-invalid）</label>
          <label><input type="checkbox" id="dis">禁用</label>
        </div>""",
        """
        .sel-card{overflow:visible}
        html.is-card .stage{align-items:start;padding-top:16px}
        html.is-card .sel-card{padding:16px}
        .sel-wrap{position:relative}
        .sel-trig{width:100%;justify-content:space-between;padding:7px 10px;border-radius:8px;text-align:left}
        .sel-trig[aria-invalid=true]{border-color:#f4a073;box-shadow:0 0 0 2px #f4a07333}
        .sel-pop{position:absolute;left:0;right:0;top:calc(100% + 4px);z-index:10;background:var(--card);border:1px solid var(--line);border-radius:10px;box-shadow:0 12px 30px #0002;padding:6px;display:grid;gap:6px}
        .sel-pop[hidden]{display:none}
        #sel-search{width:100%;padding:6px 9px;font-size:13px}
        .sel-list{max-height:170px;overflow:auto;display:grid;gap:2px}
        .sel-opt{justify-content:space-between;width:100%;border:0;background:transparent;min-height:30px;padding:5px 8px;border-radius:6px;font-size:13px;font-weight:450;text-align:left}
        .sel-opt[aria-selected=true]{background:var(--wash);color:var(--accent);font-weight:650}
        .sel-opt.hi{outline:2px solid var(--accent);outline-offset:-2px}
        .sel-empty{padding:10px;text-align:center;color:var(--muted);font-size:12px}""",
        """
        const native=$('#native-sel'),trig=$('#sel-trig'),valEl=$('#sel-val'),pop=$('#sel-pop'),search=$('#sel-search'),list=$('#sel-list'),empty=$('#sel-empty'),echo=$('#native-echo');
        const opts=Array.from(native.options);let open=false,hi=0,shown=opts;
        function renderList(q=''){
          const key=q.trim().toLowerCase();
          shown=opts.filter(o=>!key||o.text.toLowerCase().includes(key)||o.value.toLowerCase().includes(key));
          list.replaceChildren();empty.hidden=shown.length>0;
          hi=Math.max(0,shown.findIndex(o=>o.value===native.value));
          shown.forEach((o,i)=>{
            const b=document.createElement('button');b.type='button';b.role='option';b.className='sel-opt'+(i===hi?' hi':'');
            b.textContent=o.text;b.setAttribute('aria-selected',String(o.value===native.value));
            b.onclick=()=>choose(o);list.append(b);
          });
        }
        function setOpen(next){
          if(native.disabled&&next)return;
          open=next;pop.hidden=!open;trig.setAttribute('aria-expanded',String(open));
          if(open){search.value='';renderList('');search.focus();say('已展开下拉（12 项自动启用搜索）')}
          else{trig.focus();say('已关闭 · 原生值 '+native.value)}
        }
        function choose(opt){
          native.value=opt.value;native.dispatchEvent(new Event('change',{bubbles:true}));
          valEl.textContent=opt.text;echo.textContent='原生 select.value = '+native.value;
          setOpen(false);say('已选中 '+opt.text+' 并同步原生 <select>');
        }
        function moveHi(d){
          if(!shown.length)return;hi=(hi+d+shown.length)%shown.length;
          all('.sel-opt').forEach((b,i)=>b.classList.toggle('hi',i===hi));
        }
        trig.onclick=()=>setOpen(!open);
        search.oninput=e=>renderList(e.target.value);
        pop.onkeydown=e=>{
          if(e.key==='Escape'){e.preventDefault();setOpen(false)}
          else if(e.key==='ArrowDown'){e.preventDefault();moveHi(1)}
          else if(e.key==='ArrowUp'){e.preventDefault();moveHi(-1)}
          else if(e.key==='Enter'&&shown[hi]){e.preventDefault();choose(shown[hi])}
        };
        $('#inv').onchange=e=>{trig.setAttribute('aria-invalid',String(e.target.checked));say(e.target.checked?'已标为 aria-invalid':'已恢复有效态')};
        $('#dis').onchange=e=>{native.disabled=trig.disabled=e.target.checked;if(native.disabled&&open)setOpen(false);say(native.disabled?'选择器已禁用':'选择器已启用')};
        say('就绪 · 12 项代理原生 <select> 并保留表单事件');""",
    )

    add(
        'live-token-rate-card',
        '实时 Token 速率波形卡片',
        '推送新采样观察单调保形三次贝塞尔（inset 0.14）500 ms 路径平滑推进与 480 ms 终点脉冲；点击读数可在 tok/s 与 TPM 燃速间切换。',
        '独立 Web 复现 liveRateCard.js 的单调保形曲线生成（inset 0.14）、500 ms 路径过渡、480 ms 终点圆点脉冲（2.3→3.55 px）、620 ms 闪电柔光与 450 ms 空闲退隐；采样为本地模拟。',
        """
        <div class="stage lr-stage">
          <div id="lr-card" class="lr-card">
            <div class="row"><small>实时速率 · 最近 5 分钟</small><span id="lr-dot" class="lr-dot live"></span></div>
            <div class="lr-ov">
              <button id="mode-btn" class="lr-fig" type="button" title="切换 tok/s 与 TPM">
                <strong id="lr-num">64.2</strong><small id="lr-unit">tok/s ⇄</small>
              </button>
              <svg id="lr-svg" class="lr-svg" viewBox="0 0 144 59" role="img" aria-label="实时速率波形">
                <desc>单调保形三次贝塞尔速率波形</desc>
                <path id="lr-area" class="lr-area"/>
                <path id="lr-line" class="lr-line"/>
                <circle id="lr-pt" class="lr-pt" cx="140" cy="24" r="2.3"/>
              </svg>
            </div>
            <div class="lr-models"><span>Claude Sonnet 4</span><b id="lr-sub">3.85K TPM</b></div>
          </div>
          <button id="rate-btn" class="lr-trig" type="button"><span id="bolt">⚡</span> <span id="trig-txt">64.2 tok/s</span></button>
        </div>
        <div class="tools">
          <button id="sample-btn" class="action">推送新采样</button>
          <button id="idle-btn">切换空闲态</button>
        </div>""",
        """
        .lr-stage{display:grid;place-items:center;gap:12px}
        .lr-card{width:min(100%,284px);padding:12px 14px 10px;border-radius:14px;background:#262b31;color:#eef5fb;border:1px solid rgba(238,245,251,.14);box-shadow:0 12px 30px #0003;display:grid;gap:10px}
        .lr-card.idle .lr-svg{opacity:.7}.lr-card.idle .lr-pt{fill-opacity:.55;transition:fill-opacity 450ms ease-out}
        .lr-card small{color:#a3adbb}
        .lr-dot{width:8px;height:8px;border-radius:50%;background:#6b7480}.lr-dot.live{background:#b7ead4;box-shadow:0 0 8px #b7ead499}
        .lr-ov{display:grid;grid-template-columns:1fr 122px;gap:10px;align-items:center}
        .lr-fig{border:0;background:transparent;padding:0;min-height:0;flex-direction:column;align-items:flex-start;color:inherit;gap:2px}
        .lr-fig strong{font:500 28px/1.05 "SF Pro Display","Segoe UI",sans-serif;font-variant-numeric:tabular-nums}
        .lr-fig.burn strong{font-size:22px}
        .lr-svg{width:100%;height:52px;overflow:visible}
        .lr-area{fill:rgba(115,189,245,.18)}.lr-line{fill:none;stroke:#73bdf5;stroke-width:1.6;stroke-linecap:round}
        .lr-pt{fill:#b7ead4}
        .lr-models{display:flex;justify-content:space-between;padding-top:8px;border-top:1px solid rgba(255,255,255,.1);font:11px/1.2 ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums}
        .lr-trig{border-radius:999px;padding:6px 14px;font:600 12px/1 ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums}
        .lr-trig.idle{opacity:.52}
        #bolt{display:inline-block}""",
        """
        const samples=[42,58,51,74,66,82,64.2],area=$('#lr-area'),line=$('#lr-line'),pt=$('#lr-pt'),card=$('#lr-card'),trig=$('#rate-btn');
        let mode='speed',idle=false,step=0,prevD=null,prevA=null;
        function buildPaths(vals){
          const max=Math.max(100,...vals)*1.1,pts=vals.map((v,i)=>({x:4+i/(vals.length-1)*136,y:54-v/max*46}));
          const slopes=pts.map((_,i)=>{
            if(i===0)return (pts[1].y-pts[0].y)/(pts[1].x-pts[0].x);
            if(i===pts.length-1)return (pts[i].y-pts[i-1].y)/(pts[i].x-pts[i-1].x);
            const s1=(pts[i].y-pts[i-1].y)/(pts[i].x-pts[i-1].x),s2=(pts[i+1].y-pts[i].y)/(pts[i+1].x-pts[i].x);
            return s1*s2<=0?0:Math.abs(s1)<Math.abs(s2)?s1:s2;
          });
          let d=`M${pts[0].x.toFixed(1)},${pts[0].y.toFixed(1)}`;
          for(let i=0;i<pts.length-1;i++){
            const a=pts[i],b=pts[i+1],dx=(b.x-a.x)*.14;
            const c1x=a.x+dx,c1y=clamp(a.y+slopes[i]*dx,4,55),c2x=b.x-dx,c2y=clamp(b.y-slopes[i+1]*dx,4,55);
            d+=` C${c1x.toFixed(1)},${c1y.toFixed(1)} ${c2x.toFixed(1)},${c2y.toFixed(1)} ${b.x.toFixed(1)},${b.y.toFixed(1)}`;
          }
          return {line:d,area:d+` L${pts.at(-1).x.toFixed(1)},56 L${pts[0].x.toFixed(1)},56 Z`,last:pts.at(-1)};
        }
        function render(animate=false){
          const cur=samples.at(-1),tpm=(cur*60/1000).toFixed(2)+'K';
          $('#lr-num').textContent=mode==='speed'?cur.toFixed(1):tpm;
          $('#lr-unit').textContent=mode==='speed'?'tok/s ⇄':'TPM ⇄';
          $('#mode-btn').classList.toggle('burn',mode==='burn');
          $('#lr-sub').textContent=mode==='speed'?tpm+' TPM':cur.toFixed(1)+' tok/s';
          $('#trig-txt').textContent=mode==='speed'?cur.toFixed(1)+' tok/s':tpm+' TPM';
          const next=buildPaths(samples);
          if(animate&&prevD&&!motion.matches){
            line.animate([{d:`path("${prevD}")`},{d:`path("${next.line}")`}],{duration:500});
            area.animate([{d:`path("${prevA}")`},{d:`path("${next.area}")`}],{duration:500});
            pt.animate([{r:'2.3px',opacity:1},{r:'3.55px',opacity:.78,offset:.38},{r:'2.3px',opacity:1}],{duration:480,easing:'ease-in-out'});
            $('#bolt').animate([{transform:'scale(.86)',filter:'none'},{transform:'scale(1.13)',filter:'drop-shadow(0 0 5px #b7ead4)',offset:.45},{transform:'scale(1)',filter:'none'}],{duration:620,easing:'cubic-bezier(.22,1,.36,1)'});
          }
          line.setAttribute('d',next.line);area.setAttribute('d',next.area);
          pt.setAttribute('cx',next.last.x.toFixed(1));pt.setAttribute('cy',next.last.y.toFixed(1));
          prevD=next.line;prevA=next.area;
        }
        $('#sample-btn').onclick=()=>{
          idle=false;card.classList.remove('idle');trig.classList.remove('idle');$('#lr-dot').classList.add('live');
          const nextVal=[92.4,54.8,108.5,71.2,86.0][step++%5];samples.shift();samples.push(nextVal);
          render(true);say('新采样 '+nextVal.toFixed(1)+' tok/s · 500 ms 保形路径插值 + 480 ms 脉冲点');
        };
        $('#mode-btn').onclick=trig.onclick=()=>{mode=mode==='speed'?'burn':'speed';render(false);say('已切至 '+(mode==='speed'?'输出速率（tok/s）':'消耗燃速（TPM）'))};
        $('#idle-btn').onclick=()=>{
          idle=!idle;card.classList.toggle('idle',idle);trig.classList.toggle('idle',idle);$('#lr-dot').classList.toggle('live',!idle);
          say(idle?'空闲态 · 450 ms 柔和退隐':'活跃态 · 实时监测中');
        };
        render(false);say('就绪 · 推送新采样观察保形路径插值与点脉冲');""",
    )

    add(
        'top-layer-overlay-scrollbar',
        '跨顶层叠层悬浮滚动条',
        '滚动列表或点击按钮，观察不占宽度的 10 px 叠层滚动条显现、悬停/拖拽 120 ms 由 40% 扩至 65% 与 800 ms 自动淡隐。',
        '独立 Web 复现 overlayScrollbar.js 的 TRACK_WIDTH=10、TRACK_INSET=1、END_GAP=3、MIN_THUMB=20、HIDE_DELAY=800 与 40%→65% 悬停扩展；不含多 Top-Layer Popover 重挂载逻辑。',
        """
        <div class="stage">
          <div class="osb-host" id="osb-host">
            <div id="osb-view" class="osb-view" tabindex="0" aria-label="会话列表"></div>
            <div id="osb-track" class="osb-track" aria-hidden="true"><div id="osb-thumb" class="osb-thumb"></div></div>
          </div>
        </div>
        <div class="tools">
          <button id="jump-btn" class="action">向下滚一页</button>
          <button id="top-btn">回到顶部</button>
        </div>""",
        """
        .osb-host{position:relative;width:min(100%,340px);height:212px;border-radius:12px;background:var(--card);border:1px solid var(--line);overflow:hidden}
        .osb-view{height:100%;overflow-y:auto;scrollbar-width:none;padding:6px 10px}
        .osb-view::-webkit-scrollbar{display:none}
        .osb-row{display:flex;justify-content:space-between;padding:8px 4px;border-bottom:1px solid var(--line);font:12px/1.3 ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums}
        .osb-track{position:absolute;top:1px;right:1px;bottom:1px;width:10px;opacity:0;transition:opacity 160ms ease}
        .osb-track.vis{opacity:1}
        .osb-thumb{position:absolute;right:1px;width:40%;border-radius:999px;background:rgba(183,234,212,.38);transition:width 120ms ease,background-color 120ms ease;cursor:grab;touch-action:none}
        .osb-track.hov .osb-thumb,.osb-track.drag .osb-thumb{width:65%;background:rgba(183,234,212,.72)}""",
        """
        const view=$('#osb-view'),track=$('#osb-track'),thumb=$('#osb-thumb');
        for(let i=1;i<=28;i++){const r=document.createElement('div');r.className='osb-row';r.innerHTML=`<span>Session #${String(i).padStart(2,'0')}</span><b>${(i*3.4).toFixed(1)}K</b>`;view.append(r)}
        let hideT=0,dragging=false,hovered=false,sy=0,base=0;
        function sync(reveal=true){
          const maxScroll=Math.max(1,view.scrollHeight-view.clientHeight);
          const avail=track.clientHeight-6,th=Math.max(20,avail*(view.clientHeight/view.scrollHeight));
          const travel=Math.max(1,avail-th),top=3+(view.scrollTop/maxScroll)*travel;
          thumb.style.height=th.toFixed(1)+'px';thumb.style.top=top.toFixed(1)+'px';
          if(reveal){
            track.classList.add('vis');clearTimeout(hideT);
            if(!hovered&&!dragging)hideT=setTimeout(()=>track.classList.remove('vis'),800);
          }
          say('滚动位置 '+Math.round(view.scrollTop/maxScroll*100)+'% · 轨宽 10 px / 800 ms 自动隐退');
        }
        view.onscroll=()=>sync(true);
        track.onpointerenter=()=>{hovered=true;track.classList.add('hov','vis');clearTimeout(hideT);say('悬停加粗 · 120 ms 40%→65% 暂停隐藏')};
        track.onpointerleave=()=>{hovered=false;track.classList.remove('hov');if(!dragging)hideT=setTimeout(()=>track.classList.remove('vis'),800)};
        drag(thumb,e=>{dragging=true;track.classList.add('drag','vis');clearTimeout(hideT);sy=e.clientY;base=view.scrollTop},
          e=>{const avail=track.clientHeight-6,th=thumb.offsetHeight,travel=Math.max(1,avail-th);view.scrollTop=base+(e.clientY-sy)/travel*(view.scrollHeight-view.clientHeight)},
          ()=>{dragging=false;track.classList.remove('drag');if(!hovered)hideT=setTimeout(()=>track.classList.remove('vis'),800)});
        $('#jump-btn').onclick=()=>{view.scrollTop=Math.min(view.scrollHeight-view.clientHeight,view.scrollTop+160);sync(true)};
        $('#top-btn').onclick=()=>{view.scrollTop=0;sync(true)};
        sync(false);say('叠层滚动条就绪 · 不占布局宽度，滚动后显现');""",
    )

    add(
        'scoped-svg-content-blur',
        '顶层浮层局部 SVG 高斯模糊遮罩',
        '打开顶层菜单观察仅被浮层覆盖的下层卡片应用 stdDeviation=6 SVG 局部高斯模糊，未遮挡区域保持锐利；开启降透明即卸载滤镜。',
        '独立 Web 复现 contentBlur.js 的 SVG <feGaussianBlur stdDeviation="6"> + <feFlood> + 互补 <feComposite> + arithmetic 局部模糊管线与 reduced-transparency 自动停用。',
        """
        <div class="stage cb-stage">
          <svg class="cb-defs" aria-hidden="true">
            <filter id="cb-filter" filterUnits="userSpaceOnUse" x="0" y="0" width="360" height="220" color-interpolation-filters="sRGB">
              <feGaussianBlur in="SourceGraphic" stdDeviation="6" result="blurred"/>
              <feFlood id="cb-rect" x="88" y="34" width="184" height="148" flood-color="white" flood-opacity="1" result="mask"/>
              <feComposite in="SourceGraphic" in2="mask" operator="out" result="outside"/>
              <feComposite in="blurred" in2="mask" operator="in" result="inside"/>
              <feComposite in="outside" in2="inside" operator="arithmetic" k2="1" k3="1"/>
            </filter>
          </svg>
          <div id="cb-frame" class="cb-frame">
            <div id="cb-src" class="cb-src">
              <div class="cb-tile"><b>Claude Code</b><span>128.4K tok</span></div>
              <div class="cb-tile"><b>Codex CLI</b><span>64.9K tok</span></div>
              <div class="cb-tile"><b>Cursor IDE</b><span>41.2K tok</span></div>
              <div class="cb-tile"><b>Antigravity</b><span>93.7K tok</span></div>
            </div>
            <div id="cb-pop" class="cb-pop" hidden role="dialog" aria-label="局部模糊顶层菜单">
              <strong>设备筛选菜单</strong>
              <small>仅本菜单背后的下层内容被 SVG 模糊（σ=6）</small>
              <button id="cb-close" type="button" class="action">关闭浮层</button>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="cb-open" class="action">打开顶层浮层</button>
          <label><input type="checkbox" id="cb-rt">模拟降低透明度（卸载滤镜）</label>
        </div>""",
        """
        .cb-stage{display:grid;place-items:center}
        .cb-defs{position:absolute;width:0;height:0;overflow:hidden;pointer-events:none}
        .cb-frame{position:relative;width:min(100%,340px);height:210px;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:linear-gradient(135deg,#25303d,#1c2128);color:#eef5fb}
        .cb-src{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:16px;height:100%}
        .cb-src.blur{filter:url(#cb-filter)}
        .cb-tile{padding:12px;border-radius:10px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.16);display:grid;align-content:space-between}
        .cb-tile span{color:#b7ead4;font:600 12px/1 ui-monospace,Consolas,monospace}
        .cb-pop{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(calc(100% - 36px),210px);padding:14px;border-radius:12px;background:rgba(36,42,49,.78);border:1px solid rgba(255,255,255,.26);box-shadow:0 12px 28px #0005;display:grid;gap:8px;text-align:center}
        .cb-pop[hidden]{display:none}
        .cb-pop small{color:#d3dde8;font-size:11px}""",
        """
        const frame=$('#cb-frame'),src=$('#cb-src'),pop=$('#cb-pop'),rect=$('#cb-rect'),rt=$('#cb-rt');
        let open=false;
        function syncFilter(){
          const active=open&&!rt.checked;
          src.classList.toggle('blur',active);
          if(active){
            const fr=frame.getBoundingClientRect(),pr=pop.getBoundingClientRect();
            rect.setAttribute('x',String(Math.round(pr.left-fr.left)));
            rect.setAttribute('y',String(Math.round(pr.top-fr.top)));
            rect.setAttribute('width',String(Math.round(pr.width)));
            rect.setAttribute('height',String(Math.round(pr.height)));
          }
          say(!open?'空闲态 · SVG <filter> 未启用（零开销）':rt.checked?'降低透明度态 · 已主动卸载局部模糊滤镜':'活跃态 · 仅浮层覆盖矩形应用 stdDeviation=6 局部模糊');
        }
        $('#cb-open').onclick=()=>{open=!open;pop.hidden=!open;syncFilter()};
        $('#cb-close').onclick=()=>{open=false;pop.hidden=true;syncFilter()};
        rt.onchange=syncFilter;
        syncFilter();""",
    )
