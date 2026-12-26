"""Independent isolated Web studies for Uiverse Galaxy representative controls."""


def register(add):
    add(
        'pushable-3d-button',
        '3D 立体按压按钮',
        '悬停观察顶面弹性预抬，按下体验 34 ms 瞬时下陷与 600 ms 柔缓回弹。可用空格键操作。',
        '隔离重写，移除原片段顶层裸标签 button 选择器污染，补全禁用压平态与 prefers-reduced-motion 降级。三段时长与贝塞尔参数取自 Buttons/cssbuttons-io_evil-monkey-41.html。',
        """
        <div class="stage">
          <div class="wrap">
            <button id="push" type="button" class="pushable" aria-describedby="push-hint">
              <span class="p-shadow" aria-hidden="true"></span>
              <span class="p-edge" aria-hidden="true"></span>
              <span class="p-front">立即提交</span>
            </button>
            <small id="push-hint">按住可停留于下陷态，松手 600 ms 回弹</small>
          </div>
        </div>
        <div class="tools">
          <button id="sim">模拟按压</button>
          <label>色相<select id="hue"><option value="345">原版绯红 345°</option><option value="215">钴蓝 215°</option><option value="152">翠绿 152°</option></select></label>
          <label><input type="checkbox" id="disable">禁用</label>
        </div>""",
        """
        .wrap{display:grid;place-items:center;gap:18px;text-align:center}
        .pushable{--h:345;position:relative;border:0;background:transparent;padding:0;cursor:pointer;outline-offset:4px;min-height:0;touch-action:manipulation;user-select:none;transition:filter 250ms}
        .pushable:hover:enabled{background:transparent;filter:brightness(110%)}
        .pushable:focus:not(:focus-visible){outline:none}
        .p-shadow,.p-edge{position:absolute;inset:0;border-radius:12px}
        .p-shadow{background:hsl(0deg 0% 0% / .25);will-change:transform;transform:translateY(2px);transition:transform 600ms cubic-bezier(.3,.7,.4,1)}
        .p-edge{background:linear-gradient(to left,hsl(calc(var(--h) - 5) 100% 16%) 0%,hsl(calc(var(--h) - 5) 100% 32%) 8%,hsl(calc(var(--h) - 5) 100% 32%) 92%,hsl(calc(var(--h) - 5) 100% 16%) 100%)}
        .p-front{display:block;position:relative;padding:12px 27px;border-radius:12px;font-size:1.1rem;font-weight:600;color:white;background:hsl(var(--h) 100% 47%);will-change:transform;transform:translateY(-4px);transition:transform 600ms cubic-bezier(.3,.7,.4,1)}
        .pushable:hover:enabled .p-front,.pushable.hover .p-front{transform:translateY(-6px);transition:transform 250ms cubic-bezier(.3,.7,.4,1.5)}
        .pushable:hover:enabled .p-shadow,.pushable.hover .p-shadow{transform:translateY(4px);transition:transform 250ms cubic-bezier(.3,.7,.4,1.5)}
        .pushable:active:enabled .p-front,.pushable.pressed .p-front{transform:translateY(-2px);transition:transform 34ms}
        .pushable:active:enabled .p-shadow,.pushable.pressed .p-shadow{transform:translateY(1px);transition:transform 34ms}
        .pushable:disabled{opacity:.45;cursor:default}.pushable:disabled .p-front{transform:translateY(-2px)}.pushable:disabled .p-shadow{transform:translateY(1px)}""",
        """
        const btn=$('#push');let count=0,timer;
        btn.onclick=()=>{if(btn.disabled)return;count++;say('已按压触发 · 共 '+count+' 次')};
        $('#sim').onclick=()=>{
          if(btn.disabled)return;clearTimeout(timer);
          btn.classList.add('hover');say('悬停预抬 · 250 ms 过冲');
          timer=setTimeout(()=>{
            btn.classList.remove('hover');btn.classList.add('pressed');say('按压下陷 · 34 ms');
            timer=setTimeout(()=>{btn.classList.remove('pressed');count++;say('松手回弹 · 600 ms · 共 '+count+' 次')},ms(180));
          },ms(260));
        };
        $('#hue').onchange=e=>{btn.style.setProperty('--h',e.target.value);say('已切换色相 '+e.target.value+'°')};
        $('#disable').onchange=e=>{btn.disabled=e.target.checked;btn.classList.remove('hover','pressed');say(btn.disabled?'已禁用 · 压平静止':'已启用 · 可操作')};
        say('静止态 · 顶面 -4px / 阴影 +2px');""",
    )

    add(
        'bubble-icon-toggle',
        '胶囊图标弹性切换开关',
        '点击或按空格切换开关，观察滑块 200 ms 过冲、拖尾短线与内部叉号/对勾互换。',
        '隔离重写自 Toggle-switches/Galahhad_modern-quail-75.html。修补原片段 display:none 导致的键盘不可达问题，改为视觉隐藏 + role="switch" + :focus-visible 轮廓，并保留原 46×24 几何与 0.2s 过冲曲线。',
        """
        <div class="stage">
          <div class="panel card row">
            <div><h3>自动同步</h3><small id="sub">已关闭 · 按空格或点击切换</small></div>
            <label class="u-switch">
              <input id="tog" type="checkbox" role="switch" aria-label="自动同步">
              <span class="u-slider" aria-hidden="true">
                <span class="u-circle">
                  <svg class="u-cross" viewBox="0 0 12 12" width="7" height="7"><path d="M2 2l8 8M10 2l-8 8"/></svg>
                  <svg class="u-check" viewBox="0 0 14 14" width="10" height="10"><path d="M2.5 7.5l3 3 6-6.5"/></svg>
                </span>
              </span>
            </label>
          </div>
        </div>
        <div class="tools">
          <button id="flip">切换状态</button>
          <label><input type="checkbox" id="zoom">2× 细节放大</label>
          <label><input type="checkbox" id="lock">禁用</label>
        </div>""",
        """
        .panel{gap:16px}
        .u-switch{--w:46px;--h:24px;--bg:#838383;--on:#00da50;--d:18px;--off:calc((var(--h) - var(--d))/2);--tr:200ms cubic-bezier(.27,.2,.25,1.51);position:relative;display:inline-flex;align-items:center;cursor:pointer;transform-origin:right center;transition:transform .2s}
        .u-switch.big{transform:scale(1.8);margin-left:28px}
        .u-switch input{position:absolute;width:1px;height:1px;margin:0;opacity:0;pointer-events:none}
        .u-slider{position:relative;width:var(--w);height:var(--h);border-radius:999px;background:var(--bg);display:flex;align-items:center;transition:background var(--tr)}
        .u-slider::before{content:"";position:absolute;width:calc(var(--d)/2);height:3.5px;border-radius:1px;background:white;left:calc(var(--off) + var(--d)/4);transition:left 200ms ease-in-out}
        .u-circle{position:absolute;left:var(--off);width:var(--d);height:var(--d);border-radius:50%;background:white;box-shadow:1px 1px 2px #92929273;display:grid;place-items:center;transition:left var(--tr),box-shadow var(--tr)}
        .u-circle svg{position:absolute;fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;transition:transform var(--tr)}
        .u-cross{stroke:var(--bg);transform:scale(1)}.u-check{stroke:var(--on);transform:scale(0)}
        .u-switch input:checked + .u-slider{background:var(--on)}
        .u-switch input:checked + .u-slider::before{left:calc(100% - var(--d)/2 - var(--d)/4 - var(--off))}
        .u-switch input:checked + .u-slider .u-circle{left:calc(100% - var(--d) - var(--off));box-shadow:-1px 1px 2px #a3a3a373}
        .u-switch input:checked + .u-slider .u-cross{transform:scale(0)}
        .u-switch input:checked + .u-slider .u-check{transform:scale(1)}
        .u-switch input:focus-visible + .u-slider{outline:3px solid var(--accent);outline-offset:3px}
        .u-switch:has(input:disabled){opacity:.4;cursor:default}""",
        """
        const tog=$('#tog'),sw=$('.u-switch');
        function sync(){
          const on=tog.checked;
          $('#sub').textContent=(on?'已开启':'已关闭')+(tog.disabled?' · 已禁用':' · 按空格或点击切换');
          say((on?'开启态（绿轨 + 对勾）':'关闭态（灰轨 + 叉号）')+(tog.disabled?' · 禁用':''));
        }
        tog.onchange=sync;
        $('#flip').onclick=()=>{if(tog.disabled)return;tog.checked=!tog.checked;tog.focus();sync()};
        $('#zoom').onchange=e=>sw.classList.toggle('big',e.target.checked);
        $('#lock').onchange=e=>{tog.disabled=e.target.checked;sync()};
        sync();""",
    )

    add(
        'wave-label-input',
        '波浪浮动标签输入框',
        '点击输入框或输入内容，观察字符按 50 ms 级联上浮与底部高亮线从中心向两侧展开。',
        '隔离重写自 Inputs/AbanoubMagdy1_afraid-yak-99.html。改用 placeholder=" " + :not(:placeholder-shown) 支持非必填字段，拆分字符设 aria-hidden 配完整无障碍标签，避免读屏逐字母拼读。',
        """
        <div class="stage">
          <div class="card field-box">
            <div class="wave-group">
              <input id="uname" type="text" class="w-input" placeholder=" " autocomplete="off">
              <span class="w-bar" aria-hidden="true"></span>
              <label for="uname" class="w-label">
                <span class="sr-only">Name 名称</span>
                <span aria-hidden="true" class="w-char" style="--i:0">N</span><span aria-hidden="true" class="w-char" style="--i:1">a</span><span aria-hidden="true" class="w-char" style="--i:2">m</span><span aria-hidden="true" class="w-char" style="--i:3">e</span>
              </label>
            </div>
            <small id="hint">空值失焦标签回落，有值失焦保持高位</small>
          </div>
        </div>
        <div class="tools">
          <button id="fill">填入示例值</button>
          <button id="clear">清空</button>
          <label><input type="checkbox" id="lock">禁用</label>
        </div>""",
        """
        .field-box{display:grid;place-items:center;gap:18px;padding-block:34px 24px}
        .sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
        .wave-group{position:relative;width:min(100%,240px)}
        .w-input{font-size:16px;padding:10px 10px 10px 5px;display:block;width:100%;border:none;border-bottom:1px solid #596076;background:transparent;border-radius:0;color:var(--ink)}
        .w-input:focus{outline:none}.w-input:focus-visible{box-shadow:0 2px 0 0 #818cf844}
        .w-label{color:#9aa3b5;font-size:18px;font-weight:400;position:absolute;pointer-events:none;left:5px;top:10px;display:flex}
        .w-char{transition:transform 200ms ease,font-size 200ms ease,color 200ms ease;transition-delay:calc(var(--i) * 50ms)}
        .w-input:focus ~ .w-label .w-char,.w-input:not(:placeholder-shown) ~ .w-label .w-char{transform:translateY(-20px);font-size:14px;color:#a5b4fc}
        .w-bar{position:relative;display:block;width:100%}
        .w-bar::before,.w-bar::after{content:"";height:2px;width:0;bottom:1px;position:absolute;background:#818cf8;transition:width 200ms ease}
        .w-bar::before{left:50%}.w-bar::after{right:50%}
        .w-input:focus ~ .w-bar::before,.w-input:focus ~ .w-bar::after{width:50%}
        .w-input:disabled{opacity:.45;cursor:default}""",
        """
        const input=$('#uname');
        function report(ev){
          const has=input.value.length>0,focused=document.activeElement===input;
          say((focused?'聚焦 · 底线双向展开':'失焦')+(has?' · 有值保持上浮（'+input.value+'）':' · 空值回落'));
        }
        input.onfocus=input.onblur=input.oninput=report;
        $('#fill').onclick=()=>{if(input.disabled)return;input.value='Uiverse';input.focus();report()};
        $('#clear').onclick=()=>{if(input.disabled)return;input.value='';input.blur();report()};
        $('#lock').onchange=e=>{input.disabled=e.target.checked;say(input.disabled?'输入框已禁用':'输入框已启用')};
        say('空值静止态 · 聚焦触发 50 ms 字符波浪');""",
    )

    add(
        'flip-3d-card',
        '双面 3D 翻转卡片',
        '悬停卡片、点击卡片或按下方按钮触发 800 ms 透视翻转，隐藏面自动禁用键盘焦点。',
        '隔离重写自 Cards/joe-watson-sbf_little-goat-24.html。保留 perspective:1000px、0.8s rotateY(180deg) 与 backface-visibility:hidden，补充点击/键盘翻转、背面 inert 焦点隔离与减动淡入淡出降级。',
        """
        <div class="stage">
          <div id="card" class="flip-card" data-flipped="false">
            <div class="flip-inner">
              <section class="face front" aria-label="正面">
                <span class="tag">FRONT</span>
                <h2>3D 翻转卡</h2>
                <p>1000px 透视 · Y 轴 180°</p>
                <button id="front-btn" class="action" type="button">翻转查看背面</button>
              </section>
              <section class="face back" aria-label="背面" inert>
                <span class="tag">BACK</span>
                <h2>背面详情</h2>
                <p>隐藏面已加 inert 避免 Tab 误落焦</p>
                <button id="back-btn" type="button">返回正面</button>
              </section>
            </div>
          </div>
        </div>
        <div class="tools">
          <button id="toggle" class="action">翻转卡片</button>
          <label><input type="checkbox" id="hover-en" checked>允许悬停翻转</label>
        </div>""",
        """
        .flip-card{width:min(100%,220px);aspect-ratio:190/254;perspective:1000px}
        .flip-inner{position:relative;width:100%;height:100%;transition:transform 800ms ease;transform-style:preserve-3d}
        .flip-card[data-flipped=true] .flip-inner,.flip-card.hoverable:hover .flip-inner{transform:rotateY(180deg)}
        .face{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:18px;text-align:center;border-radius:16px;border:1px solid #f0805c;box-shadow:0 8px 14px #0003;backface-visibility:hidden;-webkit-backface-visibility:hidden}
        .front{background:linear-gradient(120deg,#ffe4c4 60%,#fff0e0 88%,#ffd3c3 40%,#ff7f5099 48%);color:#a83b18}
        .back{background:linear-gradient(120deg,#ffae91 30%,#ff7f50 88%,#ffe4c4 40%,#ffb9a0 78%);color:white;transform:rotateY(180deg)}
        .back p{color:#fff3ee}.front p{color:#8a432b}
        @media(prefers-reduced-motion:reduce){
          .flip-inner{transform:none!important}
          .front,.back{transform:none!important}
          .flip-card[data-flipped=false] .back{opacity:0;pointer-events:none}
          .flip-card[data-flipped=true] .front{opacity:0;pointer-events:none}
          .flip-card[data-flipped=true] .back{opacity:1;pointer-events:auto}
        }""",
        """
        const card=$('#card'),front=$('.front'),back=$('.back');let flipped=false;
        function setFlip(next,focusBtn=false){
          flipped=next;card.dataset.flipped=String(flipped);
          front.inert=flipped;back.inert=!flipped;
          if(focusBtn)(flipped?$('#back-btn'):$('#front-btn')).focus();
          say(flipped?'背面 · rotateY(180deg) · 正面已 inert':'正面 · rotateY(0deg) · 背面已 inert');
        }
        $('#toggle').onclick=()=>setFlip(!flipped,false);
        $('#front-btn').onclick=()=>setFlip(true,true);
        $('#back-btn').onclick=()=>setFlip(false,true);
        $('#hover-en').onchange=e=>card.classList.toggle('hoverable',e.target.checked);
        card.classList.add('hoverable');
        say('正面 · 悬停或点击触发 800 ms 翻转');""",
    )

    add(
        'svg-ripple-checkbox',
        'SVG 描边涟漪复选框',
        '勾选观察 400 ms 路径描边与波纹扩散；取消勾选对比 200 ms 快速擦除。支持 Tab 与空格。',
        '隔离重写自 Checkboxes/Shoh2008_perfect-mouse-3.html。保留其 .visuallyhidden 键盘可达结构、400/200 ms 非对称描边与 #5F11E8 变量；将 :focus 细化为 :focus-visible 并允许切换安全波纹幅度。',
        """
        <div class="stage">
          <div class="card chk-wrap">
            <label class="u-chk">
              <input id="agree" type="checkbox" class="vh">
              <span class="u-box" aria-hidden="true">
                <svg viewBox="0 0 28 28"><path d="M4 14l8 7L24 7"/></svg>
              </span>
              <span>已阅读并同意开源许可边界</span>
            </label>
          </div>
        </div>
        <div class="tools">
          <button id="toggle">切换勾选</button>
          <label><input type="checkbox" id="safe">紧凑波纹（scale 8）</label>
          <label><input type="checkbox" id="lock">禁用</label>
        </div>""",
        """
        .chk-wrap{display:grid;place-items:center;padding-block:38px;overflow:visible}
        .u-chk{--pri:#8b5cf6;--pri20:rgb(139 92 246 / 28%);--pri10:rgb(139 92 246 / 22%);--t-base:400ms;--t-fast:200ms;--e-out:cubic-bezier(.11,.29,.18,.98);--rip:20;display:inline-flex;align-items:center;gap:12px;cursor:pointer;user-select:none;font-weight:550;color:var(--ink)}
        .u-chk.compact{--rip:8}
        .vh{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);border:0}
        .u-box{position:relative;width:24px;height:24px;border:1.5px solid var(--pri);border-radius:3px;display:grid;place-items:center;color:var(--pri);transition:box-shadow var(--t-base) var(--e-out)}
        .u-box::after{content:"";position:absolute;width:4px;height:4px;border-radius:50%;background:var(--pri10);opacity:0;transform:scale(0);pointer-events:none}
        .u-box svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
        .u-box path{stroke-dasharray:30px,31px;stroke-dashoffset:31px;transition:stroke-dashoffset var(--t-fast) ease-in}
        .vh:checked + .u-box path{stroke-dashoffset:0px;transition:stroke-dashoffset var(--t-base) var(--e-out)}
        .vh:checked + .u-box::after{animation:u-rip 1500ms var(--e-out)}
        .vh:focus-visible + .u-box{box-shadow:0 0 0 4px var(--pri20)}
        .u-chk:has(.vh:disabled){opacity:.4;cursor:default}
        @keyframes u-rip{from{transform:scale(0);opacity:1}to{transform:scale(var(--rip));opacity:0}}""",
        """
        const box=$('#agree'),wrap=$('.u-chk');
        function sync(){say(box.checked?'已勾选 · 400 ms 描边 + 1500 ms 波纹':'未勾选 · 200 ms 快速擦除')}
        box.onchange=sync;
        $('#toggle').onclick=()=>{if(box.disabled)return;box.checked=!box.checked;box.focus();sync()};
        $('#safe').onchange=e=>{wrap.classList.toggle('compact',e.target.checked);say(e.target.checked?'紧凑波纹 scale(8)':'原版波纹 scale(20)')};
        $('#lock').onchange=e=>{box.disabled=e.target.checked;say(box.disabled?'复选框已禁用':'复选框已启用')};
        say('未勾选 · 支持 Tab 焦点环与空格切换');""",
    )

    add(
        'elastic-popup-tooltip',
        '弹性弹出气泡提示',
        '悬停、聚焦或点击触发器，观察 300 ms 回拉过冲气泡弹出；按 Esc 可关闭。',
        '隔离重写自 Tooltips/elijahgummer_slimy-bobcat-84.html。保留 #22d3ee 主色与 cubic-bezier(0.68,-0.55,0.27,1.55) 弹性曲线；将触发器改为原生 button + aria-describedby + role="tooltip"，并用纯 transform/opacity 消除原版 top 布局重排。',
        """
        <div class="stage">
          <div id="host" class="tip-host">
            <button id="trig" type="button" aria-describedby="tip-body" aria-expanded="false">悬停或聚焦查看提示</button>
            <span id="tip-body" role="tooltip" class="tip-bubble">纯 CSS 回拉过冲 · 300 ms</span>
          </div>
        </div>
        <div class="tools">
          <button id="pin">切换固定展示</button>
        </div>""",
        """
        .tip-host{--bg:#22d3ee;position:relative;display:inline-flex;align-items:center;justify-content:center;padding-top:46px}
        #trig{background:var(--bg);color:#06313b;border:0;font-weight:650;padding:11px 22px;border-radius:10px}
        #trig:hover{filter:brightness(1.05)}
        .tip-bubble{position:absolute;bottom:calc(100% - 34px);left:50%;background:var(--bg);color:#06313b;font-size:13px;font-weight:600;padding:7px 14px;border-radius:6px;white-space:nowrap;box-shadow:0 8px 16px #0003;opacity:0;pointer-events:none;transform:translate(-50%,26px) scale(.86);transition:transform 300ms cubic-bezier(.68,-.55,.27,1.55),opacity 220ms ease}
        .tip-host:hover .tip-bubble,.tip-host:focus-within .tip-bubble,.tip-host.open .tip-bubble{opacity:1;pointer-events:auto;transform:translate(-50%,0) scale(1)}
        .tip-host.dismissed:hover .tip-bubble,.tip-host.dismissed:focus-within .tip-bubble{opacity:0;pointer-events:none;transform:translate(-50%,26px) scale(.86)}""",
        """
        const host=$('#host'),trig=$('#trig');let pinned=false;
        function setPin(on){
          pinned=on;host.classList.remove('dismissed');host.classList.toggle('open',on);
          trig.setAttribute('aria-expanded',String(on));
          say(on?'气泡弹出 · 300 ms cubic-bezier(0.68,-0.55,0.27,1.55)':'气泡隐藏 · 可悬停、聚焦或点击重开');
        }
        $('#pin').onclick=trig.onclick=()=>setPin(!pinned);
        host.onmouseenter=()=>{host.classList.remove('dismissed');if(!pinned)say('悬停弹出 · 回拉过冲')};
        host.onmouseleave=()=>{if(!pinned)say('悬停离开 · 弹回隐藏')};
        document.onkeydown=e=>{if(e.key==='Escape'){setPin(false);host.classList.add('dismissed');say('已按 Esc 隐藏提示')}};
        say('静止隐藏 · 悬停、聚焦或点击打开');""",
    )
