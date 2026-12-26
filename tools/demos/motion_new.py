"""Standalone animation studies for Uiverse Galaxy, UI Moments, Ghost Downloader 3, and CyIME."""


def register(demo):
    # 1. Uiverse Galaxy (1 standalone animation; 6 share component demos)
    demo(
        'uiverse-galaxy',
        'dual-block-chase-loader',
        '暂停或继续 2.4 s 双色块对角追逐循环，观察每象限 600 ms 末端的过冲弹停。',
        '保留 loaders/satyamchaudharydev_afraid-horse-51.html 的 30 px 尺寸、#005bba/#fed500 配色、2.4 s 周期与 cubic-bezier(0,0,0.24,1.21)；补全 role="status" 与减动暂停。',
        '<div id="spin" class="u-spin" role="status" aria-label="加载中"></div>',
        '暂停',
        """
        .u-spin{--sz:30px;position:relative;width:100px;height:100px}
        .u-spin::before,.u-spin::after{content:"";position:absolute;width:var(--sz);height:var(--sz);border-radius:4px}
        .u-spin::before{top:50%;left:50%;background:#005bba;animation:u-up 2.4s cubic-bezier(0,0,.24,1.21) infinite}
        .u-spin::after{top:calc(50% - var(--sz));left:calc(50% - var(--sz));background:#fed500;animation:u-dn 2.4s cubic-bezier(0,0,.24,1.21) infinite}
        .paused .u-spin::before,.paused .u-spin::after{animation-play-state:paused}
        @keyframes u-dn{0%,100%{transform:none}25%{transform:translateX(100%)}50%{transform:translateX(100%) translateY(100%)}75%{transform:translateY(100%)}}
        @keyframes u-up{0%,100%{transform:none}25%{transform:translateX(-100%)}50%{transform:translateX(-100%) translateY(-100%)}75%{transform:translateY(-100%)}}""",
        """
        let running=true;
        act.onclick=()=>{running=!running;stage.classList.toggle('paused',!running);act.textContent=running?'暂停':'继续';say(running?'继续播放 · 2.4 s 循环':'已暂停')};
        say(motion.matches?'减少动态 · 静态显示':'2.4 s 双块对角追逐中');""",
    )

    # 2. UI Moments (4 standalone animations; 4 share component demos)
    demo(
        'ui-moments',
        'jelly-directional-stretch',
        '在画板内朝任意方向拖动方块并松手，观察定向拉伸（0.6× 正交压窄）、18 px 二维橡皮筋与阻尼弹簧回弹；方向键可轻推。',
        '精确复现 gallery/originals/visual.html 的 rotate(θ) scale(1+s,1-0.6s) rotate(-θ) 分解、stretch 上限 0.18、rubberBand(18) 与 exp(-15t)cos/sin(13t) 二维解析弹簧。',
        '<div id="jpad" class="jpad" tabindex="0" aria-label="果冻画板（方向键可轻推）"><div id="jcube" class="jcube"><div id="jsurf" class="jsurf"></div></div></div>',
        '施加轻推冲击',
        """
        .jpad{position:relative;width:min(100%,240px);height:160px;border-radius:18px;background:#1d1f28;border:1px solid var(--line);display:grid;place-items:center;touch-action:none;user-select:none;cursor:grab}
        .jcube{width:62px;height:62px;will-change:transform}
        .jsurf{width:100%;height:100%;border-radius:18px;background:radial-gradient(circle at 30% 25%,#ffffff,#c9ced9);box-shadow:0 10px 26px #0007}""",
        """
        const pad=$('#jpad'),cube=$('#jcube'),surf=$('#jsurf');
        let x=0,y=0,job=0,sx=0,sy=0,ox=0,oy=0,dragging=false,vx=0,vy=0,lt=0;
        const rb=(v,lo,hi)=>v<lo?lo-18*(1-1/(1+(lo-v)*.35/18)):v>hi?hi+18*(1-1/(1+(v-hi)*.35/18)):v;
        function paint(nx,ny){
          x=nx;y=ny;
          const st=motion.matches?0:Math.min(.18,Math.hypot(x,y)/280),ang=Math.atan2(y,x);
          cube.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${dragging?.96:1})`;
          surf.style.transform=st?`rotate(${ang}rad) scale(${(1+st).toFixed(3)},${(1-st*.6).toFixed(3)}) rotate(${-ang}rad)`:'none';
        }
        function springHome(ivx=0,ivy=0){
          cancelAnimationFrame(job);if(motion.matches){paint(0,0);return}
          const x0=x,y0=y,t0=performance.now();
          const bx=(clamp(ivx,-1100,1100)+15*x0)/13,by=(clamp(ivy,-1100,1100)+15*y0)/13;
          function tick(now){
            const t=(now-t0)/1000;if(t>=.48||motion.matches){paint(0,0);job=0;return}
            const e=Math.exp(-15*t),c=Math.cos(13*t),s=Math.sin(13*t);
            paint(e*(x0*c+bx*s),e*(y0*c+by*s));job=requestAnimationFrame(tick);
          }
          job=requestAnimationFrame(tick);
        }
        drag(pad,e=>{cancelAnimationFrame(job);dragging=true;sx=e.clientX;sy=e.clientY;ox=x;oy=y;vx=vy=0;lt=performance.now();paint(x,y)},
          e=>{const now=performance.now(),dt=Math.max(.008,(now-lt)/1000);const nx=rb(ox+e.clientX-sx,-65,65),ny=rb(oy+e.clientY-sy,-38,38);vx=(nx-x)/dt;vy=(ny-y)/dt;lt=now;paint(nx,ny);say(`拉伸 ${(Math.min(.18,Math.hypot(nx,ny)/280)*100).toFixed(1)}%`)},
          ()=>{dragging=false;springHome(vx*.35,vy*.35);say('松手携 0.35× 速度二维阻尼回弹')});
        function nudge(dx,dy){if(dragging)return;paint(dx*14,dy*14);springHome(dx*300,dy*300);say('方向冲击 · 定向拉伸回弹')}
        let dir=0;act.onclick=()=>{const dirs=[[1,0],[0,-1],[-1,0],[0,1]];nudge(...dirs[dir++%4])};
        pad.onkeydown=e=>{const m={ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(m){e.preventDefault();nudge(...m)}};""",
    )

    demo(
        'ui-moments',
        'swipe-velocity-confirm',
        '向右拖动滑块过 88% 或快速甩过 32%（>450 px/s）提交确认，最后 12 px 呈平方根磁吸；中途取消携 0.4× 速度弹回。',
        '精确复现 gallery/originals/gestures.html 的 220×52 轨道、12 px 平方根磁吸、88% 位置 / 450 px/s 速度双判定与解析阻尼弹簧。',
        '<div id="swp" class="swp"><span id="sfill" class="swp-fill"></span><span class="swp-txt">右滑确认付款 › › ›</span><button id="sknob" class="swp-knob" type="button" aria-label="右滑确认">→</button></div>',
        '演示滑动确认',
        """
        .swp{position:relative;width:min(100%,240px);height:52px;border-radius:26px;background:#262833;border:1px solid #393d4d;overflow:hidden;user-select:none;display:flex;align-items:center;justify-content:center}
        .swp-fill{position:absolute;inset:0;background:#f4f4f6;transform-origin:left;transform:scaleX(.23);opacity:.12}
        .swp-txt{font-size:13px;font-weight:600;color:#b2b8c7;padding-left:28px;pointer-events:none;transition:opacity 180ms}
        .swp.done .swp-txt{opacity:0}
        .swp-knob{position:absolute;left:4px;top:4px;width:44px;height:44px;min-height:0;padding:0;border:0;border-radius:50%;background:#f4f4f6;color:#111318;font-size:18px;cursor:grab;touch-action:none}
        .swp.done .swp-fill{opacity:1;transform:scaleX(1)!important}""",
        """
        const wrap=$('#swp'),knob=$('#sknob'),fill=$('#sfill');
        const maxX=()=>Math.max(120,wrap.clientWidth-52);
        let x=0,done=false,job=0,sx=0,vx=0,lt=0;
        const rb=(v,hi)=>v<0?-20*(1-1/(1+(-v)*.35/20)):v>hi?hi+20*(1-1/(1+(v-hi)*.35/20)):v;
        function paint(nx){
          x=nx;const ext=maxX(),p=clamp(x/ext,0,1);
          knob.style.transform=`translateX(${x.toFixed(1)}px)`;
          fill.style.transform=`scaleX(${(.23+.77*p).toFixed(3)})`;
          $('.swp-txt').style.opacity=done?0:String(Math.max(0,1-p*1.4));
        }
        function springTo(dest,iv=0){
          cancelAnimationFrame(job);if(motion.matches){paint(dest);return}
          const x0=x,t0=performance.now(),d=x0-dest,b=(clamp(iv,-1100,1100)+15*d)/13;
          function tick(now){
            const t=(now-t0)/1000;if(t>=.48||motion.matches){paint(dest);job=0;return}
            const e=Math.exp(-15*t);paint(dest+e*(d*Math.cos(13*t)+b*Math.sin(13*t)));
            job=requestAnimationFrame(tick);
          }
          job=requestAnimationFrame(tick);
        }
        function commit(){
          done=true;wrap.classList.add('done');knob.textContent='✓';springTo(maxX(),0);
          if(!motion.matches)knob.animate([{scale:'.96'},{scale:'1.06'},{scale:'1'}],{duration:260,easing:'cubic-bezier(.2,.9,.34,1.16)'});
          say('确认成功 · 1600 ms 后自动复位供重测');
          setTimeout(()=>{done=false;wrap.classList.remove('done');knob.textContent='→';springTo(0,0);say('已复位 · 可再次拖拽')},ms(1600));
        }
        drag(knob,e=>{if(done)return;cancelAnimationFrame(job);sx=e.clientX-x;vx=0;lt=performance.now()},
          e=>{if(done)return;const ext=maxX(),snap=ext-12,raw=e.clientX-sx;const m=raw>snap&&raw<ext?snap+Math.sqrt((raw-snap)/12)*12:raw;const nx=rb(m,ext);const now=performance.now(),dt=Math.max(.008,(now-lt)/1000);vx=(nx-x)/dt;lt=now;paint(nx);say(raw>snap?'末端 12 px 平方根磁吸':'进度 '+Math.round(clamp(nx/ext,0,1)*100)+'%')},
          (_,cancel)=>{if(done)return;const ext=maxX();if(!cancel&&(x>=ext*.88||(x>ext*.32&&vx>450&&x+vx*.12>=ext)))commit();else{springTo(0,vx*.4);say('未达阈值 · 携 0.4× 速度弹回起点')}});
        knob.onclick=e=>{if(e.detail===0&&!done)commit()};
        act.onclick=()=>{if(done)return;if(motion.matches){commit();return}const ext=maxX(),t0=performance.now();cancelAnimationFrame(job);const go=now=>{const t=clamp((now-t0)/360,0,1);paint(t*ext);if(t<1)job=requestAnimationFrame(go);else commit()};job=requestAnimationFrame(go)};""",
    )

    demo(
        'ui-moments',
        'like-burst-feedback',
        '点击爱心观察 520 ms 心形弹跳、冲击环、8 粒奇偶半径火花与 380 ms 无重叠滚数；再次点击对比克制的 240 ms 取消态。',
        '精确复现 gallery/originals/actions.html（like-burst）的四轨联动参数：520/240 ms、延迟 60 ms 的 34/42 px 8 火花与同速同曲线无重叠计数组。',
        '<div class="lk-wrap"><button id="lk" class="lk-btn" type="button" aria-pressed="false" aria-label="点赞"><i id="ring" class="lk-ring"></i><span id="spks" class="lk-spks"></span><svg id="hrt" viewBox="0 0 24 24" width="24" height="24"><path d="M12 20.5s-7-4.5-9-8.8C1.5 8.5 3.6 5 7 5c2 0 3.6 1.1 5 2.9C13.4 6.1 15 5 17 5c3.4 0 5.5 3.5 4 6.7-2 4.3-9 8.8-9 8.8Z"/></svg></button><div id="cnt" class="lk-cnt" aria-live="polite"><span>128</span></div></div>',
        '切换点赞',
        """
        .lk-wrap{display:inline-flex;align-items:center;gap:14px}
        .lk-btn{position:relative;width:54px;height:54px;min-height:0;padding:0;border-radius:50%;overflow:visible}
        #hrt{fill:none;stroke:var(--ink);stroke-width:2;transition:fill 250ms}
        .lk-btn[aria-pressed=true] #hrt{fill:var(--ink)}
        .lk-ring{position:absolute;inset:0;border-radius:50%;border:2px solid var(--ink);opacity:0;pointer-events:none}
        .lk-spks{position:absolute;inset:0;pointer-events:none}
        .lk-spks i{position:absolute;left:50%;top:50%;border-radius:50%;background:var(--ink);opacity:0}
        .lk-cnt{display:grid;height:24px;overflow:hidden;font:650 18px/24px var(--font,sans-serif);font-variant-numeric:tabular-nums}
        .lk-cnt span{grid-area:1/1}""",
        """
        const btn=$('#lk'),hrt=$('#hrt'),ring=$('#ring'),cnt=$('#cnt'),spks=[];
        for(let i=0;i<8;i++){const d=document.createElement('i');const sz=i%2?4:6;d.style.width=d.style.height=sz+'px';d.style.margin=(-sz/2)+'px 0 0 '+(-sz/2)+'px';$('#spks').append(d);spks.push(d)}
        let liked=false,total=128;
        function flip(){
          const dir=liked?-1:1;liked=!liked;total+=dir;btn.setAttribute('aria-pressed',String(liked));
          const old=cnt.firstElementChild,fresh=document.createElement('span');fresh.textContent=String(total);
          if(motion.matches){cnt.replaceChildren(fresh);say(liked?'已点赞 · '+total:'已取消 · '+total);return}
          cnt.replaceChildren(old,fresh);
          const roll={duration:380,easing:'cubic-bezier(.2,.9,.3,1.12)'};
          old.animate([{transform:'translateY(0)',opacity:1},{transform:`translateY(${-dir*100}%)`,opacity:.2}],roll).onfinish=()=>old.remove();
          fresh.animate([{transform:`translateY(${dir*100}%)`,opacity:.2},{transform:'translateY(0)',opacity:1}],roll);
          hrt.animate(liked?[{scale:'1'},{scale:'.7'},{scale:'1.28'},{scale:'.95'},{scale:'1'}]:[{scale:'1'},{scale:'.82'},{scale:'1'}],{duration:liked?520:240,easing:'ease-out'});
          if(liked){
            ring.animate([{scale:'.4',opacity:.9},{scale:'1.55',opacity:0}],{duration:520,easing:'cubic-bezier(.2,.7,.3,1)'});
            spks.forEach((s,i)=>{
              const a=i/8*Math.PI*2+.2,r=i%2?34:42;
              s.animate([{transform:'translate(0,0) scale(1)',opacity:1},{transform:`translate(${(Math.cos(a)*r).toFixed(1)}px,${(Math.sin(a)*r).toFixed(1)}px) scale(0)`,opacity:0}],{duration:560,delay:60,easing:'cubic-bezier(.15,.75,.3,1)'});
            });
          }
          say(liked?'已点赞 · 四轨爆发 + 无重叠滚数（'+total+'）':'已取消 · 克制 240 ms 回弹（'+total+'）');
        }
        btn.onclick=act.onclick=flip;""",
    )

    demo(
        'ui-moments',
        'paper-fold-loader',
        '暂停/继续或调节周期与尺寸，观察三张折页在 3D 透视内负相位依次掀起并 72% 轻微回摆。',
        '精确复现 gallery/loaders/originals.mjs（paper-fold）的 86 px、2.4 s、perspective 1.7×、20/37/67% 浓淡与 -0.065/-0.13 负相位延迟。',
        '<div id="pf" class="pf" role="status" aria-label="加载中"><span class="leaf l1"></span><span class="leaf l2"></span><span class="leaf l3"></span></div>',
        '暂停',
        """
        .pf{--size:86px;--color:#e06c55;--period:2.4s;position:relative;width:var(--size);height:var(--size);perspective:calc(var(--size)*1.7);transform-style:preserve-3d}
        .leaf{position:absolute;left:22%;top:18%;width:55%;height:65%;border-radius:5px;transform-origin:8% 88%;background:color-mix(in srgb,var(--color) var(--ink),transparent);animation:pf-open var(--period) cubic-bezier(.58,.03,.24,.99) var(--delay) infinite}
        .l1{--shift:14%;--delay:-30ms;--ink:20%}
        .l2{--shift:0%;--delay:calc(var(--period)*-.065);--ink:37%}
        .l3{--shift:-14%;--delay:calc(var(--period)*-.13);--ink:67%}
        .paused .leaf{animation-play-state:paused}
        @keyframes pf-open{0%,15%,90%,100%{transform:translate(18%,var(--shift)) rotateZ(-38deg) rotateY(0deg)}49%{transform:translate(22%,calc(var(--shift)*1.55 - 12%)) rotateZ(-52deg) rotateY(-68deg)}72%{transform:translate(18%,var(--shift)) rotateZ(-38deg) rotateY(8deg)}}""",
        """
        const pf=$('#pf');let running=true;
        act.onclick=()=>{running=!running;stage.classList.toggle('paused',!running);act.textContent=running?'暂停':'继续';say(running?'继续播放 · 3D 折页':'已暂停当前帧')};
        $('#spd').oninput=e=>{pf.style.setProperty('--period',e.target.value+'s');say('周期 '+e.target.value+' s')};
        say(motion.matches?'减少动态 · 静态折页':'2.4 s 负相位 3D 折页循环中');""",
        '<label>周期<input id="spd" type="range" min="0.8" max="4.0" step="0.2" value="2.4" aria-label="周期秒数"></label>',
    )

    # 3. Ghost Downloader 3 (3 standalone animations; 3 share component demos)
    demo(
        'ghost-downloader-3',
        'install-button-spinner',
        '点击切换“空闲 → 不确定双相伸缩旋转环（2000 ms）→ 确定进度扇弧 → 空闲”，观察按钮锁宽且内置 6 px 停止方块。',
        '精确复现 app/view/components/install_button.py 的 2000 ms 双相弧公式（450*t / 180*t 与 450+630*(t-1) / 180*(2-t)）及 16 px 直径、6 px 停止块几何。',
        '<section class="sample row"><div><small>托管组件运行时</small><h3>FFmpeg 7.1</h3></div><button id="ibtn" class="action" type="button"><span id="itxt">一键安装</span><canvas id="icv" width="24" height="24" hidden></canvas></button></section>',
        '切换安装阶段',
        '#ibtn{min-width:104px;height:38px}#icv{width:20px;height:20px;display:block}',
        """
        const btn=$('#ibtn'),txt=$('#itxt'),cv=$('#icv'),ctx=cv.getContext('2d');
        let phase='idle',pct=0,job=0,t0=0;
        function drawArc(startDeg,spanDeg){
          ctx.clearRect(0,0,24,24);
          ctx.strokeStyle='rgba(255,255,255,.35)';ctx.lineWidth=2;ctx.beginPath();ctx.arc(12,12,8,0,Math.PI*2);ctx.stroke();
          ctx.strokeStyle='#ffffff';ctx.lineWidth=2.2;ctx.lineCap='round';
          const a0=(startDeg-90)*Math.PI/180,a1=(startDeg+spanDeg-90)*Math.PI/180;
          ctx.beginPath();ctx.arc(12,12,8,a0,a1);ctx.stroke();
          ctx.fillStyle='#ffffff';ctx.beginPath();ctx.roundRect(9,9,6,6,1.5);ctx.fill();
        }
        function tick(now){
          if(phase!=='spin'){job=0;return}
          const t=motion.matches?.5:((now-t0)%2000)/1000;
          const [sd,sp]=t<=1?[450*t,180*t]:[450+630*(t-1),180*(2-t)];
          drawArc(sd,sp);
          if(!motion.matches)job=requestAnimationFrame(tick);
        }
        function advance(){
          cancelAnimationFrame(job);
          if(phase==='idle'){
            phase='spin';txt.hidden=true;cv.hidden=false;t0=performance.now();tick(t0);
            say('准备阶段 · 2000 ms 双相伸缩旋转环（点击可取消）');
          }else if(phase==='spin'){
            phase='det';pct=68;drawArc(0,pct/100*360);
            say('确定进度态 · '+pct+'%（顺时针扇弧 + 停止方块）');
          }else{
            phase='idle';txt.hidden=false;cv.hidden=true;
            say('已取消或完成 · 解锁宽度复原文本');
          }
        }
        btn.onclick=act.onclick=advance;""",
    )

    demo(
        'ghost-downloader-3',
        'editable-label-underline',
        '悬停或聚焦文件名，观察基线下 2 px 处 150 ms OutCubic 左至右滑展 1 px 下划线；点击可进入编辑并清除下划线。',
        '精确复现 app/view/components/labels.py（EditableLabel）的 150 ms OutCubic 下划线滑展、基线 +2 px 偏移与隐藏归零逻辑，另补键盘 :focus-visible 可达性。',
        '<section class="sample"><small>任务草稿文件名</small><div class="ed-wrap"><button id="elbl" class="ed-btn" type="button">Ghost-Downloader-4.7.1.exe</button><input id="ebox" type="text" hidden aria-label="编辑文件名"></div></section>',
        '切换悬停下划线',
        """
        .ed-wrap{margin-top:10px}
        .ed-btn{position:relative;border:0;background:transparent;padding:4px 0 6px;min-height:0;font-size:16px;font-weight:650;justify-content:start}
        .ed-btn::after{content:"";position:absolute;left:0;bottom:2px;height:1px;width:100%;background:currentColor;transform-origin:left;transform:scaleX(0);transition:transform 150ms cubic-bezier(.22,1,.36,1)}
        .ed-btn:hover::after,.ed-btn:focus-visible::after,.ed-btn.lit::after{transform:scaleX(1)}
        #ebox{width:100%}""",
        """
        const lbl=$('#elbl'),box=$('#ebox');let lit=false;
        act.onclick=()=>{lit=!lit;lbl.classList.toggle('lit',lit);say(lit?'下划线展开 · 150 ms OutCubic（基线 +2 px）':'下划线收回 · 150 ms OutCubic')};
        lbl.onclick=()=>{const n=lbl.textContent,d=n.lastIndexOf('.');lbl.classList.remove('lit');lit=false;box.value=n;lbl.hidden=true;box.hidden=false;box.focus();box.setSelectionRange(0,d>0?d:n.length);say('编辑态已清除下划线 · 仅选主干')};
        const end=save=>{if(box.hidden)return;if(save&&box.value.trim())lbl.textContent=box.value.trim();box.hidden=true;lbl.hidden=false;lbl.focus();say(save?'已保存文件名':'已取消编辑')};
        box.onkeydown=e=>{if(e.key==='Enter')end(true);else if(e.key==='Escape')end(false)};box.onblur=()=>end(true);""",
    )

    demo(
        'ghost-downloader-3',
        'progress-toast-fill',
        '推进更新下载进度或切换就绪/失败，观察 6 px 圆角底边 3 px 语义色进度线按 16 ms / 0.25 系数平滑补间。',
        '精确复现 app/view/components/progress_toast.py 的 BAR_HEIGHT=3、CORNER_RADIUS=6、FILL_EASING=0.25、0.5% 收敛阈值与琥珀/绿/红三态语义色。',
        '<div id="pt" class="pt-box"><div class="row"><strong id="pt-t">正在下载更新 v4.7.2 (0%)</strong><button id="pt-x" type="button" aria-label="关闭">×</button></div><small id="pt-s">琥珀色下载中 · 16 ms 指数趋近（0.25）</small><i id="pt-bar" class="pt-bar"></i></div>',
        '推进更新进度',
        """
        .pt-box{position:relative;width:min(100%,380px);padding:14px 16px 18px;border-radius:6px;background:var(--card);border:1px solid var(--line);box-shadow:var(--shadow);overflow:hidden}
        #pt-x{width:28px;height:28px;min-height:0;padding:0;border:0;background:transparent}
        .pt-bar{position:absolute;left:0;bottom:0;height:3px;width:0%;background:#9D5D00}""",
        """
        const bar=$('#pt-bar'),title=$('#pt-t'),sub=$('#pt-s');
        let shown=0,target=0,state='dl',tmr=0;
        const clrs={dl:'#9D5D00',ready:'#0F7B0F',fail:'#C42B1C'};
        function tick(){
          const diff=target-shown;
          if(Math.abs(diff)<.5||motion.matches){shown=target;clearInterval(tmr);tmr=0}else shown+=diff*.25;
          bar.style.width=shown.toFixed(2)+'%';bar.style.background=clrs[state];
        }
        function set(st,pct){
          state=st;target=pct;
          title.textContent={dl:`正在下载更新 v4.7.2 (${pct}%)`,ready:'更新已就绪 · 点击重启安装',fail:'更新下载失败 · 请重试'}[st];
          sub.textContent={dl:'琥珀色下载中 · 16 ms 指数趋近',ready:'绿色就绪 · 平滑补满 100%',fail:'珊瑚红失败 · 立即停表满格'}[st];
          if(st==='fail'){shown=100;clearInterval(tmr);tmr=0;tick()}
          else{if(!tmr)tmr=setInterval(tick,16);tick()}
          say(title.textContent);
        }
        let step=0;
        act.onclick=()=>{const seq=[['dl',32],['dl',74],['ready',100],['fail',100],['dl',15]];set(...seq[step++%seq.length])};
        $('#pt-x').onclick=()=>{shown=target=0;clearInterval(tmr);tmr=0;bar.style.width='0%';say('已静默隐藏下载态 · 到达就绪/失败再唤出')};
        set('dl',28);""",
    )

    # 4. CyIME (4 standalone animations; 3 share component demos)
    demo(
        'cyime',
        'keycap-hermite-press-glow',
        '按下任意键或点按钮，观察 235 ms 实测 15 帧 Hermite 压弹（最低 0.667、超调 1.052）、实时曲线示波器与 4 枚 500 ms 旋转光粒。',
        '高 DPI 加法混合光场重建 KeyGlow.kt 的 15 帧实测缩放数组 capScales、235 ms 压弹、500 ms 四象限粒子四次减速位移 1-(1-t)^4 与 180 ms 松手底光淡出，并叠加实时 Hermite 示波器。',
        '<div class="kg-shell"><div class="kg-row"><button class="kg-k" id="k-a" type="button">A<canvas width="220" height="180"></canvas></button><button class="kg-k" id="k-b" type="button">中<canvas width="220" height="180"></canvas></button><button class="kg-k" id="k-c" type="button">↵<canvas width="220" height="180"></canvas></button></div><canvas id="kg-osc" width="520" height="72" aria-hidden="true"></canvas></div>',
        '触发按键压弹',
        """
        .kg-shell{display:grid;place-items:center;gap:14px;width:min(100%,320px);padding:20px 16px 14px;border-radius:18px;background:radial-gradient(circle at 50% 20%,#1b2030,#0e1017 78%);border:1px solid #2b3246;box-shadow:0 18px 42px #0006}
        .kg-row{display:flex;gap:12px}
        .kg-k{position:relative;width:78px;height:64px;border-radius:12px;background:linear-gradient(180deg,#262b38,#181b24);color:#f3f6fc;border:1px solid #3f4860;box-shadow:0 4px 0 #0a0c12,inset 0 1px 0 #ffffff22;font-size:20px;font-weight:700;overflow:visible}
        .kg-k:hover:enabled{background:linear-gradient(180deg,#2e3445,#1c202b)}
        .kg-k canvas{position:absolute;left:-16px;top:-13px;width:110px;height:90px;pointer-events:none}
        #kg-osc{display:block;width:100%;height:38px;border-radius:8px;background:#0a0c11;border:1px solid #242a3a}""",
        """
        const SCALES=[1,.952,.852,.752,.686,.667,.743,.867,.967,1.029,1.052,1.052,1.033,1.014,1];
        function hermite(t){
          const x=clamp(t,0,1)*(SCALES.length-1),i=Math.min(SCALES.length-2,Math.floor(x)),u=x-i;
          const p0=SCALES[Math.max(0,i-1)],p1=SCALES[i],p2=SCALES[i+1],p3=SCALES[Math.min(SCALES.length-1,i+2)];
          const m1=(p2-p0)/2,m2=(p3-p1)/2,u2=u*u,u3=u2*u;
          return (2*u3-3*u2+1)*p1+(u3-2*u2+u)*m1+(-2*u3+3*u2)*p2+(u3-u2)*m2;
        }
        const osc=$('#kg-osc'),octx=osc.getContext('2d');
        function drawOsc(progress=-1){
          const W=osc.width,H=osc.height;octx.clearRect(0,0,W,H);
          const mapY=s=>H-10-(s-0.62)/(1.10-0.62)*(H-20);
          octx.strokeStyle='#262e42';octx.lineWidth=1.5;octx.setLineDash([5,5]);
          octx.beginPath();octx.moveTo(12,mapY(1));octx.lineTo(W-12,mapY(1));octx.stroke();octx.setLineDash([]);
          octx.strokeStyle='#60a5fa';octx.lineWidth=2.4;octx.beginPath();
          for(let k=0;k<=80;k++){const t=k/80,px=12+t*(W-24),py=mapY(hermite(t));k?octx.lineTo(px,py):octx.moveTo(px,py)}
          octx.stroke();
          if(progress>=0&&progress<=1){
            const s=hermite(progress),px=12+progress*(W-24),py=mapY(s);
            octx.fillStyle='#38bdf833';octx.beginPath();octx.arc(px,py,11,0,Math.PI*2);octx.fill();
            octx.fillStyle='#f0f9ff';octx.beginPath();octx.arc(px,py,4.5,0,Math.PI*2);octx.fill();
          }
          octx.fillStyle='#8b95ab';octx.font='600 17px Consolas,monospace';
          octx.fillText('min 0.667',14,H-6);octx.fillText('peak 1.052',W-114,H-6);
        }
        drawOsc(-1);
        const keys=all('.kg-k');
        function fire(btn){
          const cv=btn.querySelector('canvas'),ctx=cv.getContext('2d');
          if(motion.matches){say('按键「'+btn.textContent+'」触发（减少动态跳过压弹与粒子）');return}
          const t0=performance.now(),pts=[0,1,2,3].map(i=>({a:i*Math.PI/2+.35+Math.random()*.45,d:46+Math.random()*28,h:205+i*24,s:13+Math.random()*7}));
          cancelAnimationFrame(btn._job);
          function tick(now){
            const msElapsed=(now-t0)*timeScale();
            if(msElapsed<=235){
              const u=msElapsed/235;
              btn.style.transform=`scale(${hermite(u).toFixed(4)})`;
              drawOsc(u);
            }else{btn.style.transform='none';drawOsc(-1)}
            ctx.clearRect(0,0,220,180);
            if(msElapsed<=500){
              const p=msElapsed/500,r=1-p,fade=r*r*(3-2*r),tr=1-(1-p)**4;
              ctx.save();ctx.globalCompositeOperation='lighter';
              const g=ctx.createRadialGradient(110,90,8,110,90,92);
              g.addColorStop(0,`rgba(165,205,255,${(.62*fade).toFixed(2)})`);
              g.addColorStop(.5,`rgba(99,102,241,${(.28*fade).toFixed(2)})`);
              g.addColorStop(1,'transparent');
              ctx.fillStyle=g;ctx.fillRect(0,0,220,180);
              for(const q of pts){
                const dist=q.d*tr,px=110+Math.cos(q.a)*dist,py=90+Math.sin(q.a)*dist;
                ctx.save();ctx.translate(px,py);ctx.rotate(q.a+p*2.6);
                ctx.fillStyle=`hsla(${q.h},92%,78%,${(.92*fade).toFixed(2)})`;
                ctx.fillRect(-q.s/2,-q.s/2,q.s,q.s);
                ctx.fillStyle=`rgba(255,255,255,${(.7*fade).toFixed(2)})`;
                ctx.fillRect(-q.s*.22,-q.s*.22,q.s*.44,q.s*.44);
                ctx.restore();
              }
              ctx.restore();
              btn._job=requestAnimationFrame(tick);
            }else btn.style.transform='none';
          }
          btn._job=requestAnimationFrame(tick);say('按键「'+btn.textContent+'」· 235 ms 压弹 + 500 ms 四方片炫光');
        }
        let idx=0;keys.forEach(b=>b.onclick=()=>fire(b));act.onclick=()=>fire(keys[idx++%keys.length]);""",
    )

    demo(
        'cyime',
        'key-gap-light-network-pulse',
        '点击任意键或点按钮，观察底层键缝按严格网格通道向外扩散的 5 级硬边拖尾脉冲与交叉点加亮；回车触发 260 ms 全盘横扫。',
        '高 DPI 加法键缝光网重建 KeyGapLight.kt / GapLightNet.kt 的 200 ms 键缝最短路脉冲、260 ms 回车横扫、5 级硬边拖尾与键帽遮罩隔离；字符保持在光网之上。',
        '<div id="gl-board" class="gl-board"><canvas id="gl-cv" width="680" height="312"></canvas><div id="gl-grid" class="gl-grid"></div></div>',
        '发射键缝脉冲',
        """
        .gl-board{position:relative;width:min(100%,356px);height:164px;border-radius:16px;background:#090b10;padding:8px;overflow:hidden;border:1px solid #262e42;box-shadow:0 18px 42px #0006}
        #gl-cv{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
        .gl-grid{position:relative;z-index:1;display:grid;grid-template-columns:repeat(5,1fr);gap:7px;height:100%}
        .gl-grid button{min-height:0;padding:0;border-radius:8px;background:linear-gradient(180deg,#1c212d,#151822);border:1px solid #2a3348;color:#e5ecf8;font-weight:700;box-shadow:inset 0 1px 0 #ffffff14}
        .gl-grid button:hover:enabled{background:linear-gradient(180deg,#252c3d,#1a1f2c)}""",
        """
        const grid=$('#gl-grid'),cv=$('#gl-cv'),ctx=cv.getContext('2d');
        const labels=['Q','W','E','R','T','A','S','D','F','G','Z','X','C','␣','↵'];
        const pulses=[];let job=0;
        labels.forEach((ch,i)=>{
          const b=document.createElement('button');b.type='button';b.textContent=ch;
          b.onclick=()=>emit(i%5,Math.floor(i/5),ch==='↵'?'sweep':'press',ch);
          grid.append(b);
        });
        /* 计算 5x3 键盘键缝精确坐标通道（单位：680x312 高精画布） */
        const pad=16,gap=14,W=cv.width,H=cv.height;
        const cw=(W-pad*2-gap*4)/5,ch=(H-pad*2-gap*2)/3;
        const vLines=Array.from({length:6},(_,i)=>i===0?pad/2:i===5?W-pad/2:pad+i*cw+(i-.5)*gap);
        const hLines=Array.from({length:4},(_,i)=>i===0?pad/2:i===3?H-pad/2:pad+i*ch+(i-.5)*gap);
        function emit(cx,cy,kind,ch){
          if(motion.matches){say('触发「'+ch+'」（减少动态禁用光网帧钟）');return}
          pulses.push({cx,cy,kind,t0:performance.now(),dur:kind==='sweep'?260:200});
          if(pulses.length>8)pulses.shift();
          if(!job)job=requestAnimationFrame(draw);
          say(kind==='sweep'?'回车 260 ms 全盘键缝横扫':'键「'+ch+'」200 ms 键缝最短路脉冲（5 级拖尾）');
        }
        function draw(now){
          ctx.clearRect(0,0,W,H);
          ctx.save();ctx.globalCompositeOperation='lighter';
          for(let i=pulses.length-1;i>=0;i--){
            const p=pulses[i],u=((now-p.t0)*timeScale())/p.dur;
            if(u>=1){pulses.splice(i,1);continue}
            const e=1-(1-u)**2;
            if(p.kind==='sweep'){
              const y=H*(1-e);
              for(let s=0;s<5;s++){
                const a=.82*(1-s/5)*(1-u);
                ctx.fillStyle=`rgba(120,185,255,${a.toFixed(2)})`;
                ctx.fillRect(0,y+s*11,W,10);
              }
            }else{
              const ox=pad+(p.cx+.5)*cw+p.cx*gap,oy=pad+(p.cy+.5)*ch+p.cy*gap,front=e*480;
              for(let s=0;s<5;s++){
                const dist=front-s*26;if(dist<8)continue;
                const a=.9*(1-s/5)*(1-u);
                ctx.strokeStyle=`rgba(110,185,255,${a.toFixed(2)})`;
                ctx.lineWidth=11-s*1.2;
                for(const vx of vLines){
                  const rem=dist-Math.abs(vx-ox);if(rem<=0)continue;
                  ctx.beginPath();ctx.moveTo(vx,Math.max(4,oy-rem));ctx.lineTo(vx,Math.min(H-4,oy+rem));ctx.stroke();
                }
                for(const hy of hLines){
                  const rem=dist-Math.abs(hy-oy);if(rem<=0)continue;
                  ctx.beginPath();ctx.moveTo(Math.max(4,ox-rem),hy);ctx.lineTo(Math.min(W-4,ox+rem),hy);ctx.stroke();
                }
              }
            }
          }
          ctx.restore();
          if(pulses.length)job=requestAnimationFrame(draw);else job=0;
        }
        let seq=0;act.onclick=()=>{const pts=[[2,1,'press','D'],[0,0,'press','Q'],[4,2,'sweep','↵']];emit(...pts[seq++%pts.length])};""",
    )

    demo(
        'cyime',
        'split-keyboard-join-spring',
        '拉窄中缝滑杆越过 8% 门槛或点击按钮，观察两半以 0.64/480 欠阻尼弹簧合拢并在触碰后 12% 轻压回弹。',
        '精确复现 SplitJoinMotion.kt 的 spring(dampingRatio=0.64, stiffness=480)、8% 吸合门槛与合拢后 12% 宽度超调回弹；以 DOM 缩放近似逐排裁切变换。',
        '<div id="sp-box" class="sp-box"><div id="sp-l" class="sp-half"><i>Q</i><i>W</i><i>E</i><i>A</i><i>S</i><i>D</i></div><div id="sp-r" class="sp-half"><i>Y</i><i>U</i><i>I</i><i>H</i><i>J</i><i>K</i></div></div>',
        '触发吸合回弹',
        """
        .sp-box{display:flex;align-items:center;justify-content:center;gap:var(--gap,56px);width:min(100%,350px);padding:12px;border-radius:14px;background:#13161f;border:1px solid var(--line)}
        .sp-half{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;flex:1;padding:6px;border-radius:10px;background:#1d212c;border:1px solid #303647;transform-origin:center}
        .sp-half i{font-style:normal;height:34px;border-radius:6px;background:#262b3a;color:#eef2fb;display:grid;place-items:center;font-weight:600;font-size:13px}""",
        """
        const box=$('#sp-box'),rng=$('#gap');let joined=false,job=0;
        function animateJoin(){
          cancelAnimationFrame(job);
          if(joined){joined=false;box.style.setProperty('--gap','56px');box.style.transform='none';rng.value='56';say('已恢复分体态（中缝 56 px）');return}
          if(motion.matches){joined=true;box.style.setProperty('--gap','4px');rng.value='4';say('已合拢（减少动态）');return}
          const from=+rng.value;let p=0,v=2.2,last=performance.now();
          function tick(now){
            const dt=Math.min(.032,(now-last)/1000);last=now;
            const w=Math.sqrt(480),a=-480*(p-1)-2*.64*w*v;v+=a*dt;p+=v*dt;
            if(p<1){box.style.setProperty('--gap',Math.max(4,from*(1-p)).toFixed(1)+'px');box.style.transform='none'}
            else{joined=true;box.style.setProperty('--gap','4px');const s=1+(1-p)*.12;box.style.transform=`scaleX(${s.toFixed(4)})`}
            if(Math.abs(p-1)<.001&&Math.abs(v)<.01){joined=true;box.style.setProperty('--gap','4px');box.style.transform='none';rng.value='4';job=0;say('合拢完成 · 0.64/480 弹簧 + 12% 轻压回弹');return}
            job=requestAnimationFrame(tick);
          }
          job=requestAnimationFrame(tick);say('吸合中 · 过 8% 门槛触发弹簧合拢');
        }
        rng.oninput=()=>{const v=+rng.value;joined=v<=14;box.style.setProperty('--gap',v+'px');say(v<=24?'低于 8% 门槛 · 松手触发吸合':'当前分体中缝 '+v+' px')};
        rng.onchange=()=>{if(+rng.value<=24&&!joined)animateJoin()};
        act.onclick=animateJoin;""",
        '<label>中缝<input id="gap" type="range" min="4" max="72" value="56" aria-label="分体中缝宽度"></label>',
    )

    demo(
        'cyime',
        'space-voice-lock-and-bottom-lift-charge',
        '按住空格切出左右双锁并滑入锁区体验磁吸闪环，或按住底栏满 1000 ms 触发 0.45 弹性扩选。',
        '独立复现 SpaceVoiceLock.kt（0.62/520 浮出、0.55/700 磁吸到位、110/380 ms 锁成闪环）与 BottomLiftCursorStrip.kt（1000 ms FastOutLinearIn 蓄力与 0.45 阻尼鼓弹）。',
        """
        <div class="vl-wrap">
          <div id="vl-area" class="vl-area">
            <span id="vl-l" class="vl-orb">🔒</span>
            <span id="vl-c" class="vl-orb cancel">✕</span>
            <span id="vl-r" class="vl-orb">🔒</span>
          </div>
          <button id="vl-sp" class="vl-sp" type="button">按住空格 · 语音双锁</button>
          <div id="vl-bt" class="vl-bt" tabindex="0" role="button" aria-label="底部留白蓄力选字"><i></i><span>底栏长按 1000 ms 进扩选</span></div>
        </div>""",
        '演示双锁与蓄力',
        """
        .vl-wrap{width:min(100%,320px);display:grid;gap:10px}
        .vl-area{display:flex;justify-content:space-between;align-items:center;height:66px;padding:0 12px}
        .vl-orb{width:46px;height:46px;border-radius:50%;background:var(--card);border:2px solid var(--line);display:grid;place-items:center;transform:scale(.6) translateY(8px);opacity:0;transition:transform 260ms cubic-bezier(.3,1.5,.5,1),opacity 140ms,background 160ms,border-color 160ms}
        .vl-area.on .vl-orb{transform:scale(1);opacity:1}
        .vl-orb.ready{transform:scale(1.12) translateX(6px)!important;background:#42639c;border-color:#42639c;color:white;box-shadow:0 0 0 8px #42639c33}
        .vl-orb.flash{box-shadow:0 0 0 16px #42639c00;transition:box-shadow 380ms ease-out}
        .vl-orb.cancel{border-color:#c6283244;color:#c62832}
        .vl-sp{height:44px;border-radius:10px;background:#232734;border:1px solid #363c4f;color:#eef2fb;font-weight:650}
        .vl-sp.on{background:#4f78c4;border-color:#4f78c4;color:white}
        .vl-bt{position:relative;height:36px;border-radius:10px;background:#1b1f2a;border:1px solid var(--line);color:#dce4f4;display:grid;place-items:center;font-size:12px;font-weight:600;overflow:hidden;cursor:pointer;user-select:none}
        .vl-bt i{position:absolute;inset:0;background:#7daeff33;transform:scaleX(0);transform-origin:center}
        .vl-bt.sel{background:#4f78c4;color:white;transform:scaleY(1.08);transition:transform 320ms cubic-bezier(.2,1.6,.4,1)}""",
        """
        const area=$('#vl-area'),sp=$('#vl-sp'),left=$('#vl-l'),bt=$('#vl-bt'),fill=bt.querySelector('i');
        let cTimer=0,cAnim=null,step=0;
        function startCharge(){
          clearTimeout(cTimer);if(cAnim)cAnim.cancel();bt.classList.remove('sel');
          if(!motion.matches)cAnim=fill.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{duration:1000,easing:'cubic-bezier(.4,0,1,1)',fill:'forwards'});
          say('底栏 1000 ms FastOutLinearIn 蓄力中……');
          cTimer=setTimeout(()=>{bt.classList.add('sel');say('底栏蓄力满 1000 ms · 0.45 弹性鼓弹切入扩选态')},ms(1000));
        }
        function stopCharge(){clearTimeout(cTimer);if(cAnim){cAnim.cancel();cAnim=null}bt.classList.remove('sel')}
        drag(bt,startCharge,()=>{},stopCharge);
        sp.onclick=()=>{
          const on=!area.classList.contains('on');
          area.classList.toggle('on',on);sp.classList.toggle('on',on);left.classList.remove('ready','flash');
          say(on?'双锁以 0.62/520 弹簧浮出 · 点左锁或按钮演示磁吸':'已收起双锁（140 ms）');
        };
        left.onclick=()=>{
          if(!area.classList.contains('on'))return;
          left.classList.add('ready');say('滑入锁区 · 0.55/700 弹簧涨大 1.12× 并磁吸偏移');
          setTimeout(()=>{left.classList.add('flash');say('松手锁定 · 110 ms 亮入 + 380 ms 闪环淡出')},ms(260));
        };
        act.onclick=()=>{
          const s=step++%3;
          if(s===0){area.classList.add('on');sp.classList.add('on');left.classList.remove('ready','flash');say('阶段 1：空格双锁弹簧浮出')}
          else if(s===1){left.classList.add('ready');setTimeout(()=>left.classList.add('flash'),ms(220));say('阶段 2：左锁 1.12× 磁吸 + 闪环锁定')}
          else{area.classList.remove('on');sp.classList.remove('on');left.classList.remove('ready','flash');startCharge()}
        };""",
    )

    # 5. Token Monitor (4 standalone animations; 3 share component demos)
    demo(
        'token-monitor',
        'numeric-glyph-roll',
        '切换 Token 读数，观察左到右 150 ms 空间波浪、四通道二阶阻尼滚轮（位置 0.55/0.353 s 过冲 + 模糊缩放）与连续快切打断。',
        '独立复现 tokenNumberAnimation.js 的 650 ms 四通道二阶阻尼阶跃响应、0.59375×ink 位移、0.3984375 最小缩放与 150 ms 空间波浪，并保留 420 ms 四次缓出计数模式对比。',
        '<div class="sample nr-box"><small>今日总消耗（tabular-nums）</small><div id="nr-read" class="nr-read" aria-live="polite"><span class="sr-only" id="nr-sr">128,490</span><span id="nr-vis" class="nr-vis" aria-hidden="true"></span></div></div>',
        '切换读数',
        """
        .nr-box{text-align:center;overflow:hidden}
        .sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
        .nr-read{position:relative;height:54px;display:flex;justify-content:center;align-items:center;font:500 38px/1.05 "SF Pro Display","Segoe UI",sans-serif;font-variant-numeric:tabular-nums;-webkit-mask-image:linear-gradient(transparent,#000 18%,#000 82%,transparent);mask-image:linear-gradient(transparent,#000 18%,#000 82%,transparent)}
        .nr-vis{display:inline-flex;position:relative}
        .nr-slot{position:relative;display:inline-block;min-width:.25em;height:42px;line-height:42px}
        .nr-g{display:inline-block;will-change:transform,opacity,filter}
        .nr-old{position:absolute;left:0;top:0}""",
        """
        const vis=$('#nr-vis'),sr=$('#nr-sr'),vals=[128490,134820,129105,204960];
        let idx=0,curStr=vals[0].toLocaleString('en-US'),countJob=0;
        function resp(t,z,p){
          if(t<=0)return 0;const w=2*Math.PI/p;
          if(z>=1)return 1-Math.exp(-w*t)*(1+w*t);
          const wd=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(wd*t)+(z*w/wd)*Math.sin(wd*t));
        }
        function buildFrames(dir,entering){
          const out=[];
          for(let i=0;i<=24;i++){
            const u=i/24,s=u*.65,pos=i===24?1:resp(s,.55,.353),body=i===24?1:resp(s,1,.278),bl=i===24?1:resp(s,.91,.398);
            const y=entering?(1-pos)*dir*22:-pos*dir*22;
            const sc=entering?.3984375+.6015625*body:1-.6015625*body;
            const op=entering?clamp(body,0,1):clamp(1-body,0,1);
            const blur=entering?(1-bl)*4.2:bl*4.2;
            out.push({transform:`translateY(${y.toFixed(2)}px) scale(${sc.toFixed(3)})`,opacity:op.toFixed(3),filter:`blur(${blur.toFixed(2)}px)`});
          }
          return out;
        }
        function renderStatic(str){vis.replaceChildren(...Array.from(str,ch=>{const s=document.createElement('span');s.className='nr-slot';s.textContent=ch;return s}));sr.textContent=str}
        function rollTo(nextVal){
          cancelAnimationFrame(countJob);
          const prevVal=vals[idx],dir=nextVal>=prevVal?1:-1,nextStr=nextVal.toLocaleString('en-US');
          sr.textContent=nextStr;
          if(motion.matches){curStr=nextStr;renderStatic(nextStr);say('减少动态 · 瞬切至 '+nextStr);return}
          if($('#count-mode').checked){
            const t0=performance.now();
            function tick(now){
              const u=clamp((now-t0)/420,0,1),e=1-(1-u)**4;
              renderStatic(Math.round(prevVal+(nextVal-prevVal)*e).toLocaleString('en-US'));
              if(u<1)countJob=requestAnimationFrame(tick);else{curStr=nextStr;say('420 ms 四次缓出计数 · '+nextStr)}
            }
            countJob=requestAnimationFrame(tick);return;
          }
          const a=curStr.padStart(nextStr.length,' '),b=nextStr.padStart(curStr.length,' ');
          vis.replaceChildren();
          let changed=0;
          for(let i=0;i<b.length;i++){
            if(b[i]===' '&&a[i]===' ')continue;
            const slot=document.createElement('span');slot.className='nr-slot';
            const n=document.createElement('span');n.className='nr-g';n.textContent=b[i]===' '?'':b[i];
            slot.append(n);
            if(a[i]!==b[i]){
              const delay=Math.min(150,changed++*28);
              if(a[i]!==' '){
                const o=document.createElement('span');o.className='nr-g nr-old';o.textContent=a[i];slot.append(o);
                o.animate(buildFrames(dir,false),{duration:650,delay,easing:'linear',fill:'both'}).onfinish=()=>o.remove();
              }
              n.animate(buildFrames(dir,true),{duration:650,delay,easing:'linear',fill:'both'});
            }
            vis.append(slot);
          }
          curStr=nextStr;say('650 ms 四通道物理滚轮（'+(dir>0?'上升':'下降')+'）· '+nextStr);
        }
        act.onclick=()=>{const prev=idx;idx=(idx+1)%vals.length;const target=vals[idx];idx=prev;rollTo(target);idx=(prev+1)%vals.length};
        renderStatic(curStr);say('就绪 · 点击切换读数观察空间波浪滚轮');""",
        '<label><input type="checkbox" id="count-mode">420 ms 缓出计数模式</label>',
    )

    demo(
        'token-monitor',
        'breakdown-flip-reorder',
        '刷新排名快照，观察 280 ms WAAPI FLIP 换位、新行 7 px 上浮 18 ms 错峰入场与 GPU scaleX 占比条同步缩放。',
        '精确复现 breakdownMotion.js 的 280 ms FLIP（cubic-bezier(0.22,1,0.36,1)）、240 ms 入场与 18 ms 错峰，及 rowNumberMotion.js 420 ms 读数更新。',
        '<div class="sample bd-box"><div id="bd-list" class="bd-list"></div></div>',
        '刷新用量排名',
        """
        .bd-box{width:min(100%,380px)}
        .bd-list{display:grid;gap:10px}
        .bd-row{display:grid;gap:5px}
        .bd-hd{display:flex;justify-content:space-between;font:600 12px/1.2 ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums}
        .bd-tr{height:6px;border-radius:3px;background:var(--soft);overflow:hidden}
        .bd-fl{height:100%;border-radius:3px;transform-origin:left;transform:scaleX(var(--s));transition:transform 420ms cubic-bezier(.22,1,.36,1)}""",
        """
        const list=$('#bd-list');
        const snaps=[
          [{id:'cc',n:'Claude Code',v:84.2,c:'#cc7c5e'},{id:'cx',n:'Codex CLI',v:56.8,c:'#49a3b0'},{id:'cu',n:'Cursor',v:38.5,c:'#73bdf5'},{id:'ag',n:'Antigravity',v:24.1,c:'#b7ead4'}],
          [{id:'cx',n:'Codex CLI',v:92.4,c:'#49a3b0'},{id:'cc',n:'Claude Code',v:86.1,c:'#cc7c5e'},{id:'ag',n:'Antigravity',v:61.3,c:'#b7ead4'},{id:'hm',n:'Hermes',v:33.0,c:'#b394f4'}],
          [{id:'ag',n:'Antigravity',v:96.0,c:'#b7ead4'},{id:'cc',n:'Claude Code',v:88.5,c:'#cc7c5e'},{id:'cx',n:'Codex CLI',v:71.2,c:'#49a3b0'},{id:'cu',n:'Cursor',v:44.6,c:'#73bdf5'}],
        ];
        let step=0;
        function render(rows,animate=true){
          const prev=new Map();
          all('.bd-row').forEach(r=>prev.set(r.dataset.id,{top:r.getBoundingClientRect().top,s:r.querySelector('.bd-fl').style.getPropertyValue('--s')||'0'}));
          const max=Math.max(...rows.map(r=>r.v));
          list.replaceChildren();
          const nodes=rows.map(r=>{
            const el=document.createElement('div');el.className='bd-row';el.dataset.id=r.id;
            const s=(r.v/max).toFixed(3);
            el.innerHTML=`<div class="bd-hd"><span>${r.n}</span><b>${r.v.toFixed(1)}K</b></div><div class="bd-tr"><div class="bd-fl" style="--s:${s};background:${r.c}"></div></div>`;
            list.append(el);return {el,r,s};
          });
          if(!animate||motion.matches)return;
          let ent=0;
          nodes.forEach(({el,r,s})=>{
            const old=prev.get(r.id);
            if(old){
              const dy=old.top-el.getBoundingClientRect().top;
              if(Math.abs(dy)>.5)el.animate([{transform:`translate3d(0,${dy.toFixed(1)}px,0)`},{transform:'none'}],{duration:280,easing:'cubic-bezier(.22,1,.36,1)'});
              el.querySelector('.bd-fl').animate([{transform:`scaleX(${old.s})`},{transform:`scaleX(${s})`}],{duration:420,easing:'cubic-bezier(.22,1,.36,1)'});
            }else{
              const delay=Math.min(ent++,6)*18;
              el.animate([{opacity:0,transform:'translate3d(0,7px,0)'},{opacity:1,transform:'none'}],{duration:240,delay,easing:'cubic-bezier(.22,1,.36,1)',fill:'backwards'});
              el.querySelector('.bd-fl').animate([{transform:'scaleX(0)'},{transform:`scaleX(${s})`}],{duration:420,delay,easing:'cubic-bezier(.22,1,.36,1)',fill:'backwards'});
            }
          });
        }
        act.onclick=()=>{step=(step+1)%snaps.length;render(snaps[step],true);say('快照 #'+(step+1)+' · 280 ms FLIP 重排 + 240 ms 错峰入场')};
        render(snaps[0],false);say('4 行明细就绪 · 点击触发排名重排');""",
    )

    demo(
        'token-monitor',
        'topology-waveguide-pulse',
        '观察 2.9 s 周期内 4 层无模糊波导脉冲沿贝塞尔连线掠过并在 22% 相位点亮节点，随后进入节能休眠；可暂停或调节实时速率。',
        '高 DPI 精确复现 dashboard/topologyBeams.js 的 2900 ms 周期、TRAVEL_END=0.22、BEAM_END=0.25、偏态钟形波峰 sin(π·u^0.88)^1.65、160 tok/s 饱和调制与 4 层同轴无 shadowBlur 描边。',
        '<div class="tp-wrap"><canvas id="tp-cv" width="760" height="352" aria-label="多设备拓扑波导图"></canvas></div>',
        '暂停',
        '.tp-wrap{width:min(100%,410px);border-radius:16px;background:radial-gradient(circle at 50% 45%,#1a212c,#101319 78%);border:1px solid #2b3444;padding:8px;box-shadow:0 18px 42px #0006}#tp-cv{display:block;width:100%;height:auto}',
        """
        const cv=$('#tp-cv'),ctx=cv.getContext('2d');
        const nodes=[{x:92,y:88,l:'Mac',c:'#b7ead4'},{x:92,y:264,l:'Win',c:'#73bdf5'},{x:380,y:176,l:'Hub',c:'#eef5fb'},{x:668,y:88,l:'Claude',c:'#cc7c5e'},{x:668,y:264,l:'Codex',c:'#49a3b0'}];
        const edges=[[0,2,0,'#b7ead4'],[1,2,.04,'#73bdf5'],[2,3,.22,'#cc7c5e'],[2,4,.26,'#49a3b0']];
        function bez(a,b,t){const mx=(a.x+b.x)/2,u=1-t;return {x:u*u*u*a.x+3*u*u*t*mx+3*u*t*t*mx+t*t*t*b.x,y:u*u*u*a.y+3*u*u*t*a.y+3*u*t*t*b.y+t*t*t*b.y}}
        const luts=edges.map(([i,j])=>Array.from({length:65},(_,k)=>bez(nodes[i],nodes[j],k/64)));
        let running=true,job=0,t0=performance.now(),pausedAt=0;
        function draw(now){
          ctx.clearRect(0,0,cv.width,cv.height);
          /* 细密工程点阵网格 */
          ctx.fillStyle='rgba(255,255,255,.06)';
          for(let gx=24;gx<cv.width;gx+=32)for(let gy=24;gy<cv.height;gy+=32)ctx.fillRect(gx,gy,2,2);
          const rate=Number($('#tps').value),sat=clamp(rate/160,0,1),s3=sat*sat*(3-2*sat);
          const span=.18*(.85+.3*s3),energy=.82+.3*s3;
          const phase=motion.matches?0:(((now-t0)*timeScale())%2900)/2900;
          const hit=new Float32Array(nodes.length);
          edges.forEach(([i,j,delay,col],ei)=>{
            const pts=luts[ei];
            ctx.strokeStyle='rgba(238,245,251,.14)';ctx.lineWidth=2.5;ctx.beginPath();
            pts.forEach((p,k)=>k?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.stroke();
            if(motion.matches)return;
            const lp=(phase-delay+1)%1;
            if(lp>.25)return;
            const fade=lp<.025?lp/.025:lp>.22?1-(lp-.22)/.03:1;
            const head=lp<=.22?1-(1-lp/.22)**2.2:1+((lp-.22)/.03)*.23*span;
            if(lp>.19&&lp<.25)hit[j]=Math.max(hit[j],fade);
            ctx.save();ctx.globalCompositeOperation='lighter';ctx.lineCap='round';
            for(const [w,al] of [[18,.12],[10.5,.24],[5.2,.48],[2.4,.95]]){
              ctx.lineWidth=w;
              for(let k=0;k<64;k++){
                const u0=k/64,rel=(head-u0)/span;
                if(rel<=0||rel>=1)continue;
                const prof=Math.pow(Math.sin(Math.PI*Math.pow(1-rel,.88)),1.65)*fade*energy;
                ctx.strokeStyle=col;ctx.globalAlpha=clamp(prof*al,0,1);
                ctx.beginPath();ctx.moveTo(pts[k].x,pts[k].y);ctx.lineTo(pts[k+1].x,pts[k+1].y);ctx.stroke();
              }
            }
            ctx.restore();
          });
          nodes.forEach((n,i)=>{
            const g=hit[i];
            if(g>.04){
              const rad=ctx.createRadialGradient(n.x,n.y,12,n.x,n.y,78);
              rad.addColorStop(0,n.c+'55');rad.addColorStop(1,'transparent');
              ctx.fillStyle=rad;ctx.fillRect(n.x-80,n.y-80,160,160);
            }
            ctx.fillStyle='#1c222c';ctx.strokeStyle=g>.05?n.c:'rgba(238,245,251,.26)';ctx.lineWidth=2.4+g*2.6;
            ctx.beginPath();ctx.roundRect(n.x-58,n.y-30,116,60,14);ctx.fill();ctx.stroke();
            ctx.fillStyle='#eef5fb';ctx.font='600 22px ui-monospace,Consolas,monospace';ctx.textAlign='center';ctx.textBaseline='middle';
            ctx.fillText(n.l,n.x,n.y);
          });
          ctx.fillStyle='rgba(183,234,212,.8)';ctx.font='600 18px ui-monospace,Consolas,monospace';ctx.textAlign='left';
          ctx.fillText(rate+' tok/s · '+(phase<=.52?'WAVEGUIDE ACTIVE':'SLEEP WINDOW'),18,28);
          if(running&&!motion.matches&&!document.hidden)job=requestAnimationFrame(draw);else job=0;
        }
        function restart(){cancelAnimationFrame(job);draw(performance.now())}
        act.onclick=()=>{
          running=!running;act.textContent=running?'暂停':'继续';
          if(!running){pausedAt=performance.now();cancelAnimationFrame(job);job=0;say('已暂停波导脉冲')}
          else{t0+=performance.now()-pausedAt;restart();say('继续播放 · 2900 ms 拓扑波导周期')}
        };
        $('#tps').oninput=e=>say('实时速率 '+e.target.value+' tok/s（160 tok/s 饱和调制）');
        motion.addEventListener('change',restart);restart();say(motion.matches?'减少动态 · 仅绘静态拓扑连线':'2.9 s 波导光束与端口接力中');""",
        '<label>速率<input id="tps" type="range" min="10" max="160" value="110" aria-label="实时速率"></label>',
    )

    demo(
        'token-monitor',
        'hover-overflow-marquee',
        '悬停或点击按钮触发 240 ms 延迟后的 100 px/s 恒速左移；抵达尾端自动撤去 24 px 渐隐遮罩。减动下改为手动横滑。',
        '精确复现 overflowText.js 的 240 ms 悬停起动延迟、max(240, distance*10) 恒速 100 px/s 线性推进、右侧 24 px 渐隐遮罩撤除与 .is-overflow-static 无障碍手动滚动降级。',
        '<div class="sample mq-box"><small>活跃会话标题（窄栏溢出）</small><div id="mq-clip" class="mq-clip fade"><span id="mq-txt" class="mq-txt">refactor/multi-device-sync-token-monitor-edge-dock-backdrop-pipeline-v0.114.0</span></div></div>',
        '演示悬停阅读',
        """
        .mq-box{width:min(100%,280px)}
        .mq-clip{margin-top:8px;overflow:hidden;white-space:nowrap;font:600 13px/1.4 ui-monospace,Consolas,monospace}
        .mq-clip.fade{-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 24px),transparent);mask-image:linear-gradient(to right,#000 calc(100% - 24px),transparent)}
        .mq-clip.static{overflow-x:auto;-webkit-mask-image:none;mask-image:none}
        .mq-txt{display:inline-block}""",
        """
        const clip=$('#mq-clip'),txt=$('#mq-txt');
        let delayT=0,job=0,active=false;
        function syncMode(){clip.classList.toggle('static',motion.matches);if(motion.matches){stop();say('减少动态 · 降级为可手动横滑（无自动跑马灯）')}}
        function stop(){clearTimeout(delayT);cancelAnimationFrame(job);job=0;active=false;txt.style.transform='';clip.classList.toggle('fade',!motion.matches&&txt.scrollWidth>clip.clientWidth+1)}
        function start(){
          stop();
          const dist=Math.max(0,txt.scrollWidth-clip.clientWidth);
          if(dist<=1||motion.matches){say(motion.matches?'减少动态 · 请手动横向滚动查看全文':'文本未溢出');return}
          active=true;say('等待 240 ms 悬停防误触……');
          delayT=setTimeout(()=>{
            const dur=Math.max(240,dist*10),t0=performance.now();
            say('100 px/s 恒速左移中（总时长 '+Math.round(dur)+' ms）');
            function tick(now){
              const u=clamp((now-t0)/dur,0,1),off=dist*u;
              txt.style.transform=`translate3d(${(-off).toFixed(1)}px,0,0)`;
              clip.classList.toggle('fade',dist-off>1);
              if(u<1&&active)job=requestAnimationFrame(tick);
              else{job=0;say('已抵尾端 · 自动撤除右侧 24 px 渐隐遮罩')}
            }
            job=requestAnimationFrame(tick);
          },240);
        }
        clip.onmouseenter=start;clip.onmouseleave=()=>{stop();say('指针移出 · 已立即复位释放合成层')};
        act.onclick=()=>{if(active){stop();say('已复位')}else start()};
        motion.addEventListener('change',syncMode);syncMode();""",
    )
