"""Expansion interactive demos (part A): Cherry Mobile, Mihon, Cherry Desktop, DroidDeck, Uiverse Galaxy."""


def register(demo):
    # 1. Cherry Studio Mobile: 1619 bottom-tab-loupe-shader (WebGL2 GLSL)
    demo(
        'cherry-studio-app',
        'bottom-tab-loupe-shader',
        '拖动液态玻璃放大镜滑过标签栏或点击任意导航项，观察 WebGL2 实时光学折射畸变与 RGB 色散边缘。',
        '独立 WebGL2 GLSL ES 3.00 片元着色器重建底部标签栏胶囊放大镜光学折射（无 WebGL2 自动回退 Canvas 2D）；未调用 Skia RuntimeShader。',
        """<div class="lp-wrap">
          <canvas id="lp-gl" width="760" height="170" aria-hidden="true"></canvas>
          <div id="lp-tabs" class="lp-tabs" role="tablist" aria-label="底部导航">
            <button type="button" role="tab" aria-selected="true" data-i="0">对话</button>
            <button type="button" role="tab" aria-selected="false" data-i="1">助手</button>
            <button type="button" role="tab" aria-selected="false" data-i="2">知识库</button>
            <button type="button" role="tab" aria-selected="false" data-i="3">设置</button>
          </div>
          <div id="lp-lens" class="lp-lens" aria-hidden="true"></div>
        </div>""",
        '切换下一标签',
        """
        .lp-wrap{position:relative;width:min(100%,390px);height:86px;border-radius:43px;overflow:hidden;border:1px solid #ffffff26;background:#10131a;box-shadow:0 20px 44px #0007;user-select:none;touch-action:none}
        #lp-gl{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none}
        .lp-tabs{position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,1fr);height:100%;padding:0 12px}
        .lp-tabs button{border:0;background:transparent;color:#9da8bd;font-size:13.5px;font-weight:650;min-height:0;border-radius:32px;transition:color 180ms,transform 200ms}
        .lp-tabs button:hover:enabled{background:transparent;color:#e8eef8}
        .lp-tabs button[aria-selected=true]{color:#ffffff;transform:scale(1.06)}
        .lp-lens{position:absolute;top:11px;left:0;width:90px;height:64px;border-radius:32px;border:1.25px solid #ffffff77;box-shadow:inset 0 1px 0 #ffffff99,inset 0 -2px 8px #34d39955,0 6px 18px #0006;pointer-events:none;z-index:1}""",
        """
        const wrap=$('.lp-wrap'),cv=$('#lp-gl'),lens=$('#lp-lens'),tabs=all('#lp-tabs button');
        let idx=0,pos=0,target=0,vel=0,dragging=false,raf=0,last=performance.now();
        const gl=cv.getContext('webgl2',{alpha:false,antialias:true,preserveDrawingBuffer:true});
        let prog=null,uTime,uPos,uVel;
        if(gl){
          const vs=`#version 300 es
            in vec2 p;out vec2 vUv;void main(){vUv=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
          const fs=`#version 300 es
            precision highp float;in vec2 vUv;out vec4 fragColor;
            uniform float uTime,uPos,uVel;
            vec3 bg(vec2 uv,float t){
              vec3 c1=vec3(0.055,0.068,0.095);
              vec3 c2=vec3(0.06,0.29,0.24);
              vec3 c3=vec3(0.16,0.23,0.48);
              float w=sin(uv.x*7.5-t*0.9)*0.5+0.5;
              float w2=cos(uv.x*4.2+uv.y*5.0+t*0.6)*0.5+0.5;
              vec3 col=mix(c1,c2,smoothstep(0.2,0.95,w)*0.55);
              col=mix(col,c3,smoothstep(0.3,1.0,w2)*0.45);
              float grid=smoothstep(0.92,1.0,sin(uv.x*64.0))*0.06;
              return col+grid;
            }
            float sdRound(vec2 p,vec2 b,float r){vec2 d=abs(p)-b+r;return length(max(d,0.))+min(max(d.x,d.y),0.)-r;}
            void main(){
              vec2 uv=vec2(vUv.x,1.0-vUv.y);
              vec3 col=bg(uv,uTime);
              vec2 asp=vec2(4.47,1.0);
              vec2 p=(uv-vec2(uPos,0.5))*asp;
              float d=sdRound(p,vec2(0.50+min(abs(uVel)*0.12,0.14),0.36),0.36);
              if(d<0.04){
                float inLens=smoothstep(0.015,-0.012,d);
                float edge=smoothstep(-0.22,0.0,d);
                vec2 n=normalize(p+vec2(1e-4))*edge;
                float rf=0.055;
                vec3 refr=vec3(
                  bg(clamp(uv-n*(rf*1.45),0.002,0.998),uTime).r,
                  bg(clamp(uv-n*rf,0.002,0.998),uTime).g,
                  bg(clamp(uv-n*(rf*0.60),0.002,0.998),uTime).b
                );
                float rim=pow(edge,2.2);
                vec3 glass=refr*1.28+vec3(0.75,0.96,0.90)*(rim*0.36+0.08);
                col=mix(col,glass,inLens);
              }
              fragColor=vec4(col,1.0);
            }`;
          const comp=(t,s)=>{const sh=gl.createShader(t);gl.shaderSource(sh,s);gl.compileShader(sh);return gl.getShaderParameter(sh,gl.COMPILE_STATUS)?sh:null};
          const s1=comp(gl.VERTEX_SHADER,vs),s2=comp(gl.FRAGMENT_SHADER,fs);
          if(s1&&s2){
            prog=gl.createProgram();gl.attachShader(prog,s1);gl.attachShader(prog,s2);gl.linkProgram(prog);
            if(gl.getProgramParameter(prog,gl.LINK_STATUS)){
              const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
              const l=gl.getAttribLocation(prog,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
              uTime=gl.getUniformLocation(prog,'uTime');uPos=gl.getUniformLocation(prog,'uPos');uVel=gl.getUniformLocation(prog,'uVel');
            }else prog=null;
          }
        }
        const ctx2d=!prog?cv.getContext('2d'):null;
        function slotCenter(i){const w=wrap.clientWidth-24;return (12+(i+0.5)*w/4)/wrap.clientWidth}
        function render(now){
          const dt=Math.min(0.032,(now-last)/1000);last=now;
          if(!dragging){
            if(motion.matches){pos=target;vel=0}
            else{
              const w=14,a=w*w*(target-pos)-2*0.72*w*vel;
              vel+=a*dt;pos+=vel*dt;
            }
          }
          const W=wrap.clientWidth||390;
          const lx=pos*W-lens.offsetWidth/2;
          lens.style.transform=`translateX(${lx.toFixed(1)}px) scaleX(${(1+Math.min(Math.abs(vel)*0.18,0.16)).toFixed(3)})`;
          if(prog){
            gl.viewport(0,0,cv.width,cv.height);gl.useProgram(prog);
            gl.uniform1f(uTime,motion.matches?1.2:now/1000);gl.uniform1f(uPos,pos);gl.uniform1f(uVel,vel);
            gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
          }else if(ctx2d){
            const g=ctx2d.createLinearGradient(0,0,760,0);g.addColorStop(0,'#122026');g.addColorStop(.5,'#153f35');g.addColorStop(1,'#1e2948');
            ctx2d.fillStyle=g;ctx2d.fillRect(0,0,760,170);
          }
          if(!document.hidden&&(!motion.matches||Math.abs(pos-target)>0.001))raf=requestAnimationFrame(render);else raf=0;
        }
        function select(i){
          idx=i;target=slotCenter(i);
          tabs.forEach((b,k)=>b.setAttribute('aria-selected',String(k===i)));
          say('放大镜移至「'+tabs[i].textContent+'」· WebGL2 折射与 RGB 色散');
          if(!raf){last=performance.now();raf=requestAnimationFrame(render)}
        }
        tabs.forEach((b,i)=>b.onclick=()=>select(i));
        drag(wrap,e=>{dragging=true;vel=0;const r=wrap.getBoundingClientRect();pos=clamp((e.clientX-r.left)/r.width,0.12,0.88)},
          e=>{const r=wrap.getBoundingClientRect(),nx=clamp((e.clientX-r.left)/r.width,0.12,0.88);vel=(nx-pos)*35;pos=nx;if(!raf)render(performance.now())},
          ()=>{dragging=false;select(clamp(Math.floor(pos*4),0,3))});
        act.onclick=()=>select((idx+1)%4);
        pos=target=slotCenter(0);raf=requestAnimationFrame(render);""",
    )

    # 2. Cherry Studio Mobile: 1620 dot-matrix-loaders (Canvas 2D)
    demo(
        'cherry-studio-app',
        'dot-matrix-loaders',
        '切换三套 5×5 数学点阵波形（Square19 Lissajous / Square20 周界扭转 / PrismSweep 棱镜扫光）或暂停检视单帧。',
        '独立复现 dot-matrix-square-19 (1700 ms)、square-20 (1600 ms) 与 prism-sweep (1400 ms) 三套 5×5 程序化加载器。',
        '<div class="dm-wrap"><canvas id="dm-cv" width="280" height="280" role="status" aria-label="点阵加载动画"></canvas></div>',
        '暂停',
        '.dm-wrap{display:grid;place-items:center;padding:18px;border-radius:20px;background:#101218;border:1px solid #2b303f;box-shadow:0 16px 40px #0006}#dm-cv{width:140px;height:140px;display:block}',
        """
        const cv=$('#dm-cv'),ctx=cv.getContext('2d'),sel=$('#dm-mode');
        const PERIOD={s19:1700,s20:1600,prism:1400};
        let running=true,t0=performance.now(),pausedAt=0,raf=0;
        function draw(now){
          const mode=sel.value,p=motion.matches?0.32:(((now-t0)*timeScale())%PERIOD[mode])/PERIOD[mode];
          ctx.clearRect(0,0,280,280);
          for(let r=0;r<5;r++)for(let c=0;c<5;c++){
            let v=0.15,hue=158;
            if(mode==='s19'){
              const tx=2+1.8*Math.sin(p*Math.PI*2*2),ty=2+1.8*Math.sin(p*Math.PI*2*3+Math.PI/2);
              v=Math.max(0.1,1-Math.hypot(c-tx,r-ty)/2.1);hue=156;
            }else if(mode==='s20'){
              const ang=Math.atan2(r-2,c-2),ring=Math.max(Math.abs(c-2),Math.abs(r-2))/2;
              v=0.12+0.88*Math.max(0,Math.cos(ang-p*Math.PI*2+ring*1.4));hue=168;
            }else{
              const diag=(c+r)/8;const dist=Math.abs(((p*1.4-0.2)-diag));
              v=Math.max(0.1,1-dist*3.4);hue=145+diag*150;
            }
            const x=34+c*53,y=34+r*53,rad=9+v*11;
            ctx.fillStyle=`hsla(${hue},78%,64%,${(0.14+v*0.86).toFixed(3)})`;
            ctx.beginPath();ctx.roundRect(x-rad,y-rad,rad*2,rad*2,5);ctx.fill();
          }
          if(running&&!motion.matches&&!document.hidden)raf=requestAnimationFrame(draw);else raf=0;
        }
        sel.onchange=()=>{say('已切至 '+sel.options[sel.selectedIndex].text);if(!raf)draw(performance.now())};
        act.onclick=()=>{
          running=!running;act.textContent=running?'暂停':'继续';
          if(!running){pausedAt=performance.now();cancelAnimationFrame(raf);raf=0;say('已暂停当前帧')}
          else{t0+=performance.now()-pausedAt;raf=requestAnimationFrame(draw);say('继续播放')}
        };
        raf=requestAnimationFrame(draw);""",
        '<select id="dm-mode" aria-label="点阵模式"><option value="s19">Square19 · 1700ms</option><option value="s20">Square20 · 1600ms</option><option value="prism">PrismSweep · 1400ms</option></select>',
    )

    # 3. Mihon: 2619 chapter-download-wavy (Canvas 2D)
    demo(
        'mihon',
        'chapter-download-wavy',
        '点击波浪下载徽章在「未下载 → 排队(振幅0) → 下载中(振幅0.6) → 完成 → 错误」间切换，对比静止排队与波动传输。',
        '独立复现 ChapterDownloadIndicator.kt 的 26 dp 指示环、7 dp 波长与 0 / 0.6f 振幅差异；外部 Material3 Expressive 细节按近似曲线演示。',
        '<div class="sample row"><div><small>第 24 话 · 离线缓存</small><h3 id="dl-title">排队等待中</h3></div><button id="dl-btn" type="button" aria-label="切换下载状态"><canvas id="dl-cv" width="96" height="96"></canvas></button></div>',
        '切换下载状态',
        '#dl-btn{width:64px;height:64px;min-height:0;padding:0;border-radius:50%;border:1px solid #303647;background:#141720}#dl-cv{width:48px;height:48px;display:block}',
        """
        const cv=$('#dl-cv'),ctx=cv.getContext('2d'),states=['idle','queue','active','done','error'];
        const labels={idle:'未下载',queue:'排队等待（振幅 0）',active:'活跃下载（振幅 0.6）',done:'已下载完成',error:'下载出错 · 点击重试'};
        let si=2,prog=0.58,phase=0,raf=0;
        function draw(){
          const st=states[si];ctx.clearRect(0,0,96,96);
          const cx=48,cy=48,r=30;
          if(st==='idle'){
            ctx.strokeStyle='#60a5fa';ctx.lineWidth=4.5;ctx.beginPath();ctx.arc(cx,cy,r,0,Math.PI*2);ctx.stroke();
            ctx.fillStyle='#60a5fa';ctx.beginPath();ctx.moveTo(48,30);ctx.lineTo(48,58);ctx.stroke();
            ctx.beginPath();ctx.moveTo(37,48);ctx.lineTo(48,60);ctx.lineTo(59,48);ctx.stroke();
          }else if(st==='done'){
            ctx.fillStyle='#60a5fa';ctx.beginPath();ctx.arc(cx,cy,32,0,Math.PI*2);ctx.fill();
            ctx.strokeStyle='#0d111a';ctx.lineWidth=6;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(34,48);ctx.lineTo(44,58);ctx.lineTo(63,38);ctx.stroke();
          }else if(st==='error'){
            ctx.strokeStyle='#f87171';ctx.lineWidth=5;ctx.beginPath();ctx.arc(cx,cy,30,0,Math.PI*2);ctx.stroke();
            ctx.fillStyle='#f87171';ctx.fillRect(45,30,6,22);ctx.fillRect(45,58,6,6);
          }else{
            const amp=st==='active'&&!motion.matches?4.2:0;
            ctx.strokeStyle='rgba(96,165,250,.22)';ctx.lineWidth=5;ctx.beginPath();ctx.arc(cx,cy,r,0,Math.PI*2);ctx.stroke();
            const span=st==='queue'?Math.PI*1.1:Math.PI*2*prog;
            const start=st==='queue'?phase*0.8:-Math.PI/2;
            ctx.strokeStyle='#60a5fa';ctx.lineWidth=5;ctx.lineCap='round';ctx.beginPath();
            const steps=72;
            for(let i=0;i<=steps;i++){
              const u=i/steps,ang=start+span*u;
              const w=amp*Math.sin(u*span*4.5-phase*4);
              const px=cx+(r+w)*Math.cos(ang),py=cy+(r+w)*Math.sin(ang);
              i?ctx.lineTo(px,py):ctx.moveTo(px,py);
            }
            ctx.stroke();
            ctx.fillStyle='#dbeafe';ctx.font='700 18px ui-monospace,Consolas,monospace';ctx.textAlign='center';ctx.textBaseline='middle';
            ctx.fillText(st==='queue'?'…':Math.round(prog*100),cx,cy+1);
          }
          if((st==='queue'||st==='active')&&!motion.matches&&!document.hidden){
            phase+=0.05*timeScale();if(st==='active')prog=(prog+0.002)%1;
            raf=requestAnimationFrame(draw);
          }else raf=0;
        }
        function next(){si=(si+1)%states.length;$('#dl-title').textContent=labels[states[si]];say(labels[states[si]]);cancelAnimationFrame(raf);draw()}
        $('#dl-btn').onclick=act.onclick=next;
        $('#dl-title').textContent=labels[states[si]];draw();""",
    )

    # 4. Mihon: 2620 nav-avd-morph (SVG/WAAPI)
    demo(
        'mihon',
        'nav-avd-morph',
        '点击任意图标或“重播全部”，观察 ±45° 反向旋转折叠箭头（300 ms）、三圆点 67 ms 错峰弹跳与双轨旋转图标。',
        '独立 SVG/WAAPI 复现 animated_caret_flip.xml（300 ms ±45°）、animated_more_enter.xml（83 ms 起 67 ms 错峰波浪）与旋转过冲导航图标。',
        """<div class="avd-row">
          <button id="avd-caret" class="avd-tile" type="button" aria-label="折叠箭头">
            <svg viewBox="0 0 24 24" width="42" height="42"><g id="c-grp"><rect id="c-l" x="5" y="10.5" width="9" height="3" rx="1.5" fill="#60a5fa"/><rect id="c-r" x="10" y="10.5" width="9" height="3" rx="1.5" fill="#93c5fd"/></g></svg>
            <small>Caret ±45°</small>
          </button>
          <button id="avd-more" class="avd-tile" type="button" aria-label="三圆点波浪">
            <svg viewBox="0 0 60 32" width="54" height="32"><circle class="md" cx="14" cy="18" r="4.5" fill="#60a5fa"/><circle class="md" cx="30" cy="18" r="4.5" fill="#93c5fd"/><circle class="md" cx="46" cy="18" r="4.5" fill="#bfdbfe"/></svg>
            <small>67ms 错峰</small>
          </button>
          <button id="avd-spin" class="avd-tile" type="button" aria-label="双轨旋转">
            <svg viewBox="0 0 24 24" width="40" height="40"><g id="sp-g" style="transform-origin:12px 12px"><circle cx="12" cy="12" r="8" fill="none" stroke="#60a5fa" stroke-width="2.2"/><polygon points="12,6 15,12 12,18 9,12" fill="#93c5fd"/></g></svg>
            <small>600ms 过冲</small>
          </button>
        </div>""",
        '重播全部三轨',
        """
        .avd-row{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}
        .avd-tile{width:104px;height:104px;flex-direction:column;gap:8px;border-radius:16px;background:#191c26;border:1px solid #2d3345}
        .avd-tile small{font-size:11px;color:#97a2b8}
        #c-l{transform-origin:12px 12px;transform:rotate(45deg);transition:transform 300ms cubic-bezier(.4,0,.2,1)}
        #c-r{transform-origin:12px 12px;transform:rotate(-45deg);transition:transform 300ms cubic-bezier(.4,0,.2,1)}
        #avd-caret.up #c-l{transform:rotate(-45deg)}#avd-caret.up #c-r{transform:rotate(45deg)}""",
        """
        let up=false;
        function flipCaret(){up=!up;$('#avd-caret').classList.toggle('up',up);say('折叠箭头反向旋转 ±45°（300 ms）')}
        function bounceMore(){
          all('.md').forEach((d,i)=>{
            if(motion.matches)return;
            d.animate([{transform:'translateY(0)'},{transform:'translateY(-9px)',offset:.34},{transform:'translateY(3px)',offset:.72},{transform:'translateY(0)'}],
              {duration:360,delay:i*67,easing:'cubic-bezier(.5,0,.5,1)'});
          });say('三圆点波浪（左/中/右错峰 67 ms）');
        }
        function spinNav(){
          if(motion.matches)return;
          $('#sp-g').animate([{transform:'rotate(-360deg) scale(.84)'},{transform:'rotate(0deg) scale(1)'}],{duration:600,easing:'cubic-bezier(.25,1.4,.45,1)'});
          say('导航图标 600 ms 过冲旋转');
        }
        $('#avd-caret').onclick=flipCaret;$('#avd-more').onclick=bounceMore;$('#avd-spin').onclick=spinNav;
        act.onclick=()=>{flipCaret();bounceMore();spinNav();say('三轨矢量变形同步触发')};""",
    )

    # 5. Cherry Studio Desktop: 3619 browser-cursor-spring (Canvas/SVG 8 analytic springs)
    demo(
        'cherry-studio',
        'browser-cursor-spring',
        '点击画板内任意位置或点自动巡航，观察 8 枚闭式阻尼弹簧驱动的智能光标沿三次弧线飞行、速度拉伸与抵达脉冲。',
        '独立复现 BrowserCursorAnimation.ts 的闭式欠阻尼解析弹簧求解器（response 0.13 / damping 0.85），避免掉帧失稳。',
        '<div id="bc-pad" class="bc-pad" role="button" tabindex="0" aria-label="点击目标点让 AI 指针飞往"><div class="bc-t" style="left:18%;top:26%"></div><div class="bc-t" style="left:78%;top:30%"></div><div class="bc-t" style="left:52%;top:76%"></div><svg id="bc-trail" viewBox="0 0 380 210" preserveAspectRatio="none"><path id="bc-p" fill="none" stroke="#818cf855" stroke-width="1.6" stroke-dasharray="4 4"/></svg><div id="bc-cur" class="bc-cur"></div></div>',
        '巡航下一目标',
        """
        .bc-pad{position:relative;width:min(100%,380px);height:210px;border-radius:16px;background:radial-gradient(#ffffff10 1px,transparent 1px) 0 0/18px 18px,#12141c;border:1px solid #2e3242;overflow:hidden;cursor:crosshair}
        .bc-t{position:absolute;width:14px;height:14px;border-radius:50%;border:2px solid #9aa5be;translate:-50% -50%;pointer-events:none}
        #bc-trail{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
        .bc-cur{position:absolute;left:0;top:0;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:4px 12px 12px 12px;background:#f4f6fa;border:2px solid #6366f1;box-shadow:0 0 18px #818cf8aa;pointer-events:none;will-change:transform}""",
        """
        class Spr{
          constructor(v,r=.13,z=.85){this.v=this.t=v;this.vel=0;this.r=r;this.z=z}
          step(dt){
            const w=2*Math.PI/this.r,d=this.z*w,wd=w*Math.sqrt(1-this.z*this.z),off=this.v-this.t;
            const b=(this.vel+d*off)/wd,e=Math.exp(-d*dt),s=Math.sin(wd*dt),c=Math.cos(wd*dt);
            this.v=this.t+e*(off*c+b*s);this.vel=e*((b*wd-d*off)*c-(off*wd+d*b)*s);
          }
        }
        const pad=$('#bc-pad'),cur=$('#bc-cur'),pathEl=$('#bc-p');
        const sx=new Spr(70,.1,.85),sy=new Spr(55,.1,.85),rot=new Spr(0,.17,.85),str=new Spr(0,.13,.85);
        const stops=[[70,55],[296,63],[198,160],[92,152]];let si=0,raf=0,last=performance.now();
        function flyTo(tx,ty){
          const fx=sx.v,fy=sy.v,mx=(fx+tx)/2,my=(fy+ty)/2-Math.min(48,Math.hypot(tx-fx,ty-fy)*.25);
          pathEl.setAttribute('d',`M${fx.toFixed(1)},${fy.toFixed(1)} Q${mx.toFixed(1)},${my.toFixed(1)} ${tx.toFixed(1)},${ty.toFixed(1)}`);
          sx.t=tx;sy.t=ty;rot.t=Math.atan2(ty-fy,tx-fx)*180/Math.PI;str.t=0.45;
          if(motion.matches){sx.v=tx;sy.v=ty;rot.v=0;str.v=0;cur.style.transform=`translate(${tx}px,${ty}px)`;return}
          if(!raf){last=performance.now();raf=requestAnimationFrame(tick)}
          say(`飞往 (${Math.round(tx)}, ${Math.round(ty)}) · 8 弹簧解析阻尼`);
        }
        function tick(now){
          const dt=Math.min(0.032,(now-last)/1000)*timeScale();last=now;
          sx.step(dt);sy.step(dt);rot.step(dt);
          str.t=Math.min(0.45,Math.hypot(sx.vel,sy.vel)/1200);str.step(dt);
          cur.style.transform=`translate(${sx.v.toFixed(1)}px,${sy.v.toFixed(1)}px) rotate(${rot.v.toFixed(1)}deg) scale(${(1+str.v*.55).toFixed(3)},${(1-str.v*.28).toFixed(3)})`;
          const err=Math.abs(sx.v-sx.t)+Math.abs(sy.v-sy.t)+Math.abs(sx.vel)+Math.abs(sy.vel);
          if(err>0.4&&!motion.matches)raf=requestAnimationFrame(tick);else{raf=0;cur.animate([{scale:'1'},{scale:'.82'},{scale:'1.08'},{scale:'1'}],{duration:220})}
        }
        pad.onclick=e=>{const r=pad.getBoundingClientRect();flyTo((e.clientX-r.left)/r.width*380,(e.clientY-r.top)/r.height*210)};
        act.onclick=()=>{si=(si+1)%stops.length;flyTo(...stops[si])};
        flyTo(...stops[0]);""",
    )

    # 6. Cherry Studio Desktop: 3620 painting-skeleton-reveal (Canvas 2D + REAL photo!)
    demo(
        'cherry-studio',
        'painting-skeleton-reveal',
        '点击重播观察最多 256 格圆角骨架块闪烁占位、采样实拍山景色值、闭合缝隙并错峰溶解显现完整照片。',
        '独立复现 PaintingSkeletonSurface.tsx 的 MAX_GRID_CELLS=256、BLINK_DURATION_MS=2000 与 CELL_FADE_DURATION_MS=600；使用本地实拍图 assets/demo-images/mountain-sunset.jpg。',
        '<div class="ps-box"><img id="ps-img" src="../../../../../assets/demo-images/mountain-sunset.jpg" alt="落日雪山"><canvas id="ps-cv" width="360" height="225"></canvas></div>',
        '重播溶解显现',
        '.ps-box{position:relative;width:min(100%,360px);aspect-ratio:16/10;border-radius:16px;overflow:hidden;border:1px solid #ffffff1c;background:#12141b}.ps-box img,.ps-box canvas{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover}',
        """
        const img=$('#ps-img'),cv=$('#ps-cv'),ctx=cv.getContext('2d');
        const COLS=16,ROWS=10,N=COLS*ROWS;
        const cells=Array.from({length:N},(_,i)=>({c:i%COLS,r:Math.floor(i/COLS),phase:(i*37%100)/100,delay:((Math.sin(i*12.9898)*43758.5453)%1+1)%1*0.42,rgb:[42,46,58]}));
        let start=performance.now(),raf=0;
        function samplePhoto(){
          if(!img.complete||!img.naturalWidth)return;
          const off=document.createElement('canvas');off.width=COLS;off.height=ROWS;
          const octx=off.getContext('2d');octx.drawImage(img,0,0,COLS,ROWS);
          const d=octx.getImageData(0,0,COLS,ROWS).data;
          for(let i=0;i<N;i++)cells[i].rgb=[d[i*4],d[i*4+1],d[i*4+2]];
        }
        function tick(now){
          if(motion.matches){ctx.clearRect(0,0,360,225);img.style.opacity='1';say('减少动态 · 直接显示实拍图片');return}
          const t=((now-start)*timeScale())/1000;
          const W=cv.width,H=cv.height,pw=W/COLS,ph=H/ROWS;
          ctx.clearRect(0,0,W,H);
          const showImg=t>0.9;
          img.style.opacity=showImg?String(clamp((t-0.9)/0.6,0,1)):'0';
          if(t<0.9){
            ctx.fillStyle='#14161e';ctx.fillRect(0,0,W,H);
            for(const cl of cells){
              const a=0.22+0.42*(0.5+0.5*Math.sin(t*3.14+cl.phase*6.28));
              ctx.fillStyle=`rgba(148,163,184,${a.toFixed(2)})`;
              ctx.beginPath();ctx.roundRect(cl.c*pw+2.5,cl.r*ph+2.5,pw-5,ph-5,3);ctx.fill();
            }
          }else{
            const ft=t-0.9;
            for(const cl of cells){
              const u=clamp((ft-cl.delay)/0.6,0,1);
              if(u>=1)continue;
              const gap=2.5*(1-clamp(ft/0.25,0,1));
              ctx.fillStyle=`rgba(${cl.rgb[0]},${cl.rgb[1]},${cl.rgb[2]},${(1-u).toFixed(3)})`;
              ctx.beginPath();ctx.roundRect(cl.c*pw+gap,cl.r*ph+gap,pw-gap*2,ph-gap*2,3*(1-u));ctx.fill();
            }
          }
          if(t<2.1&&!document.hidden)raf=requestAnimationFrame(tick);else{ctx.clearRect(0,0,W,H);img.style.opacity='1';raf=0;say('马赛克溶解显现完成')}
        }
        function replay(){samplePhoto();cancelAnimationFrame(raf);start=performance.now();img.style.opacity='0';say('闪烁占位 → 色块取样 → 600 ms 错峰溶解');raf=requestAnimationFrame(tick)}
        img.onload=replay;act.onclick=replay;if(img.complete)replay();""",
    )

    # 7. DroidDeck: 4621 frost-freeze-thaw (Canvas 2D wide showcase!)
    demo(
        'droiddeck',
        'frost-freeze-thaw',
        '点击冻结/解冻按钮，观察卡片缩至 0.82× 并生长 34 枚分形冰晶，解冻瞬间碎裂为 46 片受重力旋转的冰渣崩落。',
        '独立复现 SessionFrost.kt 的 CRYSTALS=34、SHARDS=46、FROST_CARD_SCALE=0.82f 与冷色矩阵滤镜；背景使用本地游戏插画 dusk-valley.jpg。',
        '<div class="fr-wrap"><img id="fr-img" src="../../../../../assets/demo-images/dusk-valley.jpg" alt="暮色山谷"><canvas id="fr-cv" width="600" height="290"></canvas><span id="fr-badge" class="fr-badge">RUNNING</span></div>',
        '冻结会话',
        """
        .fr-wrap{position:relative;width:min(100%,560px);aspect-ratio:600/290;border-radius:18px;overflow:hidden;border:1px solid #38bdf844;background:#090e16;box-shadow:0 20px 50px #0007}
        html.is-card .fr-wrap{width:100%;height:100%;max-width:none;aspect-ratio:auto;border-radius:0;border:0;box-shadow:none}
        #fr-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 480ms cubic-bezier(.22,1,.36,1),filter 480ms}
        .fr-wrap.frozen #fr-img{transform:scale(.82);filter:saturate(.35) brightness(.82) hue-rotate(15deg);border-radius:14px}
        #fr-cv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none}
        .fr-badge{position:absolute;left:14px;top:14px;padding:4px 10px;border-radius:999px;background:#0b111cd4;color:#7dd3fc;border:1px solid #38bdf844;font:700 11px/1.2 Consolas,monospace}""",
        """
        const wrap=$('.fr-wrap'),cv=$('#fr-cv'),ctx=cv.getContext('2d'),badge=$('#fr-badge');
        const W=600,H=290;
        const crystals=Array.from({length:34},(_,i)=>{
          const per=i%4,u=((i*0.618)%1);
          const x=per===0?u*W:per===1?u*W:per===2?24+Math.random()*36:W-24-Math.random()*36;
          const y=per===0?24+Math.random()*32:per===1?H-24-Math.random()*32:u*H;
          return {x,y,r:18+((i*13)%28),rot:(i*0.7)%Math.PI,delay:(i%12)*0.04};
        });
        let frozen=false,frostP=0,shards=[],raf=0,last=performance.now();
        function drawCrystal(x,y,r,rot,g){
          if(g<=0.02)return;
          ctx.save();ctx.translate(x,y);ctx.rotate(rot);
          ctx.strokeStyle=`rgba(205,238,255,${(0.75*g).toFixed(2)})`;ctx.lineWidth=1.8;ctx.lineCap='round';
          for(let k=0;k<6;k++){
            ctx.rotate(Math.PI/3);const len=r*g;
            ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(len,0);
            if(g>0.4){ctx.moveTo(len*0.55,0);ctx.lineTo(len*0.78,len*0.24);ctx.moveTo(len*0.55,0);ctx.lineTo(len*0.78,-len*0.24)}
            ctx.stroke();
          }
          ctx.restore();
        }
        function thaw(){
          shards=Array.from({length:46},(_,i)=>{
            const a=(i/46)*Math.PI*2+Math.random()*0.4;
            return {x:W/2+(Math.random()-.5)*460,y:H/2+(Math.random()-.5)*210,vx:Math.cos(a)*(80+Math.random()*190),vy:-120-Math.random()*160,r:8+Math.random()*16,ang:Math.random()*6,va:(Math.random()-.5)*9,life:1};
          });
        }
        function tick(now){
          const dt=Math.min(0.032,(now-last)/1000)*timeScale();last=now;
          ctx.clearRect(0,0,W,H);
          if(frozen){
            frostP=motion.matches?1:Math.min(1,frostP+dt*1.3);
            ctx.fillStyle=`rgba(88,184,255,${(frostP*0.18).toFixed(3)})`;ctx.fillRect(0,0,W,H);
            for(const c of crystals)drawCrystal(c.x,c.y,c.r,c.rot,clamp((frostP-c.delay)/0.55,0,1));
          }else{
            frostP=Math.max(0,frostP-dt*3);
            for(let i=shards.length-1;i>=0;i--){
              const s=shards[i];s.vy+=560*dt;s.x+=s.vx*dt;s.y+=s.vy*dt;s.ang+=s.va*dt;s.life-=dt*1.05;
              if(s.life<=0){shards.splice(i,1);continue}
              ctx.save();ctx.translate(s.x,s.y);ctx.rotate(s.ang);
              ctx.fillStyle=`rgba(205,238,255,${(s.life*0.85).toFixed(2)})`;
              ctx.strokeStyle=`rgba(88,184,255,${(s.life*0.9).toFixed(2)})`;
              ctx.beginPath();ctx.moveTo(0,-s.r);ctx.lineTo(s.r*0.7,s.r*0.8);ctx.lineTo(-s.r*0.7,s.r*0.5);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();
            }
          }
          if((frozen&&frostP<1)||(!frozen&&shards.length))raf=requestAnimationFrame(tick);else raf=0;
        }
        act.onclick=()=>{
          frozen=!frozen;wrap.classList.toggle('frozen',frozen);act.textContent=frozen?'解冻碎裂':'冻结会话';badge.textContent=frozen?'FROZEN · 0.82×':'RUNNING';
          if(!frozen&&!motion.matches)thaw();
          say(frozen?'冻结会话 · 34 枚分形冰晶凝结（0.82×）':'解冻会话 · 46 片重力碎冰崩落');
          cancelAnimationFrame(raf);last=performance.now();raf=requestAnimationFrame(tick);
        };""",
    )

    # 8. DroidDeck: 4622 empty-library-coin-ripple (Canvas 2D wide showcase!)
    demo(
        'droiddeck',
        'empty-library-coin-ripple',
        '在 -13° 斜向滚动封面墙任意位置点击，激起 1250 ms 径向水波纹并让 3D 金属硬币翻转砸落弹跳。',
        '独立复现 EmptyLibrary.kt 的 RIPPLE_MS=1250f、-13° 斜向漂移网格与硬币弹跳冲击；封面采用本地游戏插画零外链。',
        '<div class="el-wall"><canvas id="ew-cv" width="620" height="290" role="button" tabindex="0" aria-label="点击封面墙激起波纹与硬币"></canvas></div>',
        '投掷硬币波纹',
        '.el-wall{position:relative;width:min(100%,560px);border-radius:18px;overflow:hidden;border:1px solid #303a4f;background:#0a0e17;box-shadow:0 20px 50px #0007}html.is-card .el-wall{width:100%;height:100%;max-width:none;border-radius:0;border:0;box-shadow:none}#ew-cv{display:block;width:100%;height:auto;cursor:pointer}html.is-card #ew-cv{height:100%;object-fit:cover}',
        """
        const cv=$('#ew-cv'),ctx=cv.getContext('2d'),W=620,H=290;
        const srcs=['../../../../../assets/demo-images/dusk-valley.jpg','../../../../../assets/demo-images/ocean-arch.jpg','../../../../../assets/demo-images/ember-canyon.jpg','../../../../../assets/demo-images/mountain-sunset.jpg'];
        const imgs=srcs.map(s=>{const im=new Image();im.src=s;return im});
        let ripples=[],coin=null,t0=performance.now(),raf=0;
        function spawn(x,y){
          ripples.push({x,y,t:performance.now()});if(ripples.length>4)ripples.shift();
          coin={x,y,t:performance.now()};
          say(`波纹冲击 (${Math.round(x)}, ${Math.round(y)}) · 1250 ms 径向衰减 + 3D 硬币`);
        }
        function draw(now){
          const dt=motion.matches?0:(now-t0)*timeScale()/1000;
          ctx.fillStyle='#0a0e17';ctx.fillRect(0,0,W,H);
          ctx.save();ctx.translate(W/2,H/2);ctx.rotate(-13*Math.PI/180);
          const cw=112,ch=74,gap=14,ox=(dt*22)%(cw+gap);
          for(let r=-3;r<=3;r++)for(let c=-4;c<=4;c++){
            const x=c*(cw+gap)-ox,y=r*(ch+gap);
            const im=imgs[(Math.abs(r*3+c))%imgs.length];
            ctx.save();ctx.globalAlpha=0.45;
            if(im&&im.complete&&im.naturalWidth)ctx.drawImage(im,x,y,cw,ch);
            else{ctx.fillStyle='#1a2438';ctx.fillRect(x,y,cw,ch)}
            ctx.strokeStyle='#ffffff22';ctx.lineWidth=1;ctx.strokeRect(x,y,cw,ch);
            ctx.restore();
          }
          ctx.restore();
          // Ripples
          for(let i=ripples.length-1;i>=0;i--){
            const rp=ripples[i],u=((now-rp.t)*timeScale())/1250;
            if(u>=1||motion.matches){ripples.splice(i,1);continue}
            const rad=22+u*360,al=(1-u)*0.8;
            ctx.strokeStyle=`rgba(82,181,255,${al.toFixed(2)})`;ctx.lineWidth=5*(1-u)+1;
            ctx.beginPath();ctx.arc(rp.x,rp.y,rad,0,Math.PI*2);ctx.stroke();
            ctx.strokeStyle=`rgba(255,255,255,${(al*0.6).toFixed(2)})`;ctx.lineWidth=1.5;
            ctx.beginPath();ctx.arc(rp.x,rp.y,Math.max(1,rad-16),0,Math.PI*2);ctx.stroke();
          }
          // 3D Coin bounce
          if(coin){
            const u=((now-coin.t)*timeScale())/980;
            if(u>=1||motion.matches)coin=null;
            else{
              const bounce=Math.abs(Math.sin(u*Math.PI*2.5))*(1-u)*70;
              const spin=Math.cos(u*Math.PI*6);
              ctx.save();ctx.translate(coin.x,coin.y-bounce);
              ctx.fillStyle='#0006';ctx.beginPath();ctx.ellipse(0,bounce+12,20*(1-bounce/120),6,0,0,Math.PI*2);ctx.fill();
              ctx.scale(Math.max(0.12,Math.abs(spin)),1);
              const g=ctx.createRadialGradient(-5,-6,3,0,0,22);g.addColorStop(0,'#fef08a');g.addColorStop(.7,'#eab308');g.addColorStop(1,'#a16207');
              ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,22,0,Math.PI*2);ctx.fill();
              ctx.strokeStyle='#fef9c3';ctx.lineWidth=2.4;ctx.stroke();
              ctx.restore();
            }
          }
          if(!document.hidden&&!motion.matches)raf=requestAnimationFrame(draw);else raf=0;
        }
        cv.onclick=e=>{const r=cv.getBoundingClientRect();spawn((e.clientX-r.left)/r.width*W,(e.clientY-r.top)/r.height*H)};
        act.onclick=()=>spawn(W*(0.3+Math.random()*0.4),H*(0.35+Math.random()*0.3));
        spawn(W/2,H/2);raf=requestAnimationFrame(draw);""",
    )

    # 9. DroidDeck: 4623 drop-sheet (top curtain + decoupled ride bounce)
    demo(
        'droiddeck',
        'drop-sheet',
        '点击或向下拉下顶部幕帘抽屉，观察 12 项快捷开关错峰显现以及底部按钮独立的 ride 弹性回弹。',
        '独立复现 DropSheet.kt 的 DROP_PIECES=12 错峰显现与解耦弹性按钮；收起态内容 inert 防误聚焦。',
        '<div id="ds-box" class="ds-box"><div id="ds-sheet" class="ds-sheet"><div id="ds-grid" class="ds-grid" inert></div><button id="ds-pull" type="button" aria-expanded="false">⌄ 快捷设置</button></div><div class="ds-bg"><small>主界面背景层</small><h3>星际远航</h3></div></div>',
        '拉下/收起幕帘',
        """
        .ds-box{position:relative;width:min(100%,350px);height:260px;border-radius:18px;overflow:hidden;border:1px solid #303a4f;background:linear-gradient(160deg,#0f172a,#1e293b)}
        .ds-bg{height:100%;display:grid;place-content:center;text-align:center;color:#94a3b8}
        .ds-sheet{position:absolute;inset:0 0 auto;background:#161b26f2;backdrop-filter:blur(14px);border-bottom:1px solid #38bdf844;border-radius:0 0 20px 20px;transform:translateY(-174px);transition:transform 420ms cubic-bezier(.22,1.25,.36,1);z-index:2;padding:12px}
        .ds-box.open .ds-sheet{transform:translateY(0)}
        .ds-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;height:162px;align-content:center}
        .ds-grid i{font-style:normal;height:42px;border-radius:10px;background:#232c3d;color:#cbd5e1;font-size:11px;display:grid;place-items:center;opacity:0;transform:translateY(-8px);transition:opacity 200ms,transform 260ms cubic-bezier(.22,1,.36,1);transition-delay:calc(var(--i) * 28ms)}
        .ds-box.open .ds-grid i{opacity:1;transform:none}
        #ds-pull{width:100%;min-height:36px;margin-top:10px;border:0;border-radius:999px;background:#1f2a3e;color:#7dd3fc;font-weight:650;transition:transform 380ms cubic-bezier(.25,1.6,.4,1)}
        .ds-box.open #ds-pull{transform:translateY(2px)}""",
        """
        const box=$('#ds-box'),grid=$('#ds-grid'),btn=$('#ds-pull');
        ['Wi-Fi','蓝牙','静音','亮度','省电','性能','录屏','截图','手柄','振动','帧率','夜间'].forEach((t,i)=>{
          const el=document.createElement('i');el.style.setProperty('--i',i);el.textContent=t;grid.append(el);
        });
        let open=false;
        function toggle(){
          open=!open;box.classList.toggle('open',open);grid.inert=!open;btn.setAttribute('aria-expanded',String(open));
          btn.textContent=open?'⌃ 收起幕帘':'⌄ 快捷设置';
          if(!motion.matches)btn.animate([{transform:'translateY(0)'},{transform:open?'translateY(10px)':'translateY(-7px)'},{transform:'translateY(0)'}],{duration:360,easing:'cubic-bezier(.25,1.5,.4,1)'});
          say(open?'幕帘展开 · 12 项错峰 + ride 弹性按钮':'幕帘收起 · 内容已 inert');
        }
        btn.onclick=act.onclick=toggle;document.onkeydown=e=>{if(e.key==='Escape'&&open)toggle()};""",
    )

    # 10. DroidDeck: 4624 flight-dot-hop (Canvas quadratic Bezier dot)
    demo(
        'droiddeck',
        'flight-dot-hop',
        '点击任意来源胶囊或播放按钮，观察胶囊先 150 ms 坍缩为圆点再沿高 80 px 二次贝塞尔弧线速度拉伸飞向目标槽。',
        '独立复现 SharedMotion.kt FlightDot 的 150/300 ms 两阶段动画、正弦拉伸椭圆 (1+0.5·sin, 1-0.25·sin) 与半程回调高亮。',
        '<div class="fh-box"><canvas id="fh-cv" width="380" height="200"></canvas><div class="fh-row"><button class="fh-src" data-i="0">收藏</button><button class="fh-src" data-i="1">游玩</button><button class="fh-src" data-i="2">分享</button></div><div class="fh-dst"><span id="fh-target">目标槽位</span></div></div>',
        '发射飞点交接',
        """
        .fh-box{position:relative;width:min(100%,380px);height:200px;border-radius:16px;background:#111621;border:1px solid #2b354b;padding:16px;display:flex;flex-direction:column;justify-content:space-between}
        #fh-cv{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3}
        .fh-row{display:flex;gap:10px;justify-content:center}
        .fh-src{min-height:36px;padding:6px 18px;border-radius:999px;background:#1f2a3e;border:1px solid #38bdf844;color:#e0f2fe}
        .fh-dst{display:flex;justify-content:center}
        #fh-target{padding:8px 22px;border-radius:12px;background:#1a2232;border:1px solid #3b4761;color:#94a3b8;font-size:12.5px;font-weight:650;transition:background 180ms,color 180ms,transform 240ms cubic-bezier(.25,1.5,.4,1)}
        #fh-target.hit{background:#38bdf8;color:#04121f;transform:scale(1.1)}""",
        """
        const cv=$('#fh-cv'),ctx=cv.getContext('2d'),box=$('.fh-box'),dst=$('#fh-target');
        const flights=[];let raf=0,seq=0;
        function launch(btn){
          const br=box.getBoundingClientRect(),fr=btn.getBoundingClientRect(),tr=dst.getBoundingClientRect();
          const f={x0:(fr.left+fr.width/2-br.left)/br.width*380,y0:(fr.top+fr.height/2-br.top)/br.height*200,
                   w0:fr.width/br.width*380,h0:fr.height/br.height*200,
                   x1:(tr.left+tr.width/2-br.left)/br.width*380,y1:(tr.top+tr.height/2-br.top)/br.height*200,
                   t0:performance.now(),half:false,label:btn.textContent};
          dst.classList.remove('hit');
          if(motion.matches){dst.textContent='已接收：'+f.label;dst.classList.add('hit');return}
          flights.push(f);if(!raf)raf=requestAnimationFrame(tick);
          say('胶囊「'+f.label+'」坍缩 → 贝塞尔拉伸飞行');
        }
        function tick(now){
          ctx.clearRect(0,0,380,200);
          for(let i=flights.length-1;i>=0;i--){
            const f=flights[i],el=(now-f.t0)*timeScale();
            if(el<150){
              const v=el/150,k=1-0.15*Math.sin(Math.PI*v);
              const w=(f.w0+(14-f.w0)*Math.min(1,v*1.4))*k,h=(f.h0+(14-f.h0)*clamp((v-.25)/.75,0,1))*k;
              ctx.fillStyle='#52b5ff';ctx.beginPath();ctx.roundRect(f.x0-w/2,f.y0-h/2,w,h,Math.min(w,h)/2);ctx.fill();
            }else if(el<450){
              const p=(el-150)/300,q=1-p;
              if(p>=0.5&&!f.half){f.half=true;dst.textContent='接收中：'+f.label;dst.classList.add('hit')}
              const cx=(f.x0+f.x1)/2,cy=Math.min(f.y0,f.y1)-80;
              const px=q*q*f.x0+2*q*p*cx+p*p*f.x1,py=q*q*f.y0+2*q*p*cy+p*p*f.y1;
              const dx=2*q*(cx-f.x0)+2*p*(f.x1-cx),dy=2*q*(cy-f.y0)+2*p*(f.y1-cy);
              const s=Math.sin(Math.PI*p),ang=Math.atan2(dy,dx);
              ctx.save();ctx.translate(px,py);ctx.rotate(ang);
              ctx.fillStyle='#52b5ff';ctx.beginPath();ctx.ellipse(0,0,7*(1+0.5*s),7*(1-0.25*s),0,0,Math.PI*2);ctx.fill();ctx.restore();
            }else{dst.textContent='已接收：'+f.label;flights.splice(i,1);setTimeout(()=>dst.classList.remove('hit'),260)}
          }
          if(flights.length)raf=requestAnimationFrame(tick);else raf=0;
        }
        const btns=all('.fh-src');btns.forEach(b=>b.onclick=()=>launch(b));
        act.onclick=()=>launch(btns[seq++%btns.length]);""",
    )

    # 11. Uiverse Galaxy: 7618 crystal-pyramid-3d (pure CSS 3D)
    demo(
        'uiverse-galaxy',
        'crystal-pyramid-3d',
        '暂停/继续或调速观察 4 片 clip-path 等腰三角面片折出的虹彩水晶四棱锥 4 s Y 轴自旋与底部模糊投影。',
        '隔离重写自 loaders/andrew-demchenk0_orange-monkey-2.html，补充 role="status"、速度调节与减动静止帧。',
        '<div class="pyr-wrap" role="status" aria-label="虹彩水晶加载中"><div class="pyr-box"><span class="p-s p1"></span><span class="p-s p2"></span><span class="p-s p3"></span><span class="p-s p4"></span><span class="p-sh"></span></div></div>',
        '暂停',
        """
        .pyr-wrap{display:grid;place-items:center;width:150px;height:150px;perspective:420px}
        .pyr-box{position:relative;width:76px;height:76px;transform-style:preserve-3d;transform:rotateX(-20deg);animation:pyr-spin var(--dur,4s) linear infinite}
        .paused .pyr-box{animation-play-state:paused}
        .p-s{position:absolute;inset:0;width:76px;height:76px;transform-origin:center top;clip-path:polygon(50% 0%,0% 100%,100% 100%);opacity:.92}
        .p1{transform:rotateZ(-30deg) rotateY(90deg);background:conic-gradient(#2bdeac,#f028fd,#d8cce6,#2f2585)}
        .p2{transform:rotateZ(30deg) rotateY(90deg);background:conic-gradient(#2f2585,#d8cce6,#f028fd,#2bdeac)}
        .p3{transform:rotateX(30deg);background:conic-gradient(#2f2585,#d8cce6,#f028fd,#2bdeac)}
        .p4{transform:rotateX(-30deg);background:conic-gradient(#2bdeac,#f028fd,#d8cce6,#2f2585)}
        .p-sh{position:absolute;inset:8px;background:#8b5ad5;transform:rotateX(90deg) translateZ(-40px);filter:blur(12px);opacity:.72}
        @keyframes pyr-spin{100%{transform:rotateX(-20deg) rotateY(360deg)}}""",
        """
        let running=true;
        act.onclick=()=>{running=!running;stage.classList.toggle('paused',!running);act.textContent=running?'暂停':'继续';say(running?'继续 4 s 水晶自旋':'已暂停')};
        $('#pyr-spd').oninput=e=>{$('.pyr-box').style.setProperty('--dur',e.target.value+'s');say('周期 '+e.target.value+' s')};""",
        '<label>周期<input id="pyr-spd" type="range" min="1.5" max="8" step="0.5" value="4"></label>',
    )

    # 12. Uiverse Galaxy: 7619 gooey-liquid-ring (SVG Gooey Filter)
    demo(
        'uiverse-galaxy',
        'gooey-liquid-ring',
        '观察真挂载 SVG Gooey 高斯融球滤镜（stdDeviation=7）下的双差速圆弧（10 s / 3 s）拉丝融合与无缝闭环。',
        '隔离重写自 loaders/fanishah_wicked-wasp-20.html，保留 r=64、offset=-403px 与 alpha×20-10 阈值矩阵；补减动静态回退。',
        """<svg class="goo-svg" viewBox="0 0 200 200" width="160" height="160" role="status" aria-label="液态融球加载中">
          <defs>
            <linearGradient id="gg-a" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#38bdf8"/><stop offset="100%" stop-color="#a855f7"/></linearGradient>
            <filter id="gegga"><feGaussianBlur in="SourceGraphic" stdDeviation="7" result="blur"/><feColorMatrix in="blur" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -10" result="goo"/><feComposite in="SourceGraphic" in2="goo" operator="atop"/></filter>
          </defs>
          <g filter="url(#gegga)">
            <circle class="g-arc a1" cx="100" cy="100" r="64" fill="none" stroke="url(#gg-a)" stroke-width="22" stroke-linecap="round"/>
            <circle class="g-arc a2" cx="100" cy="100" r="64" fill="none" stroke="#818cf8" stroke-width="22" stroke-linecap="round"/>
          </g>
        </svg>""",
        '暂停',
        """
        .goo-svg{overflow:visible}
        .a1{stroke-dasharray:180 800;animation:goo-spin 10s linear infinite}
        .a2{stroke-dasharray:26 54;animation:goo-spin 3s linear infinite}
        .paused .g-arc{animation-play-state:paused}
        @keyframes goo-spin{to{stroke-dashoffset:-403px}}""",
        """
        let running=true;
        act.onclick=()=>{running=!running;stage.classList.toggle('paused',!running);act.textContent=running?'暂停':'继续';say(running?'继续液态融球循环':'已暂停')};""",
    )
