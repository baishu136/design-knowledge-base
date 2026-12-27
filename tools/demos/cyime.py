"""Independent Web studies for CyIME Android IME components."""


def register(add):
    add(
        'tri-state-floating-keyboard-container',
        '三态自适应键盘容器',
        '切换固定/悬浮/分体三态；悬浮态拖动底条、按住底条 1000 ms 锁定（再按 500 ms 解锁），锁定时拖动触发 360 ms 拒拖抖动。',
        '独立复现 FloatingKeyboardContainer / FloatingLockHandle / FloatingRotation 的三态切换、对称双弧锁边、360 ms 正弦阻尼拒拖抖动与 ±90° 4° 吸附；不含 Android IME Insets 与透明窗口透传。',
        """
        <div class="stage cy-stage">
          <div id="desk" class="cy-desk">
            <div id="kb" class="cy-kb fixed">
              <svg class="lock-svg" viewBox="0 0 260 154" preserveAspectRatio="none" aria-hidden="true">
                <path id="arc-l" fill="none" stroke="#42639C" stroke-width="3.5" stroke-linecap="round"/>
                <path id="arc-r" fill="none" stroke="#42639C" stroke-width="3.5" stroke-linecap="round"/>
              </svg>
              <div class="kb-rows" id="rows">
                <div class="kb-r"><i>Q</i><i>W</i><i>E</i><i>R</i><i>T</i><span class="gap"></span><i>Y</i><i>U</i><i>I</i><i>O</i><i>P</i></div>
                <div class="kb-r"><i>A</i><i>S</i><i>D</i><i>F</i><i>G</i><span class="gap"></span><i>H</i><i>J</i><i>K</i><i>L</i></div>
                <div class="kb-r"><i>Z</i><i>X</i><i>C</i><i>V</i><span class="gap"></span><i>B</i><i>N</i><i>M</i></div>
              </div>
              <button id="footer" class="cy-foot" type="button" hidden aria-label="悬浮拖动条（长按锁定）">
                <span id="lock-ico">━</span>
              </button>
            </div>
          </div>
        </div>
        <div class="tools">
          <select id="mode" aria-label="键盘形态"><option value="fixed">固定态</option><option value="floating" selected>悬浮态</option><option value="split">分体态</option></select>
          <button id="toggle-lock">模拟锁边扫掠</button>
          <button id="nudge">测试锁定误拖</button>
          <label>旋转<input id="rot" type="range" min="-45" max="45" value="0" aria-label="悬浮旋转角度"></label>
        </div>""",
        """
        .cy-stage{display:block;padding:12px;min-height:0}
        .cy-desk{position:relative;height:260px;width:100%;border-radius:16px;background:linear-gradient(180deg,#12151e,#0c0e15);border:1px solid var(--line);overflow:hidden;display:grid;place-items:end center;padding:12px}
        .cy-kb{position:relative;width:min(100%,280px);padding:10px 8px 8px;border-radius:16px;background:#1d202be8;border:1px solid #42639c66;box-shadow:0 12px 30px #0007;transition:width 220ms ease}
        .cy-kb.fixed{width:100%;border-radius:16px 16px 6px 6px}
        .cy-kb.split{width:100%;background:transparent;border-color:transparent;box-shadow:none}
        .cy-kb.floating{margin-bottom:26px}
        .cy-kb.locked{border-color:#7daeff}
        .lock-svg{position:absolute;inset:-2px;width:calc(100% + 4px);height:calc(100% + 4px);pointer-events:none}
        .kb-rows{display:grid;gap:5px}
        .kb-r{display:flex;gap:4px;justify-content:center}
        .kb-r i{font-style:normal;flex:1;height:28px;border-radius:7px;background:#262b38;border:1px solid #353b4e;display:grid;place-items:center;font-size:12px;font-weight:600;color:#e6ecf8}
        .gap{width:0;transition:width 240ms ease}.cy-kb.split .gap{width:34px}
        .cy-kb.split .kb-r i{background:#232836;box-shadow:0 3px 8px #0005}
        .cy-foot{width:100%;height:24px;min-height:0;margin-top:6px;padding:0;border:0;background:transparent;display:grid;place-items:center;color:#7daeff;cursor:grab;font-size:14px}
        .cy-kb.locked .cy-foot{cursor:not-allowed}""",
        """
        const kb=$('#kb'),foot=$('#footer'),ico=$('#lock-ico'),arcL=$('#arc-l'),arcR=$('#arc-r'),rot=$('#rot');
        // Symmetrical perimeter paths from bottom-center to top-center
        arcL.setAttribute('d','M130 152 H16 Q2 152 2 138 V16 Q2 2 16 2 H130');
        arcR.setAttribute('d','M130 152 H244 Q258 152 258 138 V16 Q258 2 244 2 H130');
        const len=arcL.getTotalLength();
        [arcL,arcR].forEach(p=>{p.style.strokeDasharray=len;p.style.strokeDashoffset=len;p.style.opacity='0'});
        let mode='floating',locked=false,tx=0,ty=0,deg=0,holdJob=0,shakeJob=0;
        function applyTransform(){kb.style.transform=mode==='floating'?`translate(${tx}px,${ty}px) rotate(${deg}deg)`:'none'}
        function setMode(m){
          mode=m;kb.className='cy-kb '+m+(locked&&m==='floating'?' locked':'');
          foot.hidden=m!=='floating';rot.disabled=m!=='floating';
          if(m!=='floating'){tx=0;ty=0;deg=0;rot.value='0'}
          applyTransform();
          say({fixed:'固定态 · 贴底满宽',floating:'悬浮态 · 可拖动/旋转/长按锁定',split:'分体态 · 中缝挖空让出底层'}[m]);
        }
        function runSweep(targetLock){
          cancelAnimationFrame(holdJob);
          const dur=targetLock?880:380,t0=performance.now();
          [arcL,arcR].forEach(p=>p.style.opacity='1');
          function step(now){
            const t=motion.matches?1:clamp((now-t0)/dur,0,1);
            [arcL,arcR].forEach(p=>p.style.strokeDashoffset=String(len*(1-t)));
            if(t<1){holdJob=requestAnimationFrame(step)}else{
              locked=targetLock;kb.classList.toggle('locked',locked);ico.textContent=locked?'🔒':'━';
              setTimeout(()=>[arcL,arcR].forEach(p=>{p.style.opacity='0';p.style.strokeDashoffset=len}),ms(240));
              say(locked?'已锁定悬浮位置（1000 ms 扫掠完成）':'已解锁悬浮位置（500 ms 解锁完成）');
            }
          }
          holdJob=requestAnimationFrame(step);
        }
        function doNudge(){
          if(mode!=='floating')setMode('floating');
          if(!locked){locked=true;kb.classList.add('locked');ico.textContent='🔒'}
          cancelAnimationFrame(shakeJob);
          if(motion.matches){say('已锁定 · 拒拖反馈（减少动态）');return}
          const t0=performance.now();
          function step(now){
            const t=clamp((now-t0)/360,0,1),dx=Math.sin(t*6*Math.PI)*(1-t)*4;
            ico.style.transform=`translateX(${dx.toFixed(2)}px)`;
            if(t<1)shakeJob=requestAnimationFrame(step);else ico.style.transform='';
          }
          shakeJob=requestAnimationFrame(step);say('已锁定 · 360 ms 三周期阻尼横抖拒拖');
        }
        let sx=0,sy=0,bx=0,by=0;
        drag(foot,e=>{if(locked){doNudge();return}sx=e.clientX;sy=e.clientY;bx=tx;by=ty},
          e=>{if(locked)return;tx=clamp(bx+e.clientX-sx,-60,60);ty=clamp(by+e.clientY-sy,-50,24);applyTransform();say(`悬浮拖动 (${Math.round(tx)}, ${Math.round(ty)})`)},
          ()=>{});
        $('#mode').onchange=e=>setMode(e.target.value);
        $('#toggle-lock').onclick=()=>{if(mode!=='floating')setMode('floating');runSweep(!locked)};
        $('#nudge').onclick=doNudge;
        rot.oninput=()=>{let v=+rot.value;if(Math.abs(v)<=4)v=0;deg=v;applyTransform();say(v===0?'旋转 0°（4° 自动吸附回正）':'悬浮旋转 '+v+'°')};
        setMode('floating');""",
    )

    add(
        'key-choice-bubble-overlay',
        '双轨按键浮标与长按胶囊选择器',
        '点击按键体验 60 ms 滞留 + 90 ms 淡出按压浮标；长按或点“展开长按胶囊”拖动选格，观察 0.7/1000 弹簧圆盘追踪。',
        '独立复现 SwipeBubbleOverlay / SwipeBubble / CyMotion 的 50 dp 胶囊展开弹簧（0.8/800）、圆盘追踪弹簧（0.7/1000）、键区轻暗遮罩与下滑取消语义。',
        """
        <div class="stage bub-stage">
          <div id="pad" class="bub-pad">
            <i id="scrim" class="bub-scrim"></i>
            <div id="cap" class="bub-cap" hidden>
              <i id="disc" class="bub-disc"></i>
              <div id="cells" class="bub-cells"></div>
            </div>
            <div class="bub-keys">
              <button type="button" class="k" data-k="A" data-opts="á,à,ā,ǎ,@">A</button>
              <button type="button" class="k" data-k="E" data-opts="é,è,ē,ě,€">E</button>
              <button type="button" class="k" data-k="O" data-opts="ó,ò,ō,ǒ,°">O</button>
              <button type="button" class="k" data-k="U" data-opts="ú,ù,ū,ǔ,ü">U</button>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="open-long" class="action">展开长按胶囊</button>
          <button id="step-opt">右移选项圆盘</button>
          <button id="cancel-opt">下滑取消</button>
        </div>""",
        """
        .bub-stage{display:grid;place-items:center}
        .bub-pad{position:relative;width:min(100%,340px);height:190px;border-radius:16px;background:#141720;border:1px solid var(--line);display:flex;align-items:flex-end;justify-content:center;padding:18px 14px;overflow:hidden}
        .bub-scrim{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none;transition:opacity 120ms ease}
        .bub-pad.dim .bub-scrim{opacity:.38}
        .bub-keys{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;width:100%;position:relative}
        .k{height:48px;border-radius:8px;background:#232734;border:1px solid #353b4e;color:#f0f4fc;font-size:18px;font-weight:600;box-shadow:0 2px 0 #0005}
        .bub-cap{position:absolute;top:24px;left:50%;translate:-50% 0;height:50px;padding:0 6px;border-radius:25px;background:#252a38;border:1px solid #404860;box-shadow:0 10px 26px #0008;display:flex;align-items:center;z-index:2;transform-origin:center bottom}
        .bub-disc{position:absolute;top:6px;left:6px;width:38px;height:38px;border-radius:50%;background:#4f78c4;pointer-events:none;transition:opacity 100ms}
        .bub-cells{position:relative;display:flex;z-index:1}
        .bub-cells button{width:38px;height:38px;min-height:0;padding:0;border:0;background:transparent;font-size:16px;font-weight:500;color:#dbe4f4;transition:color 120ms,font-size 120ms}
        .bub-cells button.sel{color:#fff;font-size:20px;font-weight:700}""",
        """
        const pad=$('#pad'),cap=$('#cap'),disc=$('#disc'),cellsEl=$('#cells');
        let opts=['é','è','ē','ě','€'],idx=2,open=false,pos=2,vel=0,job=0,hideT=0;
        function stepSpring(){
          if(motion.matches){pos=idx;vel=0;disc.style.transform=`translateX(${pos*38}px)`;return}
          let last=performance.now();cancelAnimationFrame(job);
          function tick(now){
            const dt=Math.min(.032,(now-last)/1000);last=now;
            const d=pos-idx,w=Math.sqrt(1000),a=-1000*d-2*.7*w*vel;
            vel+=a*dt;pos+=vel*dt;
            disc.style.transform=`translateX(${(pos*38).toFixed(2)}px)`;
            if(Math.abs(pos-idx)<.003&&Math.abs(vel)<.01){pos=idx;vel=0;disc.style.transform=`translateX(${pos*38}px)`;job=0;return}
            job=requestAnimationFrame(tick);
          }
          job=requestAnimationFrame(tick);
        }
        function showCapsule(list,startIdx=2){
          clearTimeout(hideT);opts=list;idx=startIdx;open=true;
          pad.classList.add('dim');cap.hidden=false;disc.style.opacity='1';
          cellsEl.replaceChildren();
          opts.forEach((ch,i)=>{
            const b=document.createElement('button');b.type='button';b.textContent=ch;
            if(i===idx)b.className='sel';
            b.onclick=()=>pick(i,true);
            cellsEl.append(b);
          });
          pos=idx;vel=0;disc.style.transform=`translateX(${pos*38}px)`;
          if(!motion.matches)cap.animate([{transform:'scaleX(.32) scaleY(.82)',opacity:0},{transform:'scaleX(1.02) scaleY(1)',opacity:1,offset:.72},{transform:'none',opacity:1}],{duration:190,easing:'ease-out'});
          say('长按胶囊展开（0.8/800 弹簧）· 当前高亮 '+opts[idx]);
        }
        function pick(i,commit=false){
          if(!open)return;idx=i;
          all('#cells button').forEach((b,k)=>b.classList.toggle('sel',k===idx));
          disc.style.opacity=idx<0?'0':'1';
          if(idx>=0)stepSpring();
          if(commit){
            const chosen=opts[idx];closeCapsule();say('松手提交字符「'+chosen+'」· 90 ms 快淡出');
          }else say(idx<0?'已下滑移出胶囊 · 松手取消不输入':'弹簧高亮切换至「'+opts[idx]+'」（0.7/1000）');
        }
        function closeCapsule(){
          open=false;pad.classList.remove('dim');
          if(motion.matches){cap.hidden=true;return}
          const a=cap.animate([{opacity:1},{opacity:0}],{duration:90,easing:'ease-in'});
          a.onfinish=()=>{if(!open)cap.hidden=true};
        }
        all('.k').forEach(btn=>{
          btn.onclick=()=>{
            clearTimeout(hideT);open=false;pad.classList.remove('dim');cap.hidden=false;disc.style.opacity='0';
            cellsEl.innerHTML=`<button type="button" style="font-size:20px;font-weight:700;color:#42639c">${btn.dataset.k}</button>`;
            say('按压浮标「'+btn.dataset.k+'」· 60 ms 滞留后 90 ms 淡出');
            hideT=setTimeout(()=>closeCapsule(),ms(180));
          };
          btn.oncontextmenu=e=>{e.preventDefault();showCapsule(btn.dataset.opts.split(','),2)};
        });
        $('#open-long').onclick=()=>showCapsule(['é','è','ē','ě','€'],2);
        $('#step-opt').onclick=()=>{if(!open)showCapsule(['é','è','ē','ě','€'],0);else pick((idx+1)%opts.length,false)};
        $('#cancel-opt').onclick=()=>{if(!open)showCapsule(['é','è','ē','ě','€'],2);pick(-1,false);setTimeout(()=>closeCapsule(),ms(160))};
        say('点击按键看按压浮标，或点击按钮展开长按胶囊');""",
    )

    add(
        'adaptive-candidate-bar',
        '自适应候选栏与向下揭幕面板',
        '在候选栏右拉越过 48 px 门槛展开更多候选，观察 0.5× 橡皮筋与 240/180 ms 向下揭幕（收起不挡下方按键）；支持字号自适应。',
        '独立复现 CandidateBar / CandidatePullGestures / KeyboardPanelReveal 的 0.5× 阻尼拉动、150 ms 回弹、240/180 ms 揭幕与收起裁切触摸区；不含真实 Rime 词库引擎。',
        """
        <div class="stage cb-stage">
          <div class="cb-shell">
            <div id="bar" class="cb-bar">
              <div id="strip" class="cb-strip" tabindex="0" aria-label="候选词列（向右拖拽展开）">
                <button type="button" class="cand first">输入法</button>
                <button type="button" class="cand">候选栏</button>
                <button type="button" class="cand">橡皮筋</button>
                <button type="button" class="cand">揭幕</button>
                <button type="button" class="cand">丝滑</button>
              </div>
              <button id="exp" class="cb-exp" type="button" aria-expanded="false" aria-label="展开更多候选">⌄</button>
            </div>
            <div class="cb-body">
              <div class="cb-keys" id="under-keys">
                <button type="button">A</button><button type="button">S</button><button type="button">D</button><button type="button">F</button><button type="button">G</button>
              </div>
              <div id="panel" class="cb-panel" hidden>
                <div class="cb-grid">
                  <button type="button">输入法</button><button type="button">候选词</button><button type="button">自适应</button>
                  <button type="button">向下揭幕</button><button type="button">收起不挡打字</button><button type="button">高摩擦</button>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="toggle-p" class="action">展开/收起揭幕面板</button>
          <button id="pull-sim">模拟尽头橡皮筋拉动</button>
          <label>字号<select id="fsize"><option value="16">19 sp 默认</option><option value="22">30 sp 大字等比撑高</option></select></label>
        </div>""",
        """
        .cb-stage{display:grid;place-items:center}
        .cb-shell{width:min(100%,380px);border-radius:14px;background:var(--card);border:1px solid var(--line);overflow:hidden;box-shadow:var(--shadow)}
        .cb-bar{display:flex;align-items:center;border-bottom:1px solid var(--line);background:var(--soft);padding:0 6px;min-height:44px}
        .cb-strip{flex:1;display:flex;gap:4px;overflow:hidden;touch-action:none;cursor:grab;padding:4px 0}
        .cand{border:0;background:transparent;min-height:34px;padding:4px 10px;white-space:nowrap;font-size:var(--cs,16px)}
        .cand.first{color:#7daeff;font-weight:650}
        .cb-exp{width:34px;height:34px;min-height:0;padding:0;border:0;background:transparent;color:var(--ink);transition:transform 180ms}
        .cb-exp[aria-expanded=true]{transform:rotate(180deg)}
        .cb-body{position:relative;height:142px;padding:12px;background:#13161f}
        .cb-keys{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;height:100%;align-content:end}
        .cb-keys button{height:44px;border-radius:8px;background:#232734;border:1px solid #353b4e;color:#f0f4fc;font-weight:600}
        .cb-panel{position:absolute;inset:0;background:var(--card);padding:12px;will-change:clip-path,transform,opacity}
        .cb-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
        .cb-grid button{min-height:36px;font-size:13px}""",
        """
        const strip=$('#strip'),panel=$('#panel'),exp=$('#exp');let open=false,anim=null,sx=0,pull=0;
        function setPanel(next){
          open=next;exp.setAttribute('aria-expanded',String(open));
          if(anim)anim.cancel();
          if(open){
            panel.hidden=false;panel.style.pointerEvents='auto';
            if(!motion.matches)anim=panel.animate([{clipPath:'inset(0 0 100% 0)',transform:'translateY(-10px)',opacity:.5},{clipPath:'inset(0 0 0% 0)',transform:'none',opacity:1}],{duration:240,easing:'cubic-bezier(.05,.7,.1,1)'});
            say('面板 240 ms 强调减速向下揭幕');
          }else{
            panel.style.pointerEvents='none'; // 收起瞬间放行下方按键触摸
            if(motion.matches){panel.hidden=true;say('面板已收起');return}
            anim=panel.animate([{clipPath:'inset(0 0 0% 0)',transform:'none',opacity:1},{clipPath:'inset(0 0 100% 0)',transform:'translateY(-10px)',opacity:0}],{duration:180,easing:'ease-in-out'});
            anim.onfinish=()=>{if(!open)panel.hidden=true};
            say('面板 180 ms 收起 · 触摸已即时放行给下方按键');
          }
        }
        drag(strip,e=>{sx=e.clientX;pull=0;strip.style.transition='none'},
          e=>{pull=clamp((e.clientX-sx)*.5,-72,72);strip.style.transform=`translateX(${pull.toFixed(1)}px)`;say(Math.abs(pull)>=24?'已过拉动门槛 · 松手展开候选':'橡皮筋阻尼 0.5×（'+Math.round(pull)+' px）')},
          (_,cancel)=>{strip.style.transition=motion.matches?'none':'transform 150ms ease-out';strip.style.transform='none';if(!cancel&&Math.abs(pull)>=24)setPanel(!open);else say('松手 150 ms 回弹归零')});
        $('#exp').onclick=$('#toggle-p').onclick=()=>setPanel(!open);
        $('#pull-sim').onclick=()=>{
          if(motion.matches){setPanel(!open);return}
          const a=strip.animate([{transform:'none'},{transform:'translateX(36px)'},{transform:'none'}],{duration:320,easing:'ease-out'});
          a.onfinish=()=>setPanel(!open);say('尽头外拉过门槛 · 150 ms 回弹并展开面板');
        };
        $('#fsize').onchange=e=>{$('.cb-bar').style.setProperty('--cs',e.target.value+'px');say('候选栏字号切换 · 栏高自动随密度撑开')};
        all('.cb-keys button').forEach(b=>b.onclick=()=>say('下方按键「'+b.textContent+'」直接响应（未被面板吞键）'));
        all('.cb-grid button,.cand').forEach(b=>b.onclick=()=>{if(open)setPanel(false);say('已上屏候选词「'+b.textContent+'」')});
        say('候选条就绪 · 拖拽或点击体验揭幕面板');""",
    )

    add(
        'liquid-glass-material-keycap',
        '液态玻璃透镜与对比度自保键帽',
        '在彩色壁纸、纯白与纯黑最坏底图上切换三档 AGSL 等价液态玻璃折射与色散，按压键帽观察 1.35× 凸透镜高光与 WCAG 4.5:1 自动对比度补偿。',
        '升级为 WebGL2 GLSL ES 3.00 凸透镜 UV 折射与 RGB 波长色散实时片元着色器（无 WebGL2 时自动回退 Canvas 2D），复现 LiquidGlassStrength（STANDARD / STRONG / STRONGEST）与 FrostedGlassConfig.legibleOver 4.5:1 护栏算法；非 Android 原生 RuntimeShader。',
        """
        <div class="stage lg-stage" id="bg-box" data-bg="photo">
          <div class="lg-deck" id="lg-deck">
            <canvas id="lg-gl" width="640" height="320" aria-hidden="true"></canvas>
            <div class="lg-keys">
              <button id="k1" class="lg-key" data-idx="0" type="button">A</button>
              <button id="k2" class="lg-key" data-idx="1" type="button">中</button>
              <button id="k3" class="lg-key fn" data-idx="2" type="button">⌫</button>
            </div>
            <div class="lg-hud">
              <small id="ratio" class="lg-badge">WCAG 最坏对比度补偿 ≥ 4.5:1</small>
              <small id="gl-mode" class="lg-badge gl">WebGL2 AGSL Shader</small>
            </div>
          </div>
        </div>
        <div class="tools">
          <select id="str" aria-label="液态玻璃档位"><option value="standard">标准 STANDARD (0.75dp)</option><option value="strong">强 STRONG (bevel 9dp)</option><option value="strongest" selected>最强 STRONGEST (bevel 12dp)</option></select>
          <select id="wall" aria-label="底图场景"><option value="photo">彩色动态壁纸</option><option value="white">最坏纯白底</option><option value="black">最坏纯黑底</option></select>
          <label>透明度<input id="op" type="range" min="15" max="90" value="35" aria-label="键帽基准透明度"></label>
        </div>""",
        """
        .lg-stage{display:grid;place-items:center;padding:14px;background:#14161c}
        .lg-deck{position:relative;width:min(100%,420px);aspect-ratio:2/1;border-radius:18px;overflow:hidden;display:grid;place-items:center;border:1px solid #ffffff22;box-shadow:0 20px 50px #0006}
        html.is-card .lg-deck{width:100%;height:100%;max-width:none;aspect-ratio:auto;border-radius:0;border:0;box-shadow:none}
        #lg-gl{position:absolute;inset:0;width:100%;height:100%;display:block}
        .lg-keys{position:relative;z-index:2;display:grid;grid-template-columns:repeat(3,82px);gap:14px;margin-bottom:18px}
        @media(max-width:400px){.lg-keys{grid-template-columns:repeat(3,68px);gap:10px}}
        .lg-key{
          position:relative;height:62px;border-radius:14px;font-size:21px;font-weight:700;color:#0f141e;
          background:rgb(255 255 255 / var(--a,.48));border:var(--sw,1.5px) solid rgb(255 255 255 / .76);
          box-shadow:inset 1px 1.5px 4px rgb(255 255 255 / .72),inset -1px -2px 6px rgb(90 165 255 / var(--disp,.32)),0 10px 22px #0004;
          transition:transform 95ms cubic-bezier(.22,1,.36,1),box-shadow 120ms;
        }
        .lg-key:hover:enabled{background:rgb(255 255 255 / var(--a,.48))}
        .lg-key:active,.lg-key.hit{transform:scale(.93);box-shadow:inset 2px 2px 10px rgb(255 255 255 / .96),inset -2px -2px 12px rgb(120 205 255 / .62),0 3px 10px #0004}
        .lg-key.fn{background:rgb(235 242 255 / var(--a,.48))}
        .lg-hud{position:absolute;left:10px;right:10px;bottom:10px;z-index:3;display:flex;justify-content:space-between;gap:6px;flex-wrap:wrap;pointer-events:none}
        .lg-badge{padding:3px 9px;border-radius:999px;background:#0a0c12c2;color:#f1f5f9;font:600 11px/1.3 Consolas,monospace;backdrop-filter:blur(6px)}
        .lg-badge.gl{color:#7dd3fc;border:1px solid #38bdf844}""",
        """
        const box=$('#bg-box'),cv=$('#lg-gl'),keys=all('.lg-key'),op=$('#op'),str=$('#str'),wall=$('#wall');
        const specs={standard:{sw:'0.75px',bevel:.14,disp:.10,refract:.012},strong:{sw:'1.3px',bevel:.26,disp:.24,refract:.028},strongest:{sw:'1.7px',bevel:.36,disp:.38,refract:.046}};
        const lum=c=>c<=.03928?c/12.92:((c+.055)/1.055)**2.4;
        let pulse=[0,0,0],t0=performance.now(),raf=0,curA=.55;

        /* WebGL2 AGSL-等价凸透镜折射与 RGB 色散片元着色器 */
        const gl=cv.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:true});
        let prog=null,uLoc={};
        if(gl){
          const vs=`#version 300 es
            in vec2 p;out vec2 vUv;
            void main(){vUv=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
          const fs=`#version 300 es
            precision highp float;
            in vec2 vUv;out vec4 fragColor;
            uniform float uTime,uBevel,uRefract,uDisp,uWall;
            uniform vec3 uPulse;
            vec3 wallpaper(vec2 uv,float t){
              if(uWall>1.5)return vec3(0.02,0.025,0.035);
              if(uWall>0.5)return vec3(0.96,0.97,0.985);
              vec2 q=uv*2.0-1.0;
              float w1=sin(q.x*2.4+t*.6+cos(q.y*2.2-t*.4));
              float w2=cos(q.y*3.1-t*.5+sin(q.x*1.9+t*.3));
              vec3 c1=vec3(0.11,0.29,0.62);
              vec3 c2=vec3(0.76,0.32,0.58);
              vec3 c3=vec3(0.96,0.64,0.34);
              vec3 c4=vec3(0.16,0.68,0.72);
              vec3 col=mix(c1,c2,smoothstep(-1.0,1.0,w1));
              col=mix(col,c3,smoothstep(-0.6,1.0,w2)*.72);
              col+=c4*smoothstep(0.4,1.0,sin((uv.x+uv.y)*7.0-t*.8))*.28;
              float stripes=0.5+0.5*sin((uv.x*18.0-uv.y*12.0));
              return col*(0.88+0.12*stripes);
            }
            float sdBox(vec2 p,vec2 b,float r){
              vec2 d=abs(p)-b+r;return length(max(d,0.))+min(max(d.x,d.y),0.)-r;
            }
            void main(){
              vec2 uv=vec2(vUv.x,1.0-vUv.y);
              vec2 asp=vec2(2.0,1.0);
              vec2 p=(uv-vec2(0.5,0.458))*asp;
              vec3 base=wallpaper(uv,uTime);
              vec3 outCol=base;
              for(int i=0;i<3;i++){
                float cx=(float(i)-1.0)*0.456;
                vec2 lp=p-vec2(cx,0.0);
                float d=sdBox(lp,vec2(0.192,0.148),0.056);
                if(d<0.025){
                  float inside=smoothstep(0.012,-0.008,d);
                  float edge=smoothstep(-uBevel*0.55,0.0,d);
                  vec2 n=normalize(lp+vec2(1e-4))*edge;
                  float pr=i==0?uPulse.x:i==1?uPulse.y:uPulse.z;
                  float rf=uRefract*(1.0+0.35*pr);
                  vec2 uvR=clamp(uv-n*(rf*(1.0+uDisp)),0.002,0.998);
                  vec2 uvG=clamp(uv-n*rf,0.002,0.998);
                  vec2 uvB=clamp(uv-n*(rf*(1.0-uDisp)),0.002,0.998);
                  vec3 refr=vec3(wallpaper(uvR,uTime).r,wallpaper(uvG,uTime).g,wallpaper(uvB,uTime).b);
                  float rim=pow(clamp(edge,0.0,1.0),2.4);
                  float spec=pow(clamp(dot(normalize(-lp+vec2(0.12,0.18)),vec2(0.65,0.75)),0.0,1.0),5.0);
                  vec3 glass=refr+vec3(0.95,0.98,1.0)*(rim*(0.28+0.42*pr)+spec*0.18);
                  glass+=vec3(0.45,0.75,1.0)*rim*uDisp*0.45;
                  outCol=mix(outCol,glass,inside);
                }
              }
              fragColor=vec4(outCol,1.0);
            }`;
          const compile=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return gl.getShaderParameter(s,gl.COMPILE_STATUS)?s:null};
          const s1=compile(gl.VERTEX_SHADER,vs),s2=compile(gl.FRAGMENT_SHADER,fs);
          if(s1&&s2){
            prog=gl.createProgram();gl.attachShader(prog,s1);gl.attachShader(prog,s2);gl.linkProgram(prog);
            if(gl.getProgramParameter(prog,gl.LINK_STATUS)){
              const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);
              gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
              const loc=gl.getAttribLocation(prog,'p');gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
              for(const k of ['uTime','uBevel','uRefract','uDisp','uWall','uPulse'])uLoc[k]=gl.getUniformLocation(prog,k);
            }else prog=null;
          }
        }
        const ctx2d=!prog?cv.getContext('2d'):null;
        $('#gl-mode').textContent=prog?'WebGL2 AGSL Shader':'Canvas 2D 回退';

        function drawFrame(now){
          const t=motion.matches?1.2:((now-t0)/1000)*timeScale();
          for(let i=0;i<3;i++)pulse[i]=Math.max(0,pulse[i]-0.045);
          const s=specs[str.value],wMode=wall.value==='photo'?0:wall.value==='white'?1:2;
          if(prog){
            gl.viewport(0,0,cv.width,cv.height);gl.useProgram(prog);
            gl.uniform1f(uLoc.uTime,t);gl.uniform1f(uLoc.uBevel,s.bevel);gl.uniform1f(uLoc.uRefract,s.refract);
            gl.uniform1f(uLoc.uDisp,s.disp);gl.uniform1f(uLoc.uWall,wMode);gl.uniform3fv(uLoc.uPulse,pulse);
            gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
          }else if(ctx2d){
            if(wMode===1){ctx2d.fillStyle='#f5f7fb';ctx2d.fillRect(0,0,640,320)}
            else if(wMode===2){ctx2d.fillStyle='#06070a';ctx2d.fillRect(0,0,640,320)}
            else{
              const g=ctx2d.createLinearGradient(0,0,640,320);
              g.addColorStop(0,'#1e4b9e');g.addColorStop(.52,'#b9538c');g.addColorStop(1,'#f2a25a');
              ctx2d.fillStyle=g;ctx2d.fillRect(0,0,640,320);
            }
          }
          if(!motion.matches&&!document.hidden)raf=requestAnimationFrame(drawFrame);else raf=0;
        }

        function update(){
          const s=specs[str.value],base=+op.value/100;
          let a=base;
          while(a<.98){const L=lum(a);if((L+.05)/(lum(17/255)+.05)>=4.5)break;a=Math.min(1,a+.04)}
          curA=a;
          const cr=((lum(a)+.05)/(lum(17/255)+.05)).toFixed(1);
          box.dataset.bg=wall.value;
          keys.forEach(k=>{k.style.setProperty('--a',(a*.82).toFixed(2));k.style.setProperty('--sw',s.sw);k.style.setProperty('--disp',s.disp)});
          $('#ratio').textContent=`请求 ${Math.round(base*100)}% → 补偿 ${Math.round(a*100)}% · 最坏对比度 ${cr}:1`;
          say(`档位 ${str.value} · 对比度护栏 ${cr}:1（≥ 4.5:1）`);
          if(!raf)drawFrame(performance.now());
        }
        str.onchange=wall.onchange=op.oninput=update;
        keys.forEach((k,i)=>k.onclick=()=>{
          pulse[i]=1;k.classList.add('hit');setTimeout(()=>k.classList.remove('hit'),180);
          say('按下「'+k.textContent+'」· 透镜高光 1.35× 与 RGB 色散增强');
          if(!raf)drawFrame(performance.now());
        });
        motion.addEventListener('change',()=>{cancelAnimationFrame(raf);raf=0;drawFrame(performance.now())});
        document.addEventListener('visibilitychange',()=>{if(document.hidden){cancelAnimationFrame(raf);raf=0}else if(!raf)drawFrame(performance.now())});
        update();""",
    )

    add(
        'dual-ink-handwriting-canvas',
        '双墨迹压感手写板',
        '在画布内连续书写体验手指柔肩墨迹或模拟 S Pen 压感二次贝塞尔细分，切换透明纸观察反色护底与半屏/全屏展开。',
        '独立复现 handwriting/StrokeRenderer.kt 的手指 3.5 dp 柔肩墨迹、S Pen 压感公式 0.62+0.72*p、一阶低通滤波 0.6/0.4 与透明底反色护底；不含 ONNX 离线手写识别引擎。',
        """
        <div class="stage hw-stage">
          <div id="paper" class="hw-paper">
            <span class="hw-pill" id="pill">中文手写 · 手指墨迹</span>
            <canvas id="hw-cv" width="380" height="170" aria-label="手写画布"></canvas>
          </div>
        </div>
        <div class="tools">
          <button id="demo-stroke" class="action">绘制示例笔迹</button>
          <button id="clear">清空</button>
          <label><input type="checkbox" id="spen">S Pen 压感模式</label>
          <label><input type="checkbox" id="trans">透明玻璃底（护底描边）</label>
          <label><input type="checkbox" id="expand">全屏展开高度</label>
        </div>""",
        """
        .hw-stage{display:grid;place-items:center}
        .hw-paper{position:relative;width:min(100%,380px);height:170px;border-radius:14px;background:var(--card);border:1px solid var(--line);overflow:hidden;transition:height 240ms cubic-bezier(.05,.7,.1,1)}
        .hw-paper.tall{height:240px}
        .hw-paper.trans{background:linear-gradient(135deg,#253654,#6a4c7a)}
        .hw-pill{position:absolute;left:10px;top:10px;padding:3px 9px;border-radius:999px;background:#42639c;color:white;font-size:11px;font-weight:600;pointer-events:none}
        #hw-cv{display:block;width:100%;height:100%;touch-action:none;cursor:crosshair}""",
        """
        const cv=$('#hw-cv'),ctx=cv.getContext('2d'),paper=$('#paper');
        let strokes=[],cur=null,spen=false,trans=false;
        function render(){
          ctx.clearRect(0,0,cv.width,cv.height);
          const ink=trans?'#ffffff':'#dce6fa',guard=trans?'rgba(0,0,0,.55)':null;
          for(const st of strokes){
            if(st.pts.length<2)continue;
            ctx.lineCap='round';ctx.lineJoin='round';
            if(st.spen){
              let fp=st.pts[0].p;
              for(let i=1;i<st.pts.length;i++){
                const a=st.pts[i-1],b=st.pts[i];fp=.6*fp+.4*b.p;
                const w=3.4*(.62+.72*fp);
                if(guard){ctx.strokeStyle=guard;ctx.lineWidth=w+2.2;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()}
                ctx.strokeStyle=ink;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();
              }
            }else{
              const trace=()=>{ctx.beginPath();ctx.moveTo(st.pts[0].x,st.pts[0].y);for(let i=1;i<st.pts.length;i++)ctx.lineTo(st.pts[i].x,st.pts[i].y);ctx.stroke()};
              if(guard){ctx.strokeStyle=guard;ctx.lineWidth=5.5;trace()}
              ctx.strokeStyle=trans?'rgba(255,255,255,.18)':'rgba(125,174,255,.22)';ctx.lineWidth=5.5;trace();
              ctx.strokeStyle=ink;ctx.lineWidth=3.5;trace();
            }
          }
        }
        function pt(e){const r=cv.getBoundingClientRect();return {x:(e.clientX-r.left)/r.width*cv.width,y:(e.clientY-r.top)/r.height*cv.height,p:e.pressure&&e.pressure!==.5?e.pressure:Math.min(1,Math.max(.15,Math.abs(Math.sin((e.clientX-r.left)/28))))}}
        drag(cv,e=>{cur={spen,pts:[pt(e)]};strokes.push(cur);render()},e=>{if(!cur)return;cur.pts.push(pt(e));render()},()=>{cur=null;say('已记录 '+strokes.length+' 笔 · '+(spen?'S Pen 压感滤波':'手指 3.5 dp 柔肩'))});
        $('#demo-stroke').onclick=()=>{
          const s={spen,pts:[]};
          for(let i=0;i<=28;i++){const t=i/28;s.pts.push({x:70+t*230,y:95-Math.sin(t*Math.PI*2)*34,p:.2+.8*Math.sin(t*Math.PI)})}
          strokes.push(s);render();say('已绘制示例笔迹 · 共 '+strokes.length+' 笔');
        };
        $('#clear').onclick=()=>{strokes=[];render();say('画布已清空')};
        $('#spen').onchange=e=>{spen=e.target.checked;$('#pill').textContent='中文手写 · '+(spen?'S Pen 压感':'手指墨迹');say($('#pill').textContent)};
        $('#trans').onchange=e=>{trans=e.target.checked;paper.classList.toggle('trans',trans);render();say(trans?'透明玻璃纸 · 自动启用反色护底描边':'纯色底纸 · 隐藏描边')};
        $('#expand').onchange=e=>{paper.classList.toggle('tall',e.target.checked);say(e.target.checked?'全屏展开（240 ms 强调减速）':'收起至半屏（180 ms）')};
        $('#demo-stroke').click();""",
    )

    add(
        'realtime-caption-bar-and-ribbon',
        '实时字幕浮条与对数梅尔声带',
        '模拟说话流式出字与二遍纠错高亮（强调色 1 秒渐稳），观察 30 Hz 对称频谱声带；静音时收折为右下角胶囊。',
        '独立复现 CallCaptionBar / SoundRibbon / ProgressiveText 的 33 ms 帧钟节流、ATTACK=32 / RELEASE=7 声带攻放、五档适老化字号与静音胶囊收折；语音流为本地模拟数据。',
        """
        <div class="stage cap-stage">
          <div id="cap-bar" class="cap-bar">
            <div class="cap-top"><span class="cap-grip"></span><small id="cap-mode">聆听中 · 30 Hz</small></div>
            <div id="cap-lines" class="cap-lines" aria-live="polite">
              <div class="cap-ln"><i class="spk" style="background:#52b5ff"></i><span id="txt">正在离线转写周围人声……</span></div>
            </div>
            <canvas id="rib" width="320" height="36" aria-hidden="true"></canvas>
          </div>
          <button id="pill" class="cap-pill" type="button" hidden><i class="dot"></i>悬浮字幕 · 等声音</button>
        </div>
        <div class="tools">
          <button id="speak" class="action">模拟说话与二遍纠错</button>
          <button id="quiet">切换静音折叠胶囊</button>
          <select id="sz" aria-label="适老化字号"><option value="16">16 sp</option><option value="20" selected>20 sp</option><option value="24">24 sp</option><option value="32">32 sp</option></select>
        </div>""",
        """
        .cap-stage{display:grid;place-items:center}
        .cap-bar{width:min(100%,370px);padding:10px 14px 12px;border-radius:18px;background:#000000bd;color:white;display:grid;gap:8px;box-shadow:0 10px 28px #0004}
        .cap-top{display:flex;align-items:center;justify-content:space-between;font-size:11px;color:#b8c0cc}
        .cap-grip{width:28px;height:3px;border-radius:2px;background:#ffffff55}
        .cap-lines{min-height:54px;display:flex;align-items:center}
        .cap-ln{display:flex;align-items:baseline;gap:8px;font-size:var(--fs,20px);line-height:1.3}
        .spk{width:9px;height:9px;border-radius:50%;flex:none}
        .fix{color:#91b8ff;transition:color 1000ms ease}
        #rib{display:block;width:100%;height:36px}
        .cap-pill{border-radius:22px;background:#000000bd;color:white;border:0;padding:8px 16px;font-weight:600}
        .cap-pill .dot{width:9px;height:9px;border-radius:50%;background:#4ade80;display:inline-block}""",
        """
        const bar=$('#cap-bar'),pill=$('#pill'),txt=$('#txt'),cv=$('#rib'),ctx=cv.getContext('2d');
        const N=32,vals=new Float32Array(N);let active=false,quiet=false,tickId=0,phase=0,revT=0;
        function drawRib(){
          ctx.clearRect(0,0,cv.width,cv.height);
          const mid=cv.height/2,step=cv.width/(N-1);
          ctx.fillStyle='#7fb2ff99';ctx.beginPath();ctx.moveTo(0,mid);
          for(let i=0;i<N;i++){
            const edge=Math.min(1,Math.min(i,N-1-i)/2),h=Math.sqrt(vals[i])*mid*.92*edge;
            ctx.lineTo(i*step,mid-h);
          }
          for(let i=N-1;i>=0;i--){
            const edge=Math.min(1,Math.min(i,N-1-i)/2),h=Math.sqrt(vals[i])*mid*.92*edge;
            ctx.lineTo(i*step,mid+h);
          }
          ctx.closePath();ctx.fill();
        }
        function loop(){
          phase+=.22;let sum=0;
          for(let i=0;i<N;i++){
            const target=active&&!motion.matches?Math.max(0,(.35+.55*Math.sin(phase+i*.42)**2)*Math.sin(i/(N-1)*Math.PI)):0;
            const k=target>vals[i]?.45:.18;vals[i]+=(target-vals[i])*k;sum+=vals[i];
          }
          drawRib();
          if(!active&&sum<.02){clearInterval(tickId);tickId=0;$('#cap-mode').textContent='安静休眠 · 零重绘'}
        }
        function startSpeak(){
          if(quiet){quiet=false;bar.hidden=false;pill.hidden=true}
          clearTimeout(revT);active=true;$('#cap-mode').textContent='聆听中 · 33 ms 帧钟';
          if(!tickId&&!motion.matches)tickId=setInterval(loop,33);
          const draft='今天下午三点去北门开会';txt.textContent='';
          if(motion.matches){txt.textContent='今天下午三点去西门开会';active=false;drawRib();say('减少动态 · 直接显示终稿');return}
          let i=0;
          const step=()=>{
            if(i<draft.length){txt.textContent+=draft[i++];revT=setTimeout(step,55)}
            else{
              txt.innerHTML='今天下午三点去<span class="fix" id="fx">西</span>门开会';
              setTimeout(()=>{const fx=$('#fx');if(fx)fx.style.color='white';active=false},220);
              say('二遍纠错「北→西」· 1000 ms 强调色柔光渐稳');
            }
          };
          step();say('30 Hz 声带启动 · 流式逐字揭示');
        }
        $('#speak').onclick=startSpeak;
        $('#quiet').onclick=pill.onclick=()=>{
          quiet=!quiet;bar.hidden=quiet;pill.hidden=!quiet;
          if(quiet){active=false;say('播放静音 · 自动缩为右下角 QuietPill 释放整行触摸')}
          else say('已展开实时字幕浮条');
        };
        $('#sz').onchange=e=>{$('.cap-ln').style.setProperty('--fs',e.target.value+'px');say('适老化字号已切至 '+e.target.value+' sp')};
        drawRib();say('就绪 · 点击模拟说话与二遍纠错');""",
    )
