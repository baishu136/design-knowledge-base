"""Expansion interactive demos (part B): UI Moments, CyIME, Token Monitor (WebGL2 & 3D Skyline)."""


def register(demo):
    # 13. UI Moments: 8619 tide-progress (Canvas 2D dual-color inverted text)
    demo(
        'ui-moments',
        'tide-progress',
        '拖动进度滑杆或点击灌注脉冲，观察液体随水位变化物理晃动并在液面上下以反相双色清晰穿透显示百分比。',
        '独立复现 UI Moments tide-progress 流体晃动裁剪与双色反相数字。',
        '<div class="td-box"><canvas id="td-cv" width="220" height="220" aria-label="潮汐进度仪表"></canvas></div>',
        '注水脉冲',
        '.td-box{display:grid;place-items:center}#td-cv{width:176px;height:176px;display:block}',
        """
        const cv=$('#td-cv'),ctx=cv.getContext('2d'),rng=$('#td-rng');
        let target=0.58,cur=0.58,slosh=0.35,phase=0,raf=0;
        function drawText(col){
          ctx.fillStyle=col;ctx.font='750 42px "Inter","Segoe UI",sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
          ctx.fillText(Math.round(cur*100)+'%',110,112);
        }
        function tick(){
          cur+=(target-cur)*(motion.matches?1:0.08);
          slosh*=motion.matches?0:0.975;phase+=0.09*timeScale();
          ctx.clearRect(0,0,220,220);
          ctx.save();ctx.beginPath();ctx.arc(110,110,96,0,Math.PI*2);ctx.clip();
          ctx.fillStyle='#1d2029';ctx.fillRect(0,0,220,220);
          drawText('#f4f4f6');
          const baseY=206-cur*192,amp=motion.matches?0:4+slosh*18;
          ctx.beginPath();ctx.moveTo(0,220);
          for(let x=0;x<=220;x+=6){
            const y=baseY+Math.sin(x*0.042+phase)*amp+Math.cos(x*0.025-phase*1.3)*amp*0.5;
            ctx.lineTo(x,y);
          }
          ctx.lineTo(220,220);ctx.closePath();ctx.clip();
          ctx.fillStyle='#f4f4f6';ctx.fillRect(0,0,220,220);
          drawText('#111318');
          ctx.restore();
          ctx.strokeStyle='#3d4252';ctx.lineWidth=3;ctx.beginPath();ctx.arc(110,110,96,0,Math.PI*2);ctx.stroke();
          if(!document.hidden&&(!motion.matches||Math.abs(cur-target)>0.002))raf=requestAnimationFrame(tick);else raf=0;
        }
        rng.oninput=()=>{target=+rng.value/100;slosh=Math.min(1,slosh+0.45);say('水位 '+Math.round(target*100)+'% · 流体晃动裁剪');if(!raf)raf=requestAnimationFrame(tick)};
        act.onclick=()=>{target=target>0.85?0.22:Math.min(1,target+0.25);rng.value=String(Math.round(target*100));slosh=0.9;say('注水脉冲 → '+Math.round(target*100)+'%');if(!raf)raf=requestAnimationFrame(tick)};
        raf=requestAnimationFrame(tick);""",
        '<label>进度<input id="td-rng" type="range" min="0" max="100" value="58"></label>',
    )

    # 14. UI Moments: 8620 leaf-tabs (CSS 3D flip + staggered bars)
    demo(
        'ui-moments',
        'leaf-tabs',
        '切换 D / W / M 选项卡，观察 3D 翻页叶片在透视中抬升 translateZ(14px) 并联动柱状统计错峰起伏。',
        '独立复现 UI Moments leaf-tabs 的 translateZ(14px) 与 rotateY 翻转叶片及柱图重排。',
        '<div class="sample lf-card"><div class="lf-tabs" role="tablist"><i id="lf-leaf" aria-hidden="true"></i><button role="tab" aria-selected="false" data-i="0">D</button><button role="tab" aria-selected="true" data-i="1">W</button><button role="tab" aria-selected="false" data-i="2">M</button></div><div id="lf-bars" class="lf-bars"></div></div>',
        '切换下一周期',
        """
        .lf-card{width:min(100%,280px);display:grid;gap:18px;perspective:460px}
        .lf-tabs{position:relative;display:grid;grid-template-columns:repeat(3,1fr);padding:4px;border-radius:12px;background:#13151c;border:1px solid #2e3240;transform-style:preserve-3d}
        #lf-leaf{position:absolute;top:4px;left:4px;width:calc((100% - 8px)/3);height:calc(100% - 8px);border-radius:9px;background:#f4f4f6;transition:transform 420ms cubic-bezier(.3,1.3,.45,1)}
        .lf-tabs button{position:relative;z-index:1;border:0;background:transparent!important;color:#9aa2b4;min-height:34px;font-weight:700}
        .lf-tabs button[aria-selected=true]{color:#101216}
        .lf-bars{height:82px;display:grid;grid-template-columns:repeat(7,1fr);gap:7px;align-items:end}
        .lf-bars i{display:block;border-radius:4px 4px 2px 2px;background:#e8ebf2;transition:height 380ms cubic-bezier(.22,1.2,.36,1);transition-delay:calc(var(--i) * 32ms)}""",
        """
        const sets=[[35,62,48,80,55,92,40],[68,42,88,64,74,58,95],[45,78,52,66,94,70,82]];
        const leaf=$('#lf-leaf'),tabs=all('.lf-tabs button'),barsEl=$('#lf-bars');
        const bars=Array.from({length:7},(_,i)=>{const b=document.createElement('i');b.style.setProperty('--i',i);barsEl.append(b);return b});
        let cur=1,flip=0;
        function go(i){
          cur=i;flip+=180;
          tabs.forEach((b,k)=>b.setAttribute('aria-selected',String(k===i)));
          leaf.style.transform=motion.matches?`translateX(${i*100}%)`:`translateX(${i*100}%) translateZ(14px) rotateY(${flip}deg)`;
          bars.forEach((b,k)=>b.style.height=sets[i][k]+'%');
          say('已切至 '+tabs[i].textContent+' · translateZ(14px) 翻页 + 错峰柱图');
        }
        tabs.forEach((b,i)=>b.onclick=()=>go(i));act.onclick=()=>go((cur+1)%3);
        go(1);""",
    )

    # 15. UI Moments: 8621 pull-cord (SVG damped spring lamp)
    demo(
        'ui-moments',
        'pull-cord',
        '向下拖动金属拉珠或点击切换按钮，释放触发阻尼弹簧回弹并点亮/熄灭暗夜台灯柔和辉光。',
        '独立复现 UI Moments pull-cord 拉绳开关的三态阻尼回弹物理反馈。',
        '<div id="pc-room" class="pc-room"><svg id="pc-svg" viewBox="0 0 220 200" width="220" height="200"><ellipse id="pc-glow" cx="110" cy="70" rx="95" ry="70" fill="url(#pglow)" opacity="0"/><defs><radialGradient id="pglow"><stop offset="0%" stop-color="#fde68a" stop-opacity=".55"/><stop offset="100%" stop-color="#fde68a" stop-opacity="0"/></radialGradient></defs><path d="M74 28h72l14 44H60Z" fill="#2c3140" stroke="#474e63" stroke-width="2"/><path id="pc-bulb" d="M98 72a12 12 0 1 0 24 0" fill="#3a3f50"/><line id="pc-line" x1="138" y1="72" x2="138" y2="128" stroke="#cbd5e1" stroke-width="2.2"/><circle id="pc-knob" cx="138" cy="134" r="9" fill="#f4f4f6" style="cursor:grab"/></svg></div>',
        '拉动灯绳',
        '.pc-room{display:grid;place-items:center;border-radius:18px;background:#0e1017;border:1px solid #262a36;padding:6px;touch-action:none;user-select:none}',
        """
        const line=$('#pc-line'),knob=$('#pc-knob'),glow=$('#pc-glow'),bulb=$('#pc-bulb');
        let lit=false,y=0,v=0,sy=0,dragging=false,raf=0;
        function apply(){
          line.setAttribute('y2',String(128+y));knob.setAttribute('cy',String(134+y));
          glow.setAttribute('opacity',lit?'1':'0');bulb.setAttribute('fill',lit?'#fef08a':'#3a3f50');
        }
        function tick(){
          if(!dragging){
            const a=-180*y-14*v;v+=a*0.016;y+=v*0.016;
            if(Math.abs(y)<0.2&&Math.abs(v)<0.2){y=0;v=0;raf=0}
          }
          apply();if(raf||dragging)raf=requestAnimationFrame(tick);
        }
        function flip(){lit=!lit;v=motion.matches?0:-240;y=motion.matches?0:32;apply();say(lit?'灯光已点亮':'灯光已熄灭');if(!raf&&!motion.matches)raf=requestAnimationFrame(tick)}
        drag(knob,e=>{dragging=true;sy=e.clientY;v=0},
          e=>{y=clamp(e.clientY-sy,-4,48);apply()},
          ()=>{dragging=false;if(y>=24)lit=!lit;v=0;say(lit?'灯光已点亮':'灯光已熄灭');if(!raf)raf=requestAnimationFrame(tick)});
        act.onclick=flip;apply();""",
    )

    # 16. UI Moments: 8622 merge-drops (SVG Gooey Filter)
    demo(
        'ui-moments',
        'merge-drops',
        '拖动右侧小液滴靠近主液滴观察 Gooey 高斯滤镜代谢融合，拉远后橡皮筋拉断并自动回弹。',
        '独立复现 UI Moments merge-drops 的 stdDeviation=7 与 alpha×22-9 阈值滤镜。',
        """<svg id="md-svg" viewBox="0 0 260 150" width="260" height="150" style="touch-action:none;cursor:grab">
          <defs><filter id="md-goo"><feGaussianBlur in="SourceGraphic" stdDeviation="7"/><feColorMatrix values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -9"/></filter></defs>
          <g filter="url(#md-goo)">
            <circle cx="96" cy="75" r="30" fill="#f4f4f6"/>
            <circle id="md-b" cx="176" cy="75" r="20" fill="#f4f4f6"/>
          </g>
        </svg>""",
        '融合 / 分离',
        '#md-svg{border-radius:16px;background:#12141b;border:1px solid #2b303f}',
        """
        const svg=$('#md-svg'),drop=$('#md-b');
        let x=176,y=75,tx=176,ty=75,merged=false,dragging=false,raf=0;
        function tick(){
          if(!dragging){x+=(tx-x)*(motion.matches?1:.18);y+=(ty-y)*(motion.matches?1:.18)}
          drop.setAttribute('cx',x.toFixed(1));drop.setAttribute('cy',y.toFixed(1));
          if(dragging||Math.abs(x-tx)+Math.abs(y-ty)>0.3)raf=requestAnimationFrame(tick);else raf=0;
        }
        drag(svg,e=>{dragging=true;if(!raf)raf=requestAnimationFrame(tick)},
          e=>{const r=svg.getBoundingClientRect();x=clamp((e.clientX-r.left)/r.width*260,30,230);y=clamp((e.clientY-r.top)/r.height*150,30,120)},
          ()=>{dragging=false;merged=Math.hypot(x-96,y-75)<62;tx=merged?116:176;ty=75;say(merged?'液滴已吸附融合':'液滴已弹性分离')});
        act.onclick=()=>{merged=!merged;tx=merged?116:176;ty=75;say(merged?'液滴融合态':'液滴分离态');if(!raf)raf=requestAnimationFrame(tick)};""",
    )

    # 17. UI Moments: 8623 elastic-string (SVG oscillator)
    demo(
        'ui-moments',
        'elastic-string',
        '在画板上上下拖拽琴弦或点击拨弦按钮，松手后体验继承速度的高频欠阻尼往复余震。',
        '独立复现 UI Moments elastic-string 的 M14 60 Q110 60 206 60 二次贝塞尔弦振物理模型。',
        '<svg id="es-svg" viewBox="0 0 280 130" width="280" height="130" style="touch-action:none;cursor:ns-resize" role="button" tabindex="0" aria-label="弹性拨动琴弦"><path id="es-p" d="M22 65 Q140 65 258 65" fill="none" stroke="#f4f4f6" stroke-width="3.2" stroke-linecap="round"/><circle cx="22" cy="65" r="5" fill="#94a3b8"/><circle cx="258" cy="65" r="5" fill="#94a3b8"/></svg>',
        '拨动琴弦',
        '#es-svg{border-radius:16px;background:#12141b;border:1px solid #2b303f}',
        """
        const svg=$('#es-svg'),p=$('#es-p');
        let dy=0,v=0,cx=140,dragging=false,raf=0;
        function apply(){p.setAttribute('d',`M22 65 Q${cx.toFixed(1)} ${(65+dy).toFixed(1)} 258 65`)}
        function tick(){
          if(!dragging){
            const a=-460*dy-10.5*v;v+=a*0.016;dy+=v*0.016;cx+=(140-cx)*0.12;
            if(Math.abs(dy)<0.15&&Math.abs(v)<0.5){dy=0;v=0;cx=140;raf=0}
          }
          apply();if(raf||dragging)raf=requestAnimationFrame(tick);
        }
        function pluck(){dy=motion.matches?0:44;v=0;cx=140;apply();say('拨动琴弦 · 欠阻尼高频余震');if(!raf&&!motion.matches)raf=requestAnimationFrame(tick)}
        drag(svg,e=>{dragging=true;v=0},
          e=>{const r=svg.getBoundingClientRect();cx=clamp((e.clientX-r.left)/r.width*280,50,230);dy=clamp((e.clientY-r.top)/r.height*130-65,-52,52);apply()},
          ()=>{dragging=false;say('松手余震中');if(!raf)raf=requestAnimationFrame(tick)});
        svg.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();pluck()}};
        act.onclick=pluck;""",
    )

    # 18. CyIME: 9818 keyboard-background-motion (Canvas 2D + REAL images, wide showcase!)
    demo(
        'cyime',
        'keyboard-background-motion',
        '切换缩放/平移/三段轮换运镜，观察实时 1.0–1.12× 缩放轨迹与慢速期自动拉长至 400 ms 的省电帧间隔 HUD。',
        '独立复现 KeyboardBackgroundMotion.kt 的 MAX_SCALE=1.12f、FRAME_INTERVAL_MS=50L、MAX_FRAME_INTERVAL_MS=400L 与 RETURN_FADE_MS=800L；壁纸采用本地插画零外链。',
        '<div class="km-wrap"><canvas id="km-cv" width="600" height="240"></canvas><span id="km-hud" class="km-hud">scale 1.000 · interval 50 ms</span></div>',
        '暂停',
        '.km-wrap{position:relative;width:min(100%,560px);border-radius:18px;overflow:hidden;border:1px solid #2e364c;box-shadow:0 18px 46px #0007}html.is-card .km-wrap{width:100%;height:100%;max-width:none;border-radius:0;border:0;box-shadow:none}#km-cv{display:block;width:100%;height:auto}html.is-card #km-cv{height:100%;object-fit:cover}.km-hud{position:absolute;left:12px;bottom:10px;padding:3px 9px;border-radius:999px;background:#090b12cc;color:#93c5fd;font:600 11px/1.3 Consolas,monospace;border:1px solid #60a5fa44}',
        """
        const cv=$('#km-cv'),ctx=cv.getContext('2d'),hud=$('#km-hud'),mode=$('#km-mode');
        const srcs=['../../../../../assets/demo-images/dusk-valley.jpg','../../../../../assets/demo-images/ocean-arch.jpg','../../../../../assets/demo-images/ember-canyon.jpg'];
        const imgs=srcs.map(s=>{const im=new Image();im.src=s;return im});
        let running=true,t0=performance.now(),pausedAt=0,raf=0;
        function tick(now){
          const el=motion.matches?2200:Math.max(0,(now-t0)*timeScale());
          const shot=6000,u=(el%shot)/shot,e=0.5-0.5*Math.cos(Math.PI*u),slide=Math.floor(el/shot)%imgs.length;
          let sc=1,tx=0;
          if(mode.value==='zoom'){sc=1+0.12*e}
          else if(mode.value==='pan'){sc=1.12;tx=(e*2-1)*0.055}
          else{const leg=Math.floor(el/shot)%3;sc=leg===0?1+0.12*e:leg===1?1.12:1.12-0.12*e;tx=leg===0?-0.05*e:leg===1?-0.05+0.1*e:0.05*(1-e)}
          const speed=Math.abs(Math.sin(Math.PI*u));
          const interval=Math.round(50+(1-speed)*350);
          ctx.fillStyle='#0c0e15';ctx.fillRect(0,0,600,240);
          const im=imgs[mode.value==='cycle'?slide:0];
          if(im&&im.complete&&im.naturalWidth){
            const dw=600*sc,dh=240*sc;
            ctx.drawImage(im,(600-dw)/2+tx*600,(240-dh)/2,dw,dh);
          }
          ctx.fillStyle='rgba(8,10,16,0.34)';ctx.fillRect(0,0,600,240);
          // Simulated faint translucent keycap grid overlay
          ctx.strokeStyle='rgba(255,255,255,0.16)';ctx.lineWidth=1;
          for(let r=0;r<3;r++)for(let c=0;c<8;c++)ctx.strokeRect(48+c*64,66+r*52,56,42);
          hud.textContent=`scale ${sc.toFixed(3)} · tx ${(tx*100).toFixed(1)}% · adaptive ${interval} ms`;
          if(running&&!motion.matches&&!document.hidden)raf=requestAnimationFrame(tick);else raf=0;
        }
        act.onclick=()=>{running=!running;act.textContent=running?'暂停':'继续';if(!running){pausedAt=performance.now();cancelAnimationFrame(raf);raf=0;say('已暂停运镜')}else{t0+=performance.now()-pausedAt;raf=requestAnimationFrame(tick);say('继续运镜')}};
        mode.onchange=()=>say('切换运镜模式 · '+mode.options[mode.selectedIndex].text);
        raf=requestAnimationFrame(tick);""",
        '<select id="km-mode" aria-label="运镜模式"><option value="cycle">三段轮换</option><option value="zoom">慢速放大</option><option value="pan">水平平移</option></select>',
    )

    # 19. CyIME: 9819 sound-ribbon-spectrum (Canvas 2D 128-point mirrored ribbon)
    demo(
        'cyime',
        'sound-ribbon-spectrum',
        '切换元音/齿音/爆破音或静音，观察 32 频段梅尔镜像 128 点丝带波形按 ATTACK=32 / RELEASE=7 攻放包络起伏。',
        '独立复现 SoundRibbon.kt 的 ATTACK=32f、RELEASE=7f、POINTS=128、FLOOR=0.06f 与 sqrt 曲线。',
        '<div class="sr-wrap"><canvas id="sr-cv" width="600" height="140" aria-label="梅尔镜像声带波形"></canvas></div>',
        '切换模拟音色',
        '.sr-wrap{width:min(100%,400px);border-radius:16px;background:#0b0e15;border:1px solid #2b354b;padding:10px}#sr-cv{display:block;width:100%;height:auto}',
        """
        const cv=$('#sr-cv'),ctx=cv.getContext('2d'),modes=['vowel','sibilant','plosive','silent'];
        const labels={vowel:'人声元音（偏左低频）',sibilant:'高频齿音（偏右高频）',plosive:'连续爆破音',silent:'静音休眠（平直基准线）'};
        const bands=new Float32Array(128);let mi=0,ph=0,last=performance.now(),raf=0;
        function tick(now){
          const dt=Math.min(0.032,(now-last)/1000)*timeScale();last=now;ph+=dt*6;
          const m=modes[mi];
          for(let i=0;i<128;i++){
            const u=i/127;let raw=0;
            if(m==='vowel')raw=Math.exp(-((u-0.28)**2)/0.04)*(0.32+0.25*Math.sin(ph+u*8)**2);
            else if(m==='sibilant')raw=Math.exp(-((u-0.76)**2)/0.03)*(0.28+0.24*Math.sin(ph*1.8+u*16)**2);
            else if(m==='plosive')raw=Math.sin(ph*0.9)>0.2?0.45*Math.sin(u*Math.PI)*(0.5+0.5*Math.cos(u*20+ph)):0.04;
            const lv=raw<0.06?0:Math.sqrt(clamp((raw-0.06)/(0.55-0.06),0,1));
            const k=1-Math.exp(-(lv>bands[i]?32:7)*dt);
            bands[i]+=motion.matches?lv-bands[i]:(lv-bands[i])*k;
          }
          ctx.clearRect(0,0,600,140);
          ctx.strokeStyle='#ffffff22';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(0,70);ctx.lineTo(600,70);ctx.stroke();
          const g=ctx.createLinearGradient(0,0,600,0);g.addColorStop(0,'#60a5fa');g.addColorStop(.5,'#a78bfa');g.addColorStop(1,'#38bdf8');
          ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(0,70);
          for(let i=0;i<128;i++)ctx.lineTo(i/127*600,70-bands[i]*64);
          for(let i=127;i>=0;i--)ctx.lineTo(i/127*600,70+bands[i]*64);
          ctx.closePath();ctx.fill();
          if(!document.hidden&&!motion.matches)raf=requestAnimationFrame(tick);else raf=0;
        }
        act.onclick=()=>{mi=(mi+1)%modes.length;say(labels[modes[mi]]);if(!raf)raf=requestAnimationFrame(tick)};
        say(labels[modes[mi]]);raf=requestAnimationFrame(tick);""",
    )

    # 20. Token Monitor: 9918 recap-particle-theatre (WebGL2 FLAGSHIP WIDE SHOWCASE!)
    demo(
        'token-monitor',
        'recap-particle-theatre',
        '点击切换四幕阵型（星云球体 / 数据环轨 / 螺旋星系 / 高速隧道）并拖动旋转视角，体验 WebGL2 无积分纯函数粒子剧场。',
        '独立 WebGL2 着色器重写 dashboard/recap/engine.js（FLIGHT_SECONDS=1.9、BLOOM_LEVELS=6、RUN_ON=8）；无 GPU 时自动回退 Canvas 2D。',
        '<div class="rp-wrap"><canvas id="rp-gl" width="840" height="360"></canvas><span id="rp-tag" class="rp-tag">SPHERE · WebGL2</span></div>',
        '切换下一阵型',
        '.rp-wrap{position:relative;width:min(100%,580px);border-radius:18px;overflow:hidden;border:1px solid #b7ead433;background:#07090e;box-shadow:0 24px 60px #0009}html.is-card .rp-wrap{width:100%;height:100%;max-width:none;border-radius:0;border:0;box-shadow:none}#rp-gl{display:block;width:100%;height:auto;cursor:grab}html.is-card #rp-gl{height:100%;object-fit:cover}.rp-tag{position:absolute;left:12px;top:12px;padding:3px 9px;border-radius:999px;background:#090d16cc;color:#b7ead4;border:1px solid #b7ead444;font:600 11px/1.3 Consolas,monospace}',
        """
        const cv=$('#rp-gl'),tag=$('#rp-tag'),COUNT=1600;
        const names=['SPHERE','RING','SPIRAL','TUNNEL'];
        function makeForm(kind){
          const out=new Float32Array(COUNT*3);
          for(let i=0;i<COUNT;i++){
            const u=i/COUNT,a=i*2.3999632;
            let x=0,y=0,z=0;
            if(kind===0){const yy=1-u*2,rr=Math.sqrt(1-yy*yy);x=Math.cos(a)*rr;y=yy;z=Math.sin(a)*rr}
            else if(kind===1){const th=u*Math.PI*2,phi=(i%32)/32*Math.PI*2;const R=1.05+0.26*Math.cos(phi);x=R*Math.cos(th);y=0.26*Math.sin(phi);z=R*Math.sin(th)}
            else if(kind===2){const r=Math.sqrt(u)*1.35,arm=(i%3)*Math.PI*2/3,ang=r*3.4+arm;x=Math.cos(ang)*r;y=(Math.sin(i*12.7)*0.08);z=Math.sin(ang)*r}
            else{const ang=a*3,rad=0.45+((i*17)%100)/100*0.5;x=Math.cos(ang)*rad;y=Math.sin(ang)*rad;z=(u*2-1)*2.4}
            out[i*3]=x;out[i*3+1]=y;out[i*3+2]=z;
          }
          return out;
        }
        const forms=[0,1,2,3].map(makeForm);
        let cur=0,prev=0,switchT=performance.now()-3000,yaw=0.4,pitch=0.25,dragX=0,dragY=0,dragging=false,raf=0;
        const gl=cv.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:true});
        let prog=null,uLoc={};
        if(gl){
          const vs=`#version 300 es
            in vec3 aFrom;in vec3 aTo;in float aSeed;
            uniform float uProg,uYaw,uPitch,uTime;
            out float vGlow;out float vSeed;
            mat3 rotY(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
            mat3 rotX(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,-s,0.,s,c);}
            void main(){
              float st=clamp((uProg-aSeed*0.42)/0.58,0.,1.);
              float e=st*st*(3.-2.*st);
              vec3 pos=mix(aFrom,aTo,e);
              float arc=sin(e*3.14159)*0.32;
              pos.y+=arc*cos(aSeed*19.0);
              pos=rotX(uPitch)*rotY(uYaw+uTime*0.22)*pos;
              pos.z+=3.2;
              gl_Position=vec4(pos.x*1.12,pos.y*2.45,pos.z*0.15,pos.z);
              gl_PointSize=clamp(16.0/max(pos.z,0.5),1.5,6.8);
              vGlow=0.45+0.55*sin(uTime*2.0+aSeed*25.0);
              vSeed=aSeed;
            }`;
          const fs=`#version 300 es
            precision highp float;in float vGlow;in float vSeed;out vec4 fragColor;
            void main(){
              vec2 d=gl_PointCoord-0.5;float r=length(d)*2.0;if(r>1.0)discard;
              float core=exp(-r*r*3.8);
              vec3 c=mix(vec3(0.45,0.74,0.96),vec3(0.72,0.92,0.83),vSeed);
              c=mix(c,vec3(0.80,0.49,0.37),smoothstep(0.75,1.0,vSeed));
              fragColor=vec4(c*core*(0.55+0.65*vGlow),core);
            }`;
          const comp=(t,s)=>{const sh=gl.createShader(t);gl.shaderSource(sh,s);gl.compileShader(sh);return gl.getShaderParameter(sh,gl.COMPILE_STATUS)?sh:null};
          const s1=comp(gl.VERTEX_SHADER,vs),s2=comp(gl.FRAGMENT_SHADER,fs);
          if(s1&&s2){
            prog=gl.createProgram();gl.attachShader(prog,s1);gl.attachShader(prog,s2);gl.linkProgram(prog);
            if(gl.getProgramParameter(prog,gl.LINK_STATUS)){
              gl.useProgram(prog);
              const seeds=Float32Array.from({length:COUNT},(_,i)=>((i*0.6180339)%1));
              uLoc.bFrom=gl.createBuffer();uLoc.bTo=gl.createBuffer();const bS=gl.createBuffer();
              gl.bindBuffer(gl.ARRAY_BUFFER,uLoc.bFrom);gl.bufferData(gl.ARRAY_BUFFER,forms[0],gl.DYNAMIC_DRAW);
              const lF=gl.getAttribLocation(prog,'aFrom');gl.enableVertexAttribArray(lF);gl.vertexAttribPointer(lF,3,gl.FLOAT,false,0,0);
              gl.bindBuffer(gl.ARRAY_BUFFER,uLoc.bTo);gl.bufferData(gl.ARRAY_BUFFER,forms[0],gl.DYNAMIC_DRAW);
              const lT=gl.getAttribLocation(prog,'aTo');gl.enableVertexAttribArray(lT);gl.vertexAttribPointer(lT,3,gl.FLOAT,false,0,0);
              gl.bindBuffer(gl.ARRAY_BUFFER,bS);gl.bufferData(gl.ARRAY_BUFFER,seeds,gl.STATIC_DRAW);
              const lS=gl.getAttribLocation(prog,'aSeed');gl.enableVertexAttribArray(lS);gl.vertexAttribPointer(lS,1,gl.FLOAT,false,0,0);
              for(const k of ['uProg','uYaw','uPitch','uTime'])uLoc[k]=gl.getUniformLocation(prog,k);
              gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE);
            }else prog=null;
          }
        }
        const ctx2d=!prog?cv.getContext('2d'):null;
        function upload(){
          if(!prog)return;
          gl.bindBuffer(gl.ARRAY_BUFFER,uLoc.bFrom);gl.bufferData(gl.ARRAY_BUFFER,forms[prev],gl.DYNAMIC_DRAW);
          gl.bindBuffer(gl.ARRAY_BUFFER,uLoc.bTo);gl.bufferData(gl.ARRAY_BUFFER,forms[cur],gl.DYNAMIC_DRAW);
        }
        function tick(now){
          const p=motion.matches?1:clamp((now-switchT)*timeScale()/1900,0,1);
          if(prog){
            gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0.03,0.04,0.06,1);gl.clear(gl.COLOR_BUFFER_BIT);
            gl.useProgram(prog);gl.uniform1f(uLoc.uProg,p);gl.uniform1f(uLoc.uYaw,yaw);gl.uniform1f(uLoc.uPitch,pitch);
            gl.uniform1f(uLoc.uTime,motion.matches?1:now/1000);gl.drawArrays(gl.POINTS,0,COUNT);
          }else if(ctx2d){
            ctx2d.fillStyle='#080a0f';ctx2d.fillRect(0,0,840,360);ctx2d.fillStyle='#b7ead4';
            for(let i=0;i<COUNT;i+=4){
              const x=forms[prev][i*3]+(forms[cur][i*3]-forms[prev][i*3])*p;
              const y=forms[prev][i*3+1]+(forms[cur][i*3+1]-forms[prev][i*3+1])*p;
              ctx2d.fillRect(420+x*160,180+y*130,2,2);
            }
          }
          if(!document.hidden&&(!motion.matches||p<1))raf=requestAnimationFrame(tick);else raf=0;
        }
        function nextForm(){
          prev=cur;cur=(cur+1)%4;switchT=performance.now();upload();
          tag.textContent=names[cur]+' · '+(prog?'WebGL2':'Canvas2D');
          say('粒子变形 → '+names[cur]+'（1.9 s 无积分纯函数飞行）');
          if(!raf)raf=requestAnimationFrame(tick);
        }
        drag(cv,e=>{dragging=true;dragX=e.clientX;dragY=e.clientY},
          e=>{yaw+=(e.clientX-dragX)*0.008;pitch=clamp(pitch+(e.clientY-dragY)*0.006,-1.1,1.1);dragX=e.clientX;dragY=e.clientY},
          ()=>{dragging=false});
        act.onclick=nextForm;upload();raf=requestAnimationFrame(tick);""",
    )

    # 21. Token Monitor: 9919 activity-skyline-3d (Canvas 2D soft-3D, WIDE showcase!)
    demo(
        'token-monitor',
        'activity-skyline-3d',
        '在画布内拖动旋转 3D 水晶活跃天际线，或一键切换等轴/低角度天际线/俯视三机位。零 WebGL 纯 Canvas 2D 投影实现。',
        '独立复现 dashboard/activitySkyline3d.js 的 MIN_PITCH=0.22、MAX_PITCH=1.34、MAX_H=3.55 与四档水晶通透高光。',
        '<div class="sk-wrap"><canvas id="sk-cv" width="660" height="300" aria-label="3D 熏黑水晶活跃天际线"></canvas></div>',
        '切换机位预设',
        '.sk-wrap{width:min(100%,580px);border-radius:18px;overflow:hidden;border:1px solid #2b3544;background:radial-gradient(circle at 50% 40%,#171e29,#0a0d12);box-shadow:0 22px 54px #0008}html.is-card .sk-wrap{width:100%;height:100%;max-width:none;border-radius:0;border:0;box-shadow:none}#sk-cv{display:block;width:100%;height:auto;cursor:grab}html.is-card #sk-cv{height:100%;object-fit:cover}',
        """
        const cv=$('#sk-cv'),ctx=cv.getContext('2d'),W=660,H=300;
        const COLS=24,ROWS=7;
        const bars=Array.from({length:COLS*ROWS},(_,i)=>{
          const c=i%COLS,r=Math.floor(i/COLS);
          const v=Math.abs(Math.sin(c*0.55+r*0.9)*Math.cos(c*0.23-r*0.4));
          return {c:c-COLS/2+.5,r:r-ROWS/2+.5,h:0.4+v*3.15,lvl:Math.min(4,Math.floor(v*4.9))};
        });
        const PAL=[null,['#38574f','#5b9b8b','#b7ead4'],['#2c6278','#49a3b0','#73bdf5'],['#357e6a','#6ec2a5','#b7ead4'],['#804e3b','#cc7c5e','#f4a073']];
        const PRESETS=[{n:'ISO 等轴',yaw:0.32,pitch:0.54},{n:'SKYLINE 天际',yaw:0.20,pitch:0.26},{n:'TOP 俯视',yaw:0.06,pitch:1.18}];
        let pi=0,yaw=0.32,pitch=0.54,ty=0.32,tp=0.54,dragging=false,lx=0,ly=0,raf=0;
        function proj(x,y,z){
          const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
          const rx=x*cy-z*sy,rz=x*sy+z*cy;
          const ry=y*cp-rz*sp,pz=y*sp+rz*cp+28;
          const k=510/pz;return [W/2+rx*k,H/2+48-ry*k,pz];
        }
        function draw(){
          yaw+=(ty-yaw)*(motion.matches?1:0.12);pitch+=(tp-pitch)*(motion.matches?1:0.12);
          ctx.clearRect(0,0,W,H);
          const sorted=bars.map(b=>({...b,d:proj(b.c,0,b.r)[2]})).sort((a,b)=>b.d-a.d);
          for(const b of sorted){
            if(!b.lvl)continue;
            const pal=PAL[b.lvl],s=0.36;
            const p0=proj(b.c-s,0,b.r-s),p1=proj(b.c+s,0,b.r-s),p2=proj(b.c+s,0,b.r+s),p3=proj(b.c-s,0,b.r+s);
            const t0=proj(b.c-s,b.h,b.r-s),t1=proj(b.c+s,b.h,b.r-s),t2=proj(b.c+s,b.h,b.r+s),t3=proj(b.c-s,b.h,b.r+s);
            const poly=(pts,col)=>{ctx.fillStyle=col;ctx.beginPath();pts.forEach((p,i)=>i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]));ctx.closePath();ctx.fill()};
            poly([p3,p2,t2,t3],pal[0]);
            poly([p2,p1,t1,t2],pal[1]);
            poly([t0,t1,t2,t3],pal[2]);
          }
          if(!document.hidden&&(dragging||Math.abs(ty-yaw)+Math.abs(tp-pitch)>0.002))raf=requestAnimationFrame(draw);else raf=0;
        }
        drag(cv,e=>{dragging=true;lx=e.clientX;ly=e.clientY;if(!raf)raf=requestAnimationFrame(draw)},
          e=>{ty+=(e.clientX-lx)*0.009;tp=clamp(tp+(e.clientY-ly)*0.007,0.22,1.34);lx=e.clientX;ly=e.clientY},
          ()=>{dragging=false});
        act.onclick=()=>{pi=(pi+1)%PRESETS.length;ty=PRESETS[pi].yaw;tp=PRESETS[pi].pitch;say('机位切换 → '+PRESETS[pi].n);if(!raf)raf=requestAnimationFrame(draw)};
        raf=requestAnimationFrame(draw);""",
    )

    # 22. Token Monitor: 9920 recap-invite-particle-gather (Canvas 2D hex-lattice glyph)
    demo(
        'token-monitor',
        'recap-invite-particle-gather',
        '点击重播观察 4× 超采样字形晶格微粒在 1800 ms 内带正弦漂移聚拢成形，鼠标划过画布可轻轻吹散邻近粒子。',
        '独立复现 recapInvite.js 的 GATHER_MS=1800 与 4× 离屏字符点阵采样。',
        '<canvas id="ig-cv" width="420" height="170" aria-label="字形粒子聚拢"></canvas>',
        '重播粒子聚拢',
        '#ig-cv{width:min(100%,390px);height:auto;border-radius:16px;background:#090c12;border:1px solid #2b3544;display:block;cursor:crosshair}html.is-card #ig-cv{width:100%;height:100%;max-width:none;border-radius:0;border:0;object-fit:cover}',
        """
        const cv=$('#ig-cv'),ctx=cv.getContext('2d'),words=['2026','RECAP','TOKEN'];
        let wi=0,pts=[],t0=performance.now(),mx=-999,my=-999,raf=0;
        function build(text){
          const off=document.createElement('canvas');off.width=420;off.height=170;
          const o=off.getContext('2d');o.fillStyle='#fff';o.font='900 104px "Inter","Segoe UI",sans-serif';
          o.textAlign='center';o.textBaseline='middle';o.fillText(text,210,88);
          const d=o.getImageData(0,0,420,170).data;pts=[];
          for(let y=6;y<164;y+=6)for(let x=6;x<414;x+=6){
            if(d[(y*420+x)*4+3]>128){
              const rim=d[((y-6)*420+x)*4+3]<128||d[((y+6)*420+x)*4+3]<128||d[(y*420+x-6)*4+3]<128||d[(y*420+x+6)*4+3]<128;
              pts.push({tx:x,ty:y,sx:Math.random()*420,sy:Math.random()*170,delay:Math.random()*0.4,rim});
            }
          }
          t0=performance.now();
        }
        function tick(now){
          const el=(now-t0)*timeScale()/1800;
          ctx.fillStyle='#090c12';ctx.fillRect(0,0,420,170);
          for(const p of pts){
            const u=motion.matches?1:clamp((el-p.delay)/0.6,0,1),e=1-(1-u)**3;
            let x=p.sx+(p.tx-p.sx)*e+Math.sin(now/600+p.ty)*(1-e)*12;
            let y=p.sy+(p.ty-p.sy)*e+Math.cos(now/650+p.tx)*(1-e)*10;
            const dx=x-mx,dy=y-my,dist=Math.hypot(dx,dy);
            if(dist<36&&!motion.matches){const f=(36-dist)/36*18;x+=dx/dist*f;y+=dy/dist*f}
            ctx.fillStyle=p.rim?'#b7ead4':'#73bdf5cc';
            ctx.beginPath();ctx.arc(x,y,p.rim?2.2:1.5,0,Math.PI*2);ctx.fill();
          }
          if(!document.hidden&&!motion.matches)raf=requestAnimationFrame(tick);else raf=0;
        }
        cv.onpointermove=e=>{const r=cv.getBoundingClientRect();mx=(e.clientX-r.left)/r.width*420;my=(e.clientY-r.top)/r.height*170};
        cv.onpointerleave=()=>{mx=my=-999};
        act.onclick=()=>{wi=(wi+1)%words.length;build(words[wi]);say('1800 ms 字形晶格聚拢 → '+words[wi]);if(!raf)raf=requestAnimationFrame(tick)};
        build(words[0]);raf=requestAnimationFrame(tick);""",
    )

    # 23. Token Monitor: 9921 quota-reset-and-ghost-drain (WAAPI synchronized refill)
    demo(
        'token-monitor',
        'quota-reset-and-ghost-drain',
        '点击模拟消耗观察滞后收拢的幽灵残影条；点击周期重置体验多行同步 900+7Δ ms 平滑回满并在落地前 252 ms 点亮辉光。',
        '独立复现 resetMotion.js（FULL_PERCENT=99.5、slope=7）与 resetAnimator.js（GLOW_MS=700、GLOW_LEAD_MS=252）。',
        '<div class="sample qr-list"><div class="qr-row"><div class="row"><b>Claude 5h</b><span id="q0t">42%</span></div><div class="qr-tr"><i id="q0g" class="qr-g"></i><i id="q0f" class="qr-f" style="background:#cc7c5e"></i><em id="q0s"></em></div></div><div class="qr-row"><div class="row"><b>Codex Week</b><span id="q1t">24%</span></div><div class="qr-tr"><i id="q1g" class="qr-g"></i><i id="q1f" class="qr-f" style="background:#49a3b0"></i><em id="q1s"></em></div></div></div>',
        '周期重置回满',
        """
        .qr-list{width:min(100%,380px);display:grid;gap:16px}
        .qr-row{display:grid;gap:6px;font-variant-numeric:tabular-nums}
        .qr-tr{position:relative;height:10px;border-radius:999px;background:#252936;overflow:hidden}
        .qr-f,.qr-g{position:absolute;inset:0;transform-origin:left center;border-radius:999px}
        .qr-g{background:#ffffff44;transition:transform 480ms ease-out 140ms}
        .qr-f{transition:transform 260ms ease-out}
        .qr-tr em{position:absolute;inset:0;background:linear-gradient(90deg,transparent,#ffffff99,transparent);transform:translateX(-100%);pointer-events:none}""",
        """
        let vals=[42,24];
        function paint(){
          vals.forEach((v,i)=>{
            $('#q'+i+'t').textContent=Math.round(v)+'%';
            $('#q'+i+'f').style.transform=`scaleX(${v/100})`;
            $('#q'+i+'g').style.transform=`scaleX(${v/100})`;
          });
        }
        $('#qr-drain').onclick=()=>{
          vals=vals.map(v=>Math.max(8,v-18));paint();
          say('模拟消耗 −18% · 幽灵残影条滞后 140 ms 收拢');
        };
        act.onclick=()=>{
          const maxDelta=Math.max(...vals.map(v=>100-v));
          const dur=Math.round(900+maxDelta*7);
          const lead=Math.max(0,dur-252);
          vals=[100,100];
          [0,1].forEach(i=>{
            const f=$('#q'+i+'f'),g=$('#q'+i+'g'),s=$('#q'+i+'s');
            f.style.transition=`transform ${ms(dur)}ms cubic-bezier(.333,.667,.667,1)`;
            g.style.transition=`transform ${ms(dur)}ms cubic-bezier(.333,.667,.667,1)`;
            $('#q'+i+'t').textContent='100%';f.style.transform='scaleX(1)';g.style.transform='scaleX(1)';
            if(!motion.matches)s.animate([{transform:'translateX(-100%)'},{transform:'translateX(100%)'}],{duration:700,delay:lead,easing:'ease-out'});
          });
          say(`同步回满（${dur} ms）· 落地前 252 ms 点亮 700 ms 完成辉光`);
        };
        paint();""",
        '<button id="qr-drain">模拟消耗</button>',
    )

    # 24. Token Monitor: 9922 pointer-drag-reorder-engine (3-mode drag solver, WIDE showcase!)
    demo(
        'token-monitor',
        'pointer-drag-reorder-engine',
        '切换纵向 / 横向 / 折行网格三模式，直接拖动卡片完成无抖动排序，支持按钮一键洗牌。',
        '独立复现 rowDragController.js 的 DEFAULT_DRAG_THRESHOLD=4 px 激活门槛与三模式（y / x / grid）统一拖拽排序。',
        '<div id="dr-list" class="dr-list grid"></div>',
        '随机洗牌',
        """
        .dr-list{width:min(100%,540px);gap:10px;user-select:none;touch-action:none}
        .dr-list.grid{display:grid;grid-template-columns:repeat(3,1fr)}
        .dr-list.x{display:flex;overflow-x:auto;padding-bottom:4px}
        .dr-list.y{display:grid;grid-template-columns:1fr;width:min(100%,320px)}
        .dr-card{padding:14px 16px;border-radius:12px;background:#1d202b;border:1px solid #32384a;color:#eef2fa;display:flex;align-items:center;justify-content:space-between;gap:8px;cursor:grab;font-weight:600;transition:transform 180ms cubic-bezier(.22,1,.36,1),border-color 140ms}
        .dr-card:hover{border-color:#b7ead466}
        .dr-card.dragging{opacity:.72;border-color:#b7ead4;transform:scale(1.04);z-index:5}
        .dr-dot{width:8px;height:8px;border-radius:50%;flex:none}""",
        """
        const list=$('#dr-list'),sel=$('#dr-mode');
        let items=[{id:'cc',n:'Claude',c:'#cc7c5e'},{id:'cx',n:'Codex',c:'#49a3b0'},{id:'cu',n:'Cursor',c:'#73bdf5'},{id:'gm',n:'Gemini',c:'#b7ead4'},{id:'ds',n:'DeepSeek',c:'#b394f4'},{id:'ag',n:'Workbench',c:'#f1d973'}];
        let draggingId=null;
        function render(){
          list.replaceChildren();
          items.forEach((it,i)=>{
            const el=document.createElement('div');el.className='dr-card';el.dataset.id=it.id;
            el.innerHTML=`<span style="display:flex;align-items:center;gap:8px"><i class="dr-dot" style="background:${it.c}"></i>${it.n}</span><small style="color:#7d869a">${i+1}</small>`;
            el.draggable=true;
            el.ondragstart=()=>{draggingId=it.id;el.classList.add('dragging')};
            el.ondragend=()=>{draggingId=null;el.classList.remove('dragging');say('已提交新顺序 · '+items.map(x=>x.n).join(' → '))};
            el.ondragover=e=>{
              e.preventDefault();if(!draggingId||draggingId===it.id)return;
              const a=items.findIndex(x=>x.id===draggingId),b=items.findIndex(x=>x.id===it.id);
              const [m]=items.splice(a,1);items.splice(b,0,m);render();
            };
            list.append(el);
          });
        }
        sel.onchange=()=>{list.className='dr-list '+sel.value;say('模式切换 → '+sel.options[sel.selectedIndex].text)};
        act.onclick=()=>{items.sort(()=>Math.random()-0.5);render();say('已随机洗牌 · '+items.map(x=>x.n).join(' → '))};
        render();""",
        '<select id="dr-mode" aria-label="排序轴模式"><option value="grid">折行网格</option><option value="x">横向条带</option><option value="y">纵向列表</option></select>',
    )
