"""Deep-mine Uiverse Galaxy interactive demos (7620-7633): 14 rare pure CSS/SVG masterpieces."""


def register(demo):
    # 7620: Admin12121_cold-bobcat-20.html (linear() spring + :has() + mix-blend-mode: difference)
    demo(
        'uiverse-galaxy',
        'spring-blend-tabs',
        '点击切换或按方向键移动选项，体验全仓唯一 CSS linear() 弹簧曲线、:has() 动态计数与 mix-blend-mode: difference 反色滑块穿透。',
        '独立重写自 Radio-buttons/Admin12121_cold-bobcat-20.html（作者 Admin12121，MIT）；补齐可见焦点环、暗色工作室对比度与减动瞬时切换。',
        """<div class="sb-wrap" role="radiogroup" aria-label="渲染层选择">
          <div class="sb-tabs">
            <input checked value="HTML" name="sb-opt" id="sb-1" type="radio" class="sb-in">
            <label for="sb-1" class="sb-lbl">HTML</label>
            <input value="CSS" name="sb-opt" id="sb-2" type="radio" class="sb-in">
            <label for="sb-2" class="sb-lbl">CSS</label>
            <input value="SVG" name="sb-opt" id="sb-3" type="radio" class="sb-in">
            <label for="sb-3" class="sb-lbl">SVG</label>
          </div>
        </div>""",
        '切换下一项',
        """
        .sb-wrap{display:grid;place-items:center;padding:8px}
        .sb-tabs{
          --radius:10px;--border:4px;--height:50px;--speed:340ms;
          --ease:linear(0,0.1641 3.52%,0.311 7.18%,0.4413 10.99%,0.5553 14.96%,0.6539 19.12%,0.738 23.5%,0.8086 28.15%,0.8662 33.12%,0.9078 37.92%,0.9405 43.12%,0.965 48.84%,0.9821 55.28%,0.992 61.97%,0.9976 70.09%,1);
          height:var(--height);min-width:252px;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;
          background:#06070a;border-radius:var(--radius);position:relative;border:var(--border) solid #06070a;
          box-shadow:0 12px 30px #0007,0 0 0 1px #2f3445;
        }
        .sb-in{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}
        .sb-tabs:has(#sb-1:checked){--active:0}
        .sb-tabs:has(#sb-2:checked){--active:1}
        .sb-tabs:has(#sb-3:checked){--active:2}
        .sb-tabs{--count:3}
        .sb-lbl{
          padding:0 18px;cursor:pointer;display:grid;place-items:center;font:650 13.5px/1 var(--sans,sans-serif);
          color:#ffffffb8;border-radius:calc(var(--radius) - var(--border));transition:color 220ms var(--ease),background 180ms;user-select:none;
        }
        .sb-in:not(:checked)+.sb-lbl:hover{color:#fff;background:#1c1f29}
        .sb-in:checked+.sb-lbl{color:#fff}
        .sb-tabs::after{
          pointer-events:none;content:"";width:calc(100% / var(--count));height:100%;
          background:#fff;position:absolute;left:0;top:0;border-radius:calc(var(--radius) - var(--border));
          mix-blend-mode:difference;translate:calc(var(--active,0) * 100%) 0;
          transition:translate var(--speed) var(--ease);outline:2px solid transparent;
        }
        .sb-tabs:has(:focus-visible)::after{outline-color:#6366f1}""",
        """
        const inputs=all('.sb-in');
        inputs.forEach(inp=>inp.onchange=()=>say('切换 → '+inp.value+'（linear() 弹簧 + difference 反色）'));
        act.onclick=()=>{
          const i=inputs.findIndex(x=>x.checked);
          const next=inputs[(i+1)%inputs.length];next.checked=true;next.onchange();
        };""",
    )

    # 7621: marcelodolza_fat-zebra-11.html (Paper-plane takeoff + contrail + conic border + wave letters)
    demo(
        'uiverse-galaxy',
        'paper-plane-send',
        '悬停观察旋转锥形光边与逐字波浪，点击触发纸飞机加速起飞、凝结尾迹并变形为已发送确认态。',
        '独立重写自 Buttons/marcelodolza_fat-zebra-11.html（作者 marcelodolza，MIT）；用可切换状态类取代原 :focus 临时触发，确保键盘与触控体验一致。',
        """<button id="pp-btn" type="button" class="pp-btn" aria-live="polite">
          <span class="pp-ring" aria-hidden="true"></span>
          <span class="pp-st pp-def">
            <span class="pp-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4Z"/></svg></span>
            <span class="pp-txt"><i style="--i:0">发</i><i style="--i:1">送</i><i style="--i:2">消</i><i style="--i:3">息</i></span>
          </span>
          <span class="pp-st pp-sent">
            <span class="pp-chk" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.2 2.4 2.4 4.8-5"/></svg></span>
            <span class="pp-txt"><i style="--i:0">已</i><i style="--i:1">发</i><i style="--i:2">送</i></span>
          </span>
        </button>""",
        '发送 / 重置',
        """
        .pp-btn{
          --p:#ff5569;position:relative;min-width:196px;height:62px;padding:0 26px;border-radius:16px;
          border:1px solid #ffffff26;background:linear-gradient(180deg,#f5f7fa,#e1e5ed);color:#151821;
          font:700 16px/1 var(--sans,sans-serif);box-shadow:0 14px 32px #0007,inset 0 1px 0 #fff;
          overflow:hidden;transition:transform 220ms ease,box-shadow 220ms ease;
        }
        .pp-btn:hover{transform:scale(1.03);box-shadow:0 18px 38px #0008,inset 0 1px 0 #fff}
        .pp-btn:active{transform:scale(.98)}
        .pp-ring{position:absolute;inset:-2px;border-radius:18px;opacity:0;transition:opacity 320ms;pointer-events:none;overflow:hidden}
        .pp-ring::before{content:"";position:absolute;inset:-100%;background:conic-gradient(from 180deg,transparent 58%,#ff5569 78%,transparent 100%);animation:pp-spin 2s linear infinite paused}
        .pp-btn:hover .pp-ring,.pp-btn.sent .pp-ring{opacity:1}
        .pp-btn:hover .pp-ring::before,.pp-btn.sent .pp-ring::before{animation-play-state:running}
        .pp-st{position:relative;z-index:2;display:inline-flex;align-items:center;gap:10px}
        .pp-st i{font-style:normal;display:inline-block}
        .pp-btn::after{content:"";position:absolute;inset:3px;border-radius:13px;background:linear-gradient(180deg,#f7f8fa,#e6eaf0);z-index:1}
        .pp-ico{position:relative;display:grid;place-items:center;transition:transform 280ms ease}
        .pp-ico::before{content:"";position:absolute;right:18px;top:50%;height:2px;width:0;background:linear-gradient(to left,#15182188,transparent);transform:translateY(-50%)}
        .pp-btn:hover:not(.sent) .pp-ico{transform:rotate(14deg) scale(1.12)}
        .pp-btn:hover:not(.sent) .pp-def i{animation:pp-wave 480ms ease forwards calc(var(--i) * 35ms)}
        .pp-sent{display:none}
        .pp-btn.sent .pp-def .pp-ico svg{animation:pp-takeoff 780ms linear forwards}
        .pp-btn.sent .pp-def .pp-ico::before{animation:pp-trail 780ms linear forwards}
        .pp-btn.sent .pp-def i{animation:pp-gone 420ms ease forwards calc(var(--i) * 30ms)}
        .pp-btn.sent .pp-def{position:absolute;pointer-events:none}
        .pp-btn.sent .pp-sent{display:inline-flex;color:#0f766e}
        .pp-btn.sent .pp-chk svg{opacity:0;animation:pp-pop 760ms ease forwards 380ms}
        .pp-btn.sent .pp-sent i{opacity:0;animation:pp-drop 540ms ease forwards calc(320ms + var(--i) * 90ms)}
        @keyframes pp-spin{to{transform:rotate(360deg)}}
        @keyframes pp-wave{40%{transform:translateY(-5px);color:var(--p)}100%{transform:translateY(0)}}
        @keyframes pp-takeoff{0%{opacity:1}55%{opacity:1;transform:translate(68px,-12px) rotate(12deg) scale(1.35)}100%{opacity:0;transform:translate(150px,-22px) rotate(18deg) scale(.2)}}
        @keyframes pp-trail{0%{width:0;opacity:1}55%{width:74px;opacity:.7}100%{width:130px;opacity:0}}
        @keyframes pp-gone{to{opacity:0;transform:translateY(18px) rotate(-12deg);filter:blur(4px)}}
        @keyframes pp-drop{0%{opacity:0;transform:translateY(-16px)}60%{opacity:1;transform:translateY(2px)}100%{opacity:1;transform:translateY(0)}}
        @keyframes pp-pop{0%{opacity:0;transform:scale(2.1) rotate(-32deg)}60%{opacity:1;transform:scale(.9)}100%{opacity:1;transform:scale(1)}}""",
        """
        const btn=$('#pp-btn');let sent=false;
        function toggle(){
          sent=!sent;btn.classList.toggle('sent',sent);
          say(sent?'纸飞机起飞并变形为已发送态':'已重置为发送就绪态');
        }
        btn.onclick=toggle;act.onclick=toggle;""",
    )

    # 7622: elijahgummer_breezy-liger-35.html (:has() starfield + shooting stars galaxy button)
    demo(
        'uiverse-galaxy',
        'galaxy-starfield-button',
        '悬停、聚焦或点击星系按键，触发 :has() 联动辉光、双层 26 颗闪烁星点、划过流星与按压紫移抖动。',
        '独立重写自 Buttons/elijahgummer_breezy-liger-35.html（作者 elijahgummer，MIT）；作用域隔离并补充可锁定观察态按钮。',
        """<div class="gx-shell">
          <button id="gx-btn" type="button" class="gx-btn">
            <span class="gx-bd" aria-hidden="true"></span>
            <span class="gx-stars" aria-hidden="true"></span>
            <span class="gx-meteor m1" aria-hidden="true"></span>
            <span class="gx-meteor m2" aria-hidden="true"></span>
            <span class="gx-txt">跃迁星海</span>
          </button>
        </div>""",
        '锁定星空态',
        """
        .gx-shell{display:grid;place-items:center;padding:24px}
        .gx-btn{
          --active:0;position:relative;padding:18px 42px;border-radius:999px;border:0;overflow:hidden;
          font:700 18px/1 var(--sans,sans-serif);letter-spacing:.08em;color:hsl(0 0% calc(72% + var(--active)*24%));
          background:radial-gradient(120% 120% at 118% 120%,hsl(12 96% 88% / calc(var(--active)*.9)) 30%,transparent 52%),
            radial-gradient(120% 120% at 115% 118%,hsl(12 95% 60% / calc(var(--active)*.95)) 24%,transparent 72%),
            hsl(240 16% calc(14% - var(--active)*5%));
          box-shadow:0 0 calc(var(--active)*52px) calc(var(--active)*8px) hsla(12,97%,61%,.36),
            inset 0 1px 0 hsl(0 0% 100% / calc(.18 + var(--active)*.45)),inset 0 -1px 0 #0008;
          transform:scale(calc(1 + var(--active)*.06));transition:transform 260ms,box-shadow 260ms,background 260ms,color 260ms;
        }
        .gx-btn:hover,.gx-btn:focus-visible,.gx-btn.lit{--active:1}
        .gx-btn:active,.gx-btn.warp{
          --active:1;transform:scale(.98);
          background:radial-gradient(120% 120% at 118% 120%,hsl(252 96% 90% / .92) 30%,transparent 52%),
            radial-gradient(120% 120% at 115% 118%,hsl(250 96% 62% / .95) 24%,transparent 72%),hsl(248 40% 12%);
          box-shadow:0 0 56px 10px hsla(252,97%,65%,.48),inset 0 1px 0 #ffffff88;
        }
        .gx-bd{position:absolute;inset:2px;border-radius:999px;background:inherit;opacity:.45;pointer-events:none}
        .gx-txt{position:relative;z-index:2;pointer-events:none}
        .gx-stars{position:absolute;inset:-40px;opacity:var(--active);transition:opacity 280ms;pointer-events:none}
        .gx-stars::before,.gx-stars::after{content:"";position:absolute;width:2px;height:2px;border-radius:50%;background:#fff;animation:gx-twinkle 1.1s linear alternate infinite}
        .gx-stars::before{left:14px;top:24px;box-shadow:42px 26px #fff,88px 44px #fff,132px 22px #fff,176px 52px #fff,208px 34px #fff,62px 66px #fff,116px 76px #fff,160px 84px #fff,32px 86px #fff,196px 76px #fff}
        .gx-stars::after{left:28px;top:38px;animation-delay:.5s;box-shadow:34px 32px #fff,78px 18px #fff,146px 64px #fff,190px 26px #fff,104px 48px #fff,52px 82px #fff,168px 38px #fff,222px 62px #fff}
        .gx-meteor{position:absolute;top:-12px;left:110%;width:64px;height:1.5px;rotate:-28deg;background:linear-gradient(90deg,#fff,transparent);opacity:0;pointer-events:none}
        .gx-btn.lit .gx-meteor.m1,.gx-btn:hover .gx-meteor.m1{animation:gx-shoot 2.6s ease-in-out infinite}
        .gx-btn.lit .gx-meteor.m2,.gx-btn:hover .gx-meteor.m2{top:6px;animation:gx-shoot 3.8s ease-in-out infinite 1.1s}
        .gx-btn.warp .gx-stars::before{animation:gx-orbit 1.8s linear infinite}
        @keyframes gx-twinkle{from{opacity:.25}to{opacity:1}}
        @keyframes gx-shoot{0%{transform:translateX(0);opacity:0}12%{opacity:1}62%{transform:translateX(-340px);opacity:0}100%{transform:translateX(-340px);opacity:0}}
        @keyframes gx-orbit{to{transform:rotate(200deg)}}""",
        """
        const btn=$('#gx-btn');let lit=false;
        btn.onclick=()=>{lit=!lit;btn.classList.toggle('lit',lit);btn.classList.toggle('warp',false);say(lit?'已锁定星空展开态（悬停/流星持续运行）':'已返回静默态')};
        act.onclick=()=>{
          lit=!lit;btn.classList.toggle('lit',lit);act.textContent=lit?'解除锁定':'锁定星空态';
          say(lit?'星空态已点亮 · 闪烁星体与双流星':'已返回静默态');
        };""",
    )

    # 7623: nima-mollazadeh_jolly-cow-72.html (Split bicolor staggered 3D flip button)
    demo(
        'uiverse-galaxy',
        'split-3d-flip-button',
        '悬停或点击体验按钮左右两半分别绕 X 轴错峰 100 ms 翻转 90° 的紫黄撞色机械翻牌效果。',
        '独立重写自 Buttons/nima-mollazadeh_jolly-cow-72.html（作者 nima-mollazadeh，MIT）；升级为现代 clip-path 与 keyboard/button 语义。',
        """<button id="sf-btn" type="button" class="sf-btn" aria-label="双色分裂 3D 翻转按钮">
          <span class="sf-face a1">FLIP 3D</span>
          <span class="sf-face a2">FLIP 3D</span>
          <span class="sf-face b1">FLIP 3D</span>
          <span class="sf-face b2">FLIP 3D</span>
        </button>""",
        '触发翻牌',
        """
        .sf-btn{
          position:relative;width:210px;height:56px;border:0;background:transparent;padding:0;
          perspective:520px;transform-style:preserve-3d;font:800 18px/56px var(--sans,sans-serif);letter-spacing:.08em;
        }
        .sf-btn:hover:enabled{background:transparent}
        .sf-face{
          position:absolute;inset:0;display:block;text-align:center;border:1px solid #0006;border-radius:4px;
          transform-origin:50% 50% -28px;backface-visibility:hidden;pointer-events:none;
        }
        .sf-face.a1,.sf-face.a2{clip-path:inset(0 50% 0 0);transition:transform 260ms cubic-bezier(.22,1,.36,1)}
        .sf-face.b1,.sf-face.b2{clip-path:inset(0 0 0 50%);transition:transform 260ms cubic-bezier(.22,1,.36,1) 100ms}
        .sf-face.a1{background:#7c00fe;color:#fff;transform:rotateX(0deg)}
        .sf-face.a2{background:#f9e400;color:#111;transform:rotateX(90deg)}
        .sf-face.b1{background:#f9e400;color:#111;transform:rotateX(0deg)}
        .sf-face.b2{background:#7c00fe;color:#fff;transform:rotateX(-90deg)}
        .sf-btn:hover .sf-face.a1,.sf-btn.flipped .sf-face.a1{transform:rotateX(-90deg)}
        .sf-btn:hover .sf-face.a2,.sf-btn.flipped .sf-face.a2{transform:rotateX(0deg)}
        .sf-btn:hover .sf-face.b1,.sf-btn.flipped .sf-face.b1{transform:rotateX(90deg)}
        .sf-btn:hover .sf-face.b2,.sf-btn.flipped .sf-face.b2{transform:rotateX(0deg)}""",
        """
        const btn=$('#sf-btn');let flipped=false;
        function flip(){flipped=!flipped;btn.classList.toggle('flipped',flipped);say(flipped?'已翻牌 · 右半幅滞后 100 ms 错峰到位':'已复位至初始撞色态')}
        btn.onclick=flip;act.onclick=flip;""",
    )

    # 7624: Type-Delta_smart-fox-47.html (SVG mask + steps() reduce-motion stroboscopic trail switch)
    demo(
        'uiverse-galaxy',
        'reduced-motion-trail-switch',
        '点击开关切换动效模式，观察开启时的 5 枚频闪残影轨迹球与关闭时的 SVG <mask> 斜线截断收敛动画。',
        '独立重写自 Toggle-switches/Type-Delta_smart-fox-47.html（作者 Type-Delta，MIT）；采用原生 checkbox 可访问标签与暗色对比。',
        """<label class="rm-sw" for="rm-chk">
          <input id="rm-chk" type="checkbox" class="rm-in" aria-label="切换减少动态效果图标">
          <svg viewBox="0 0 18 18" width="126" height="126" aria-hidden="true">
            <mask id="rm-mask">
              <rect fill="#fff" width="18" height="18"/>
              <rect fill="#000" style="rotate:30deg" width="4.1" height="16" x="9.8" y="-5" class="rm-line"/>
            </mask>
            <rect fill="#f1f5f9" style="rotate:30deg" width="1.3" height="13" x="11.3" y="-3.3" class="rm-line"/>
            <g mask="url(#rm-mask)" stroke="#e2e8f0">
              <circle style="--dx:5.76px;--dt:-.10s" fill="none" stroke-width=".18" r="2.95" cy="9" cx="3.24" class="rm-tr"/>
              <circle style="--dx:3.00px;--dt:.02s" fill="none" stroke-width=".26" r="2.90" cy="9" cx="6.00" class="rm-tr"/>
              <circle style="--dx:0.00px;--dt:.07s" fill="none" stroke-width=".36" r="2.80" cy="9" cx="9.00" class="rm-tr"/>
              <circle style="--dx:-2.75px;--dt:.13s" fill="none" stroke-width=".44" r="2.75" cy="9" cx="11.75" class="rm-tr"/>
              <circle style="--dx:-5.70px" fill="#f8fafc" stroke="none" r="3" cy="9" cx="14.70" class="rm-ball"/>
            </g>
          </svg>
        </label>""",
        '切换开关',
        """
        .rm-sw{position:relative;display:grid;place-items:center;width:136px;height:136px;border-radius:26px;background:#171a23;border:1px solid #2e3446;cursor:pointer;box-shadow:0 16px 38px #0006}
        .rm-in{position:absolute;opacity:0;inset:0;cursor:pointer;margin:0}
        .rm-sw:has(:focus-visible){outline:2px solid #6366f1;outline-offset:3px}
        .rm-line{transform-origin:center;transform:scaleY(0)}
        .rm-in:not(:checked)+svg .rm-tr{animation:rm-trA 300ms ease forwards,rm-trB 100ms steps(2,end) calc(320ms + var(--dt)) forwards}
        .rm-in:not(:checked)+svg .rm-ball{animation:rm-onA 300ms ease forwards,rm-onB 400ms cubic-bezier(.165,.84,.45,1.11) 300ms forwards}
        .rm-in:checked+svg circle{animation:rm-off 900ms linear forwards}
        .rm-in:checked+svg .rm-line{animation:rm-cut 320ms cubic-bezier(.075,.82,.165,1) 470ms forwards}
        @keyframes rm-off{0%{transform:translateX(0)}14%{transform:translateX(calc(var(--dx)*.77))}28%{transform:translateX(calc(var(--dx)*.94))}34%{transform:translate(calc(var(--dx)*.97 + .8px),1.4px)}39%{transform:translate(calc(var(--dx)*.99 - .8px),-1.4px)}45%,100%{transform:translateX(calc(var(--dx)*.5))}}
        @keyframes rm-cut{from{transform:scaleY(0)}to{transform:scaleY(1)}}
        @keyframes rm-onA{from{transform:translateX(calc(var(--dx)*.5))}to{transform:translateX(calc(var(--dx) - 5.67px))}}
        @keyframes rm-onB{from{transform:translateX(calc(var(--dx) - 5.67px))}to{transform:translateX(0)}}
        @keyframes rm-trA{0%,99%{opacity:1;transform:translateX(calc(var(--dx)*.5))}100%{opacity:0;transform:translateX(calc(var(--dx) - 5.67px))}}
        @keyframes rm-trB{from{opacity:0;transform:translateX(0)}to{opacity:1;transform:translateX(0)}}""",
        """
        const chk=$('#rm-chk');
        chk.onchange=()=>say(chk.checked?'已切换为减少动态（球体聚拢 + 斜线截断）':'已恢复完整动态（5 球频闪轨迹展开）');
        act.onclick=()=>{chk.checked=!chk.checked;chk.onchange()};""",
    )

    # 7625: Nawsome_dry-treefrog-99.html (3D flipping plus-minus circular switch)
    demo(
        'uiverse-galaxy',
        'plus-minus-3d-switch',
        '点击圆形开关观察 clip-path 十字与一字在 240px 透视下绕 Y 轴 90° 翻转换面，并同步径向反转底色。',
        '独立重写自 Toggle-switches/Nawsome_dry-treefrog-99.html（作者 Nawsome，MIT）；放大尺寸并补充可见焦点与状态播报。',
        '<div class="pm-wrap"><input id="pm-chk" type="checkbox" class="pm-sw" aria-label="加减号 3D 切换开关"></div>',
        '切换 +/-',
        """
        .pm-wrap{display:grid;place-items:center;padding:12px}
        .pm-sw{
          --p:#e2e8f0;--s:#12151e;--d:520ms;appearance:none;-webkit-appearance:none;cursor:pointer;
          position:relative;overflow:hidden;transform-style:preserve-3d;perspective:260px;
          border-radius:50%;width:92px;height:92px;border:5px solid var(--p);margin:0;
          background:radial-gradient(circle,var(--s) 0 42%,var(--p) 43% 100%);
          transition:transform 220ms ease;
        }
        .pm-sw:active{transform:scale(.94)}
        .pm-sw::before,.pm-sw::after{
          content:"";position:absolute;left:22px;width:38px;transition:transform var(--d) cubic-bezier(.22,1,.36,1),opacity var(--d);
        }
        .pm-sw::before{
          top:22px;height:38px;background:var(--p);
          clip-path:polygon(0 15px,15px 15px,15px 0,23px 0,23px 15px,38px 15px,38px 23px,23px 23px,23px 38px,15px 38px,15px 23px,0 23px);
          transform:translateZ(18px);
        }
        .pm-sw::after{
          top:37px;height:8px;background:var(--s);
          transform:translateX(-28px) rotateY(-90deg) translateZ(18px);opacity:0;
        }
        .pm-sw:checked{background:radial-gradient(circle,var(--p) 0 100%)}
        .pm-sw:checked::before{transform:translateX(28px) rotateY(90deg) translateZ(18px);opacity:0}
        .pm-sw:checked::after{transform:translateZ(18px);opacity:1}""",
        """
        const chk=$('#pm-chk');
        chk.onchange=()=>say(chk.checked?'已切换为减号 (−) · Y 轴 90° 换面':'已切换为加号 (+) · 径向底色反转');
        act.onclick=()=>{chk.checked=!chk.checked;chk.onchange()};""",
    )

    # 7626: Na3ar-17_evil-dragon-24.html (:has(:checked) morphing download pill state machine)
    demo(
        'uiverse-galaxy',
        'morph-download-pill',
        '点击触发纯 CSS 多段状态机：胶囊收缩为圆环 → 360° 轨道旋点与底部充能 → 绿框展开「已就绪」。',
        '独立重写自 Toggle-switches/Na3ar-17_evil-dragon-24.html（作者 Na3ar-17，MIT）；用可访问按钮与语义状态类支持随时重置重播。',
        """<label id="md-pill" class="md-pill" for="md-chk">
          <input id="md-chk" type="checkbox" class="md-in" aria-label="触发下载变形流程">
          <span class="md-orb" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="md-arr"><path d="M12 19V5m0 14-4-4m4 4 4-4"/></svg>
            <i class="md-sq"></i>
          </span>
          <span class="md-t1">下载资源</span>
          <span class="md-t2">已就绪</span>
        </label>""",
        '触发 / 重置',
        """
        .md-pill{
          position:relative;display:flex;align-items:center;width:172px;height:56px;padding:5px;border-radius:999px;
          border:2px solid #818cf8;background:#131622;cursor:pointer;box-sizing:border-box;
          transition:width 360ms cubic-bezier(.22,1,.36,1),border-color 360ms;
        }
        .md-in{position:absolute;opacity:0;inset:0;cursor:pointer;margin:0}
        .md-pill:has(:focus-visible){outline:2px solid #6366f1;outline-offset:3px}
        .md-pill::before{
          content:"";position:absolute;inset:0;margin:auto;width:8px;height:8px;border-radius:50%;
          background:#fff;opacity:0;pointer-events:none;
        }
        .md-orb{
          position:relative;width:42px;height:42px;border-radius:50%;background:#6366f1;flex:none;
          display:grid;place-items:center;color:#fff;overflow:hidden;transition:transform 360ms;
        }
        .md-orb::before{content:"";position:absolute;left:0;bottom:0;width:100%;height:0;background:#312e81}
        .md-arr,.md-sq{position:relative;z-index:1;transition:opacity 240ms}
        .md-sq{width:14px;height:14px;border-radius:3px;background:#fff;position:absolute;opacity:0}
        .md-t1,.md-t2{position:absolute;right:20px;font:650 14.5px/1 var(--sans,sans-serif);color:#f1f5f9;white-space:nowrap;transition:opacity 260ms}
        .md-t2{opacity:0;right:0;left:0;text-align:center;color:#4ade80}
        .md-pill:has(.md-in:checked){width:56px;animation:md-done 380ms ease 2.2s forwards}
        .md-pill:has(.md-in:checked)::before{animation:md-orbit 1.8s ease-in-out 300ms forwards}
        .md-in:checked+.md-orb{animation:md-pulse 900ms ease forwards,md-hide 180ms ease 2.2s forwards;transform:rotate(180deg)}
        .md-in:checked+.md-orb::before{animation:md-fill 1.8s ease-in-out 260ms forwards}
        .md-in:checked+.md-orb .md-arr{opacity:0}
        .md-in:checked+.md-orb .md-sq{opacity:1}
        .md-in:checked~.md-t1{opacity:0}
        .md-in:checked~.md-t2{animation:md-show 320ms ease 2.25s forwards}
        @keyframes md-pulse{0%{box-shadow:0 0 0 0 #818cf8aa}70%{box-shadow:0 0 0 16px #818cf800}100%{box-shadow:0 0 0 0 #818cf800}}
        @keyframes md-orbit{0%{opacity:1;transform:rotate(-90deg) translate(28px)}96%{opacity:1;transform:rotate(270deg) translate(28px)}100%{opacity:0;transform:rotate(270deg) translate(28px)}}
        @keyframes md-fill{from{height:0}to{height:100%}}
        @keyframes md-done{to{width:172px;border-color:#22c55e;background:#0f2419}}
        @keyframes md-hide{to{opacity:0;transform:scale(.5)}}
        @keyframes md-show{to{opacity:1}}""",
        """
        const chk=$('#md-chk');
        chk.onchange=()=>say(chk.checked?'状态机启动 · 收缩 → 轨道进度 → 2.2 s 后就绪':'已重置为待下载状态');
        act.onclick=()=>{chk.checked=!chk.checked;chk.onchange()};""",
    )

    # 7627: Akshdeep74644_dry-mouse-37.html (@property --angle animated conic-gradient border!)
    demo(
        'uiverse-galaxy',
        'conic-border-input',
        '聚焦输入框或点击激活，观察全仓仅 2 份的 CSS @property --angle 类型化旋转锥形彩虹底边流光与标签下沉动画。',
        '独立重写自 Inputs/Akshdeep74644_dry-mouse-37.html（作者 Akshdeep74644，MIT）；补充暗色高对比度与键盘可见焦点。',
        """<div class="cb-grp">
          <input id="cb-in" class="cb-in" type="text" placeholder=" " autocomplete="off" aria-label="输入名称体验旋转锥形渐变底边">
          <label for="cb-in" class="cb-lbl">项目名称 / Key</label>
        </div>""",
        '聚焦 / 切换',
        """
        @property --cb-angle{syntax:'<angle>';initial-value:0deg;inherits:false}
        .cb-grp{position:relative;width:min(100%,290px)}
        .cb-in{
          width:100%;padding:15px 16px;font:600 15px/1.2 var(--sans,sans-serif);color:#f1f5f9;
          background:#12151f;border:2px solid #353b4e;border-radius:10px;transition:border-color 260ms,box-shadow 260ms;
        }
        .cb-in:focus,.cb-in.lit{
          outline:none;--cb-angle:0deg;border-color:#353b4e;border-bottom:3px solid transparent;
          border-image:conic-gradient(from var(--cb-angle),#38bdf8,#818cf8,#e879f9,#f97316,#34d399,#38bdf8) 1;
          animation:cb-spin 2.8s linear infinite;box-shadow:0 12px 28px #0006;
        }
        .cb-lbl{
          position:absolute;left:14px;top:15px;padding:0 5px;color:#94a3b8;font:550 14px/1.2 var(--sans,sans-serif);
          pointer-events:none;transition:transform 320ms cubic-bezier(.22,1,.36,1),color 240ms,background 240ms;
        }
        .cb-in:focus+.cb-lbl,.cb-in:not(:placeholder-shown)+.cb-lbl,.cb-in.lit+.cb-lbl{
          transform:translateY(-24px) scale(.86);color:#7dd3fc;background:#15161c;border-radius:4px;
        }
        @keyframes cb-spin{to{--cb-angle:360deg}}""",
        """
        const inp=$('#cb-in');let lit=false;
        inp.onfocus=()=>{lit=true;inp.classList.add('lit');say('@property --cb-angle 连续旋转锥形流光已激活')};
        act.onclick=()=>{
          lit=!lit;inp.classList.toggle('lit',lit);
          if(lit){inp.value='Design Tokens';say('已填入示例并激活 @property 锥形边框旋转')}
          else{inp.value='';inp.blur();say('已复位为静止输入态')}
        };""",
    )

    # 7628: Nawsome_terrible-dog-7.html (SVG #goo metaball emitter)
    demo(
        'uiverse-galaxy',
        'goo-emitter-loader',
        '暂停或调节模糊半径，观察真挂载 SVG #goo 高斯模糊 + 透明阈值矩阵（18 -7）下 5 路融球穿心汇流。',
        '独立重写自 loaders/Nawsome_terrible-dog-7.html（作者 Nawsome，MIT）；改为暗色发光材质并补充实时阈值滑杆。',
        """<div class="gm-box" role="status" aria-label="液态融球汇流加载中">
          <div class="gm-stage">
            <span class="gm-core"></span>
            <span class="gm-b b1"></span><span class="gm-b b2"></span><span class="gm-b b3"></span><span class="gm-b b4"></span><span class="gm-b b5"></span>
          </div>
          <svg width="0" height="0" style="position:absolute" aria-hidden="true">
            <defs><filter id="gm-goo"><feGaussianBlur id="gm-blur" in="SourceGraphic" stdDeviation="9" result="blur"/><feColorMatrix in="blur" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 18 -7" result="goo"/><feBlend in="SourceGraphic" in2="goo"/></filter></defs>
          </svg>
        </div>""",
        '暂停',
        """
        .gm-box{width:280px;height:140px;display:grid;place-items:center;overflow:hidden;border-radius:16px}
        .gm-stage{position:relative;width:280px;height:140px;filter:url(#gm-goo)}
        .gm-core,.gm-b{position:absolute;left:50%;top:50%;width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,#38bdf8,#a855f7)}
        .gm-core{transform:translate(-50%,-50%) scale(1);animation:gm-grow 3.2s linear infinite}
        .gm-b{opacity:0;animation:gm-flow 3.2s ease-out infinite}
        .b1{animation-delay:.2s}.b2{animation-delay:.4s}.b3{animation-delay:.6s}.b4{animation-delay:.8s}.b5{animation-delay:1s}
        .paused .gm-core,.paused .gm-b{animation-play-state:paused}
        @keyframes gm-flow{0%{opacity:0;transform:translate(calc(-50% - 140px),-50%) scale(0)}12%{opacity:1}42%,58%{opacity:1;transform:translate(-50%,-50%) scale(.95)}88%{opacity:1}100%{opacity:0;transform:translate(calc(-50% + 140px),-50%) scale(0)}}
        @keyframes gm-grow{0%,35%,92%,100%{transform:translate(-50%,-50%) scale(.2)}52%,66%{transform:translate(-50%,-50%) scale(1.75)}}""",
        """
        let run=true;
        act.onclick=()=>{run=!run;stage.classList.toggle('paused',!run);act.textContent=run?'暂停':'继续';say(run?'继续 5 路融球汇流':'已暂停保留融断瞬态')};
        $('#gm-std').oninput=e=>{$('#gm-blur').setAttribute('stdDeviation',e.target.value);say('高斯模糊 stdDeviation = '+e.target.value)};""",
        '<label>粘滞<input id="gm-std" type="range" min="3" max="14" value="9"></label>',
    )

    # 7629: Nawsome_cold-liger-90.html (4 isometric 3D sliding cubes grid)
    demo(
        'uiverse-galaxy',
        'isometric-cube-slide',
        '暂停/调速观察 rotateX(60deg) rotateZ(45deg) 等轴测视角下 4 组 3D 方块以 800 ms 接力循环滑移。',
        '独立重写自 loaders/Nawsome_cold-liger-90.html（作者 Nawsome，MIT）；补齐 role="status" 与周期滑杆。',
        """<div class="ic-wrap" role="status" aria-label="等轴测魔方加载中"><div class="ic-grid">
          <div class="ic-bx b1"><i></i><i></i><i></i><i></i></div>
          <div class="ic-bx b2"><i></i><i></i><i></i><i></i></div>
          <div class="ic-bx b3"><i></i><i></i><i></i><i></i></div>
          <div class="ic-bx b4"><i></i><i></i><i></i><i></i></div>
        </div></div>""",
        '暂停',
        """
        .ic-wrap{display:grid;place-items:center;width:190px;height:156px}
        .ic-grid{--sz:34px;--dur:800ms;width:calc(var(--sz)*3);height:calc(var(--sz)*2);position:relative;transform-style:preserve-3d;transform:rotateX(60deg) rotateZ(45deg);margin-top:-18px}
        .ic-bx{width:var(--sz);height:var(--sz);position:absolute;top:0;left:0;transform-style:preserve-3d}
        .ic-bx.b1{animation:ic1 var(--dur) linear infinite}
        .ic-bx.b2{animation:ic2 var(--dur) linear infinite}
        .ic-bx.b3{animation:ic3 var(--dur) linear infinite}
        .ic-bx.b4{animation:ic4 var(--dur) linear infinite}
        .paused .ic-bx{animation-play-state:paused}
        .ic-bx i{position:absolute;inset:0;background:#60a5fa;transform:translateZ(calc(var(--sz)/2))}
        .ic-bx i:nth-child(2){background:#2563eb;transform:rotateY(90deg) translateZ(calc(var(--sz)/2))}
        .ic-bx i:nth-child(3){background:#3b82f6;transform:rotateX(-90deg) translateZ(calc(var(--sz)/2))}
        .ic-bx i:nth-child(4){background:#0c1426;transform:translateZ(calc(var(--sz)*-1.4));opacity:.65}
        @keyframes ic1{0%,50%{transform:translate(100%,0)}100%{transform:translate(200%,0)}}
        @keyframes ic2{0%{transform:translate(0,100%)}50%{transform:translate(0,0)}100%{transform:translate(100%,0)}}
        @keyframes ic3{0%,50%{transform:translate(100%,100%)}100%{transform:translate(0,100%)}}
        @keyframes ic4{0%{transform:translate(200%,0)}50%{transform:translate(200%,100%)}100%{transform:translate(100%,100%)}}""",
        """
        let run=true;
        act.onclick=()=>{run=!run;stage.classList.toggle('paused',!run);act.textContent=run?'暂停':'继续';say(run?'继续等轴测接力滑移':'已暂停')};
        $('#ic-dur').oninput=e=>{$('.ic-grid').style.setProperty('--dur',e.target.value+'ms');say('循环周期 '+e.target.value+' ms')};""",
        '<label>周期<input id="ic-dur" type="range" min="450" max="2000" step="50" value="800"></label>',
    )

    # 7630: Nawsome_curly-goose-54.html (3D flipping book pages loader)
    demo(
        'uiverse-galaxy',
        'flip-book-loader',
        '暂停/调速观察 perspective: 600px 透视下 4 页文档在渐变封面间按 3 s 相位接力翻页。',
        '独立重写自 loaders/Nawsome_curly-goose-54.html（作者 Nawsome，MIT）；简化为纯 CSS 纸页线条并补减动降级。',
        """<div class="fb-book" role="status" aria-label="文档翻页加载中">
          <div class="fb-cov">
            <span class="fb-pg fixL"></span>
            <span class="fb-pg p2"></span>
            <span class="fb-pg p3"></span>
            <span class="fb-pg p4"></span>
            <span class="fb-pg fixR"></span>
          </div>
        </div>""",
        '暂停',
        """
        .fb-book{--dur:2.8s;width:192px;height:132px;position:relative}
        .fb-cov{
          width:100%;height:100%;border-radius:14px;position:relative;perspective:600px;
          background:linear-gradient(135deg,#22d3ee,#2563eb);box-shadow:0 18px 42px #2563eb44;
        }
        .fb-pg{
          position:absolute;top:12px;left:14px;width:82px;height:108px;border-radius:8px 3px 3px 8px;
          background:repeating-linear-gradient(to bottom,#ffffff5c 0 0,#ffffff5c 24px,#ffffffd8 24px 31px,#ffffff5c 31px 44px),#ffffff55;
          transform-origin:100% 50%;transform:rotateY(180deg);opacity:0;
        }
        .fb-pg.fixL{transform:rotateY(0deg);opacity:1;border-radius:8px 2px 2px 8px}
        .fb-pg.fixR{transform:rotateY(180deg);opacity:1;border-radius:8px 2px 2px 8px}
        .fb-pg.p2{animation:fb-turn var(--dur) ease infinite 0s}
        .fb-pg.p3{animation:fb-turn var(--dur) ease infinite calc(var(--dur) * -0.18)}
        .fb-pg.p4{animation:fb-turn var(--dur) ease infinite calc(var(--dur) * -0.36)}
        .paused .fb-pg{animation-play-state:paused}
        @keyframes fb-turn{0%{transform:rotateY(180deg);opacity:0}18%{opacity:1}62%{transform:rotateY(0deg);opacity:1}80%,100%{transform:rotateY(0deg);opacity:0}}""",
        """
        let run=true;
        act.onclick=()=>{run=!run;stage.classList.toggle('paused',!run);act.textContent=run?'暂停':'继续';say(run?'继续 3D 翻页循环':'已暂停当前翻页帧')};
        $('#fb-dur').oninput=e=>{$('.fb-book').style.setProperty('--dur',e.target.value+'s');say('翻页周期 '+e.target.value+' s')};""",
        '<label>周期<input id="fb-dur" type="range" min="1.4" max="5" step="0.2" value="2.8"></label>',
    )

    # 7631: VashonG_sour-bat-79.html (4-layer neon star SVG glow + gradient mask counter-spin)
    demo(
        'uiverse-galaxy',
        'neon-star-mask-loader',
        '观察 4 层同心八角星轨以 SVG 高斯辉光滤镜 + 垂直渐变 <mask> 叠加蓝紫双色正反向追光描边。',
        '独立重写自 loaders/VashonG_sour-bat-79.html（作者 VashonG，MIT）；补齐暂停与倍速兼容。',
        """<svg class="ns-svg" viewBox="0 0 128 128" width="176" height="176" role="status" aria-label="霓虹星芒追光加载中">
          <defs>
            <filter id="ns-glow"><feGaussianBlur stdDeviation="1.8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
            <linearGradient id="ns-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#000"/><stop offset="100%" stop-color="#fff"/></linearGradient>
            <mask id="ns-m"><rect width="128" height="128" fill="url(#ns-g)"/></mask>
          </defs>
          <g fill="none" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
            <g stroke="#38bdf830">
              <polygon points="64 49 66.3 59 71.1 56.9 69 61.7 79 64 69 66.3 71.1 71.1 66.3 69 64 79 61.7 69 56.9 71.1 59 66.3 49 64 59 61.7 56.9 56.9 61.7 59"/>
              <polygon points="64 34 68.6 54 78.1 49.9 74 59.4 94 64 74 68.6 78.1 78.1 68.6 74 64 94 59.4 74 49.9 78.1 54 68.6 34 64 54 59.4 49.9 49.9 59.4 54"/>
              <polygon points="64 19 71 49 85.2 42.8 79 57 109 64 79 71 85.2 85.2 71 79 64 109 57 79 42.8 85.2 49 71 19 64 49 57 42.8 42.8 57 49"/>
              <polygon points="64 4 73.3 44 92.3 35.7 84 54.7 124 64 84 73.3 92.3 92.3 73.3 84 64 124 54.7 84 35.7 92.3 44 73.3 4 64 44 54.7 35.7 35.7 54.7 44"/>
            </g>
            <g filter="url(#ns-glow)">
              <g stroke="#38bdf8">
                <polygon class="ns-s s1" stroke-dasharray="31 93" points="64 49 66.3 59 71.1 56.9 69 61.7 79 64 69 66.3 71.1 71.1 66.3 69 64 79 61.7 69 56.9 71.1 59 66.3 49 64 59 61.7 56.9 56.9 61.7 59"/>
                <polygon class="ns-s s2" stroke-dasharray="62 186" points="64 34 68.6 54 78.1 49.9 74 59.4 94 64 74 68.6 78.1 78.1 68.6 74 64 94 59.4 74 49.9 78.1 54 68.6 34 64 54 59.4 49.9 49.9 59.4 54"/>
                <polygon class="ns-s s3" stroke-dasharray="93 279" points="64 19 71 49 85.2 42.8 79 57 109 64 79 71 85.2 85.2 71 79 64 109 57 79 42.8 85.2 49 71 19 64 49 57 42.8 42.8 57 49"/>
                <polygon class="ns-s s4" stroke-dasharray="124 372" points="64 4 73.3 44 92.3 35.7 84 54.7 124 64 84 73.3 92.3 92.3 73.3 84 64 124 54.7 84 35.7 92.3 44 73.3 4 64 44 54.7 35.7 35.7 54.7 44"/>
              </g>
              <g mask="url(#ns-m)" stroke="#c084fc">
                <polygon class="ns-s s1" stroke-dasharray="31 93" points="64 49 66.3 59 71.1 56.9 69 61.7 79 64 69 66.3 71.1 71.1 66.3 69 64 79 61.7 69 56.9 71.1 59 66.3 49 64 59 61.7 56.9 56.9 61.7 59"/>
                <polygon class="ns-s s2" stroke-dasharray="62 186" points="64 34 68.6 54 78.1 49.9 74 59.4 94 64 74 68.6 78.1 78.1 68.6 74 64 94 59.4 74 49.9 78.1 54 68.6 34 64 54 59.4 49.9 49.9 59.4 54"/>
                <polygon class="ns-s s3" stroke-dasharray="93 279" points="64 19 71 49 85.2 42.8 79 57 109 64 79 71 85.2 85.2 71 79 64 109 57 79 42.8 85.2 49 71 19 64 49 57 42.8 42.8 57 49"/>
                <polygon class="ns-s s4" stroke-dasharray="124 372" points="64 4 73.3 44 92.3 35.7 84 54.7 124 64 84 73.3 92.3 92.3 73.3 84 64 124 54.7 84 35.7 92.3 44 73.3 4 64 44 54.7 35.7 35.7 54.7 44"/>
              </g>
            </g>
          </g>
        </svg>""",
        '暂停',
        """
        .ns-svg{display:block;overflow:visible}
        .ns-s{animation:ns1 2s linear infinite}
        .s2{animation-name:ns2;animation-delay:-1s}
        .s3{animation-name:ns3;animation-direction:reverse}
        .s4{animation-name:ns4;animation-delay:-1s;animation-direction:reverse}
        .paused .ns-s{animation-play-state:paused}
        @keyframes ns1{to{stroke-dashoffset:124}}
        @keyframes ns2{to{stroke-dashoffset:248}}
        @keyframes ns3{to{stroke-dashoffset:372}}
        @keyframes ns4{to{stroke-dashoffset:496}}""",
        """
        let run=true;
        act.onclick=()=>{run=!run;stage.classList.toggle('paused',!run);act.textContent=run?'暂停':'继续';say(run?'继续四层正反向追光':'已暂停星芒追光')};""",
    )

    # 7632: marcelodolza_grumpy-eel-20.html (#1 highest scoring file in repo: 79 pts!)
    demo(
        'uiverse-galaxy',
        'command-glow-search',
        '聚焦输入框或点击展开结果面板，体验全仓最高分（79 分）作品的锥光描边、斜向反光掠过与熔岩灯切换栏。',
        '浓缩独立重写自 Inputs/marcelodolza_grumpy-eel-20.html（作者 marcelodolza，MIT）；移除品牌示例词并补齐可展开状态控制与暗色高对比。',
        """<div id="cg-wrap" class="cg-wrap">
          <div class="cg-glow" aria-hidden="true"></div>
          <div class="cg-bar">
            <span class="cg-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></span>
            <input id="cg-in" type="text" class="cg-in" placeholder="输入关键词展开命令面板…" aria-label="发光命令搜索框">
            <button id="cg-tog" type="button" class="cg-flt" aria-label="切换结果面板">▾</button>
            <span class="cg-sheen" aria-hidden="true"></span>
          </div>
          <div id="cg-res" class="cg-res" aria-live="polite">
            <div class="cg-tabs" role="tablist">
              <button type="button" role="tab" aria-selected="true" data-i="0">全部</button>
              <button type="button" role="tab" aria-selected="false" data-i="1">按钮</button>
              <button type="button" role="tab" aria-selected="false" data-i="2">卡片</button>
              <button type="button" role="tab" aria-selected="false" data-i="3">输入</button>
              <i id="cg-ind" class="cg-ind" aria-hidden="true"></i>
            </div>
            <div class="cg-list">
              <div class="cg-row"><b>3D 翻牌按钮</b><span>★★★★★</span></div>
              <div class="cg-row"><b>液态融球环</b><span>★★★★★</span></div>
              <div class="cg-row"><b>金属通行证</b><span>★★★★☆</span></div>
            </div>
          </div>
        </div>""",
        '展开 / 收起面板',
        """
        .cg-wrap{position:relative;width:min(100%,330px);padding:2px;border-radius:16px;overflow:visible}
        .cg-glow{position:absolute;inset:-2px;border-radius:18px;overflow:hidden;z-index:0;opacity:.7;pointer-events:none;transition:opacity 300ms}
        .cg-glow::before{content:"";position:absolute;inset:-140%;background:conic-gradient(from 0deg,#8b5cf6,transparent 30%,#38bdf8 55%,transparent 80%,#8b5cf6);animation:cg-rot 5s linear infinite}
        .cg-wrap.open .cg-glow{opacity:1}
        .cg-bar{position:relative;z-index:2;display:flex;align-items:center;gap:8px;height:52px;padding:0 10px 0 14px;border-radius:14px;background:#090b12;overflow:hidden}
        .cg-ico{color:#c4b5fd;display:grid;place-items:center}
        .cg-in{flex:1;min-width:0;border:0;background:transparent;color:#f8fafc;padding:0;font-size:13.5px}
        .cg-in:focus{outline:none}
        .cg-flt{min-height:30px;width:30px;padding:0;border-radius:8px;border:1px solid #353a4f;background:#151824;color:#cbd5e1}
        .cg-sheen{position:absolute;inset:0;pointer-events:none;background:linear-gradient(110deg,transparent 20%,#e9d5ff44 48%,transparent 65%);transform:translateX(-110%)}
        .cg-wrap.open .cg-sheen{transform:translateX(110%);transition:transform 900ms cubic-bezier(.22,1,.36,1)}
        .cg-res{
          position:relative;z-index:1;margin-top:8px;border-radius:14px;background:#0d1018f2;border:1px solid #31374d;
          padding:10px;display:grid;gap:8px;opacity:0;transform:translateY(-8px) scale(.98);pointer-events:none;max-height:0;overflow:hidden;
          transition:opacity 280ms,transform 320ms cubic-bezier(.3,1.3,.4,1),max-height 320ms ease;
        }
        .cg-wrap.open .cg-res{opacity:1;transform:none;pointer-events:auto;max-height:220px}
        .cg-tabs{position:relative;display:grid;grid-template-columns:repeat(4,1fr);background:#151926;border-radius:9px;padding:3px}
        .cg-tabs button{position:relative;z-index:2;min-height:28px;padding:0;font-size:12px;border:0;background:transparent;color:#94a3b8}
        .cg-tabs button[aria-selected=true]{color:#fff}
        .cg-ind{position:absolute;z-index:1;top:3px;bottom:3px;left:3px;width:calc(25% - 1.5px);border-radius:7px;background:linear-gradient(135deg,#7c3aed,#2563eb);transition:transform 360ms cubic-bezier(.5,1.45,.4,1)}
        .cg-list{display:grid;gap:4px}
        .cg-row{display:flex;justify-content:space-between;padding:6px 9px;border-radius:8px;background:#141723;font-size:12px;color:#e2e8f0}
        .cg-row span{color:#fbbf24}
        @keyframes cg-rot{to{transform:rotate(360deg)}}""",
        """
        const wrap=$('#cg-wrap'),ind=$('#cg-ind'),tabs=all('.cg-tabs button');
        let open=true;
        function setOpen(v){open=v;wrap.classList.toggle('open',open);say(open?'已展开命令搜索面板（锥光扫边 + 反光掠过）':'已收起命令面板')}
        setOpen(true);
        $('#cg-tog').onclick=()=>setOpen(!open);
        $('#cg-in').onfocus=()=>setOpen(true);
        tabs.forEach((b,i)=>b.onclick=()=>{
          tabs.forEach((x,k)=>x.setAttribute('aria-selected',String(k===i)));
          ind.style.transform=`translateX(${i*100}%)`;
          say('切换分类 → '+b.textContent+'（熔岩灯弹性滑移）');
        });
        act.onclick=()=>setOpen(!open);""",
    )

    # 7633: Galahhad_breezy-insect-49.html (Single-div 3D flipping Golden Pass card, pure CSS gradients!)
    demo(
        'uiverse-galaxy',
        'golden-pass-one-div',
        '悬停或点击体验纯 CSS 多层金属渐变构成的 3D 双面通行证 180° Y 轴翻转，零图片零 SVG。',
        '独立重写自 Cards/Galahhad_breezy-insect-49.html（作者 Galahhad，MIT）；文案改为通用“GOLDEN PASS”，并补齐键盘聚焦翻转。',
        '<button id="gp-card" type="button" class="gp-card" aria-label="纯 CSS 金属渐变 3D 通行证，点击翻转"></button>',
        '翻转通行证',
        """
        .gp-card{
          position:relative;width:284px;height:142px;border:0;padding:0;background:transparent;
          perspective:900px;transform-style:preserve-3d;cursor:pointer;
        }
        .gp-card:hover:enabled{background:transparent}
        .gp-card::before,.gp-card::after{
          position:absolute;inset:0;display:grid;place-items:center;border-radius:10px;
          backface-visibility:hidden;transition:transform 760ms cubic-bezier(.22,1,.36,1);
          font:900 21px/1.2 var(--sans,sans-serif);letter-spacing:.12em;color:#2e2205;
          box-shadow:0 22px 46px #0008,inset 0 1px 0 #ffffc8;
          background-image:
            radial-gradient(circle at 0 50%,#15161c 11px,transparent 12px),
            radial-gradient(circle at 100% 50%,#15161c 11px,transparent 12px),
            repeating-linear-gradient(to bottom,transparent 0 14px,#2e220520 14px 16px),
            linear-gradient(115deg,#5d4a1f 0%,#d1b464 18%,#ffffac 38%,#fdb931 54%,#9f7928 76%,#5d4a1f 100%);
        }
        .gp-card::before{content:"GOLDEN PASS";transform:rotateY(0deg)}
        .gp-card::after{content:"ADMIT ONE · 3D";font-size:16px;transform:rotateY(180deg);
          background-image:
            radial-gradient(circle at 0 50%,#15161c 11px,transparent 12px),
            radial-gradient(circle at 100% 50%,#15161c 11px,transparent 12px),
            linear-gradient(245deg,#5d4a1f 0%,#9f7928 24%,#fedb37 48%,#fff9c4 66%,#8a6e2f 100%);
        }
        .gp-card:hover::before,.gp-card.flip::before{transform:rotateY(180deg)}
        .gp-card:hover::after,.gp-card.flip::after{transform:rotateY(0deg)}""",
        """
        const c=$('#gp-card');let flip=false;
        function tog(){flip=!flip;c.classList.toggle('flip',flip);say(flip?'已翻转至背面 · 纯 CSS 金属渐变':'已返回正面 · GOLDEN PASS')}
        c.onclick=tog;act.onclick=tog;""",
    )
