"""Independent Web studies for UI Moments original controls."""


def register(add):
    add(
        'ink-switch',
        'Ink Switch 墨滴开关',
        '点击或按空格切换，观察圆形墨滴从左侧圆心蔓延、三粒墨珠飞溅与滑块压扁回弹。可连续快点中断。',
        '独立重写自 gallery/originals/index.html（ink-switch）。完整保留 84×46 轨道、38px 位移、640/460 ms 圆形 clip-path 扩散、3 粒扇形墨珠与 260 ms 延迟墨芯复现，另补禁用态演示。',
        """
        <div class="stage" id="ink-stage">
          <button id="sw" class="ink" type="button" role="switch" aria-checked="false" aria-label="墨滴开关">
            <span class="ink-fill" aria-hidden="true"></span>
            <span class="ink-splash" aria-hidden="true"><i></i><i></i><i></i></span>
            <span class="ink-knob" aria-hidden="true"></span>
          </button>
        </div>
        <div class="tools">
          <button id="flip" class="action">切换开关</button>
          <label><input type="checkbox" id="dark">深色画布</label>
          <label><input type="checkbox" id="lock">禁用</label>
        </div>""",
        """
        #ink-stage{--rail:#2b2d36;--ink:#f4f4f6;--raised:#17181d;--spr:cubic-bezier(.3,1.45,.5,1)}
        #ink-stage.dark{background:#0b0c10;--rail:#23252d;--ink:#ffffff;--raised:#14151a}
        .ink{position:relative;width:84px;height:46px;min-height:0;padding:0;border:0;border-radius:23px;background:var(--rail);overflow:hidden;isolation:isolate;cursor:pointer}
        .ink:hover:enabled{background:var(--rail)}
        .ink-fill{position:absolute;inset:0;background:var(--ink);clip-path:circle(0 at 23px 50%)}
        .ink[aria-checked=true] .ink-fill{clip-path:circle(80px at 61px 50%)}
        .ink-splash{position:absolute;inset:0;pointer-events:none}
        .ink-splash i{position:absolute;left:21px;top:21px;width:5px;height:5px;border-radius:50%;background:var(--ink);opacity:0}
        .ink-knob{position:absolute;top:5px;left:5px;width:36px;height:36px;border-radius:18px;background:var(--raised);box-shadow:0 1px 2px #0002,0 6px 18px #0001;transition:translate 520ms var(--spr)}
        .ink-knob::after{content:"";position:absolute;inset:12px;border-radius:50% 50% 50% 50% / 58% 58% 42% 42%;background:var(--ink);transition:scale 420ms var(--spr) 260ms}
        .ink[aria-checked=true] .ink-knob{translate:38px 0}
        .ink[aria-checked=true] .ink-knob::after{scale:0;transition:scale 220ms ease 0s}""",
        """
        const sw=$('#sw'),fill=$('.ink-fill'),knob=$('.ink-knob'),drops=all('.ink-splash i');
        let on=false,anims=[];
        const stop=()=>anims.splice(0).forEach(a=>a.cancel());
        function toggle(){
          if(sw.disabled)return;
          stop();on=!on;sw.setAttribute('aria-checked',String(on));
          if(!motion.matches){
            anims.push(knob.animate([{scale:'1 1'},{scale:'1.3 .84',offset:.32},{scale:'.94 1.06',offset:.68},{scale:'1 1'}],{duration:520,easing:'cubic-bezier(.3,.7,.4,1)'}));
            if(on){
              anims.push(fill.animate([{clipPath:'circle(0 at 23px 50%)'},{clipPath:'circle(14px at 30px 50%)',offset:.18},{clipPath:'circle(80px at 61px 50%)'}],{duration:640,easing:'cubic-bezier(.2,.75,.25,1)'}));
              [-60,0,60].forEach((deg,i)=>{
                const rad=deg*Math.PI/180,x=22+i*4,y=Math.sin(rad)*14;
                anims.push(drops[i].animate([{transform:'translate(0,0) scale(1)',opacity:1},{transform:`translate(${x}px,${y}px) scale(1.25)`,opacity:.8,offset:.65},{transform:`translate(${x*1.25}px,${y*1.25}px) scale(0)`,opacity:0}],{duration:460,delay:40+i*30,easing:'cubic-bezier(.2,.8,.3,1)'}));
              });
            }else{
              anims.push(fill.animate([{clipPath:'circle(80px at 61px 50%)'},{clipPath:'circle(18px at 50px 50%)',offset:.7},{clipPath:'circle(0 at 23px 50%)'}],{duration:460,easing:'cubic-bezier(.5,0,.3,1)'}));
            }
          }
          say(on?'已开启 · 640 ms 墨色蔓延 + 3 粒墨珠':'已关闭 · 460 ms 收回 + 260 ms 墨芯复现');
        }
        sw.onclick=$('#flip').onclick=toggle;
        $('#dark').onchange=e=>$('#ink-stage').classList.toggle('dark',e.target.checked);
        $('#lock').onchange=e=>{sw.disabled=e.target.checked;say(sw.disabled?'开关已禁用':'开关已启用')};
        motion.addEventListener('change',stop);
        say('关闭态 · 墨芯停留在滑块内');""",
    )

    add(
        'detent-dial',
        'Detent Dial 刻度旋钮',
        '沿圆周拖动旋钮感受档位吸力与超界橡皮筋，或用方向键、PageUp/Down、Home/End 调节 0–10 档。',
        '独立重写自 gallery/originals/index.html（detent-dial）与 interaction.mjs。精确复现 ±135° 扫角、0.32 档位柔度、22° 橡皮筋与 exp(-15t)cos/sin(13t) 解析阻尼弹簧（0.48 s 落位）。',
        """
        <div class="stage">
          <div class="dial" id="dial" style="--turn:-27deg">
            <div class="dial-ticks" id="ticks" aria-hidden="true"></div>
            <div id="knob" class="dial-knob" role="slider" tabindex="0" aria-label="档位旋钮" aria-valuemin="0" aria-valuemax="10" aria-valuenow="4">
              <span class="dial-notch" aria-hidden="true"></span>
            </div>
            <output id="val" class="dial-value" aria-hidden="true">4</output>
          </div>
        </div>
        <div class="tools">
          <button id="dec">−1 档</button>
          <button id="inc" class="action">+1 档</button>
          <button id="max">跳至 10</button>
        </div>""",
        """
        .dial{position:relative;width:152px;height:152px;user-select:none;touch-action:none}
        .dial-ticks i{position:absolute;left:50%;top:50%;width:3px;height:8px;border-radius:2px;background:#454958;transform-origin:center;transform:translate(-50%,-50%) rotate(var(--a)) translateY(-66px);transition:height 300ms cubic-bezier(.3,1.45,.5,1),background 200ms}
        .dial-ticks i[data-on]{height:12px;background:#f4f4f6}
        .dial-knob{position:absolute;inset:28px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2e313b,#1b1d24);border:1px solid #3a3e4d;box-shadow:0 4px 14px #0006,inset 0 1px 0 #ffffff1a;transform:rotate(var(--turn));cursor:grab;transition:scale 130ms cubic-bezier(.2,.9,.34,1.16)}
        .dial[data-drag] .dial-knob{scale:.96;cursor:grabbing;transition:scale 45ms cubic-bezier(.2,.8,.2,1)}
        .dial-notch{position:absolute;left:50%;top:10px;width:4px;height:14px;border-radius:2px;background:#f4f4f6;translate:-50% 0}
        .dial-value{position:absolute;inset:0;display:grid;place-items:center;pointer-events:none;font:650 22px/1 var(--font,sans-serif);font-variant-numeric:tabular-nums;color:#f4f4f6}""",
        """
        const dial=$('#dial'),knob=$('#knob'),out=$('#val'),ticksEl=$('#ticks');
        const min=0,max=10,sweep=135,step=27,ticks=[];
        for(let i=0;i<=max;i++){const t=document.createElement('i');t.style.setProperty('--a',(-sweep+i*step)+'deg');ticksEl.append(t);ticks.push(t)}
        let value=4,turn=-135+value*step,job=0,v=0,t0=0,from=turn,target=turn,dragging=false,offset=0,lastAngle=turn;
        const rb=(x,lo,hi,lim=22)=>x<lo?lo-lim*(1-1/(1+(lo-x)*.35/lim)):x>hi?hi+lim*(1-1/(1+(x-hi)*.35/lim)):x;
        function paint(deg){turn=deg;dial.style.setProperty('--turn',deg.toFixed(2)+'deg')}
        function stopSpring(){cancelAnimationFrame(job);job=0}
        function springTo(dest,vel=0){
          stopSpring();target=dest;
          if(motion.matches){paint(dest);return}
          from=turn;v=clamp(vel,-1100,1100);t0=performance.now();
          const d=from-dest,b=(v+15*d)/13;
          function tick(now){
            const t=(now-t0)/1000;
            if(t>=.48||motion.matches){paint(dest);job=0;return}
            const e=Math.exp(-15*t);
            paint(dest+e*(d*Math.cos(13*t)+b*Math.sin(13*t)));
            job=requestAnimationFrame(tick);
          }
          job=requestAnimationFrame(tick);
        }
        function setVal(next,dir=0,pointerTurn){
          const clamped=clamp(next,min,max),changed=clamped!==value;
          value=clamped;knob.setAttribute('aria-valuenow',String(value));out.textContent=String(value);
          ticks.forEach((t,i)=>t.toggleAttribute('data-on',i<=value));
          const detent=-sweep+value*step;
          if(pointerTurn!==undefined)paint(motion.matches?detent:detent+(pointerTurn-detent)*.32);
          else springTo(detent);
          if(changed&&!motion.matches){
            const s=dir||1;
            out.animate([{transform:`translateY(${s*7}px)`,opacity:.4},{transform:'none',opacity:1}],{duration:260,easing:'cubic-bezier(.2,.9,.3,1.2)'});
            ticks[value].animate([{transform:`translate(-50%,-50%) rotate(${detent}deg) translateY(-66px) scale(1,1.6)`},{transform:`translate(-50%,-50%) rotate(${detent}deg) translateY(-66px) scale(1,1)`}],{duration:300,easing:'ease-out'});
          }
          say('档位 '+value+' / 10 · 角度 '+detent+'°');
        }
        function pointerAngle(e){
          const r=dial.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);
          if(Math.hypot(dx,dy)<r.width*.07)return lastAngle;
          let a=Math.atan2(dx,-dy)*180/Math.PI;
          if(Math.abs(a)>sweep)a=lastAngle<0?-sweep:sweep;
          return a;
        }
        drag(knob,e=>{stopSpring();dragging=true;dial.setAttribute('data-drag','');lastAngle=turn;const a=pointerAngle(e);offset=turn-a},
          e=>{const a=pointerAngle(e);lastAngle=a;const raw=rb(a+offset,-sweep,sweep,22);const idx=clamp(Math.round((raw+sweep)/step),min,max);setVal(idx,Math.sign(idx-value),raw)},
          ()=>{dragging=false;dial.removeAttribute('data-drag');springTo(-sweep+value*step)});
        knob.onkeydown=e=>{
          const map={ArrowUp:value+1,ArrowRight:value+1,ArrowDown:value-1,ArrowLeft:value-1,PageUp:value+2,PageDown:value-2,Home:min,End:max};
          if(map[e.key]===undefined)return;e.preventDefault();setVal(map[e.key],Math.sign(map[e.key]-value));
        };
        $('#dec').onclick=()=>setVal(value-1,-1);$('#inc').onclick=()=>setVal(value+1,1);$('#max').onclick=()=>setVal(max,1);
        setVal(4);""",
    )

    add(
        'hold-confirm',
        'Hold to Confirm 长按确认',
        '按住按钮满 1100 ms 完成删除确认；短按出现提示，55% 后文字微颤，中途松手弹簧退回。支持空格长按。',
        '独立重写自 gallery/originals/index.html（hold-confirm）。完整复现 1100 ms 蓄力、240 ms 短按提示门槛、605 ms 启动 ±0.6 px 微颤、解析弹簧回退与 168→50 px 收缩描勾。',
        """
        <div class="stage">
          <div class="hold-wrap">
            <button id="hold" class="hold" type="button" aria-describedby="hint">
              <span class="hold-fill" aria-hidden="true"></span>
              <span class="hold-label">按住删除</span>
              <svg class="hold-check" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>
            </button>
            <p id="hint" class="hold-hint" aria-live="polite"></p>
          </div>
        </div>
        <div class="tools">
          <button id="restore">恢复未删除态</button>
        </div>""",
        """
        .hold-wrap{display:grid;place-items:center;gap:14px}
        .hold{position:relative;width:168px;height:50px;border-radius:25px;border:1px solid #484c5c;background:#20222a;color:#f4f4f6;overflow:hidden;padding:0;transition:width 550ms cubic-bezier(.3,1.45,.5,1),scale 250ms cubic-bezier(.3,1.45,.5,1),background 300ms,color 300ms}
        .hold[data-holding]{scale:.965}
        .hold[data-done]{width:50px;background:#f4f4f6;color:#111318;border-color:#f4f4f6}
        .hold-fill{position:absolute;inset:0;background:#ffffff24;transform-origin:left center;transform:scaleX(0)}
        .hold-label{position:relative;z-index:1;font-weight:600;transition:opacity 200ms,filter 200ms}
        .hold[data-done] .hold-label{opacity:0;filter:blur(3px)}
        .hold-check{position:absolute;inset:0;margin:auto;width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:24;stroke-dashoffset:24;transition:stroke-dashoffset 400ms cubic-bezier(.16,1,.3,1) 200ms}
        .hold[data-done] .hold-check{stroke-dashoffset:0}
        .hold-hint{min-height:20px;font-size:13px;color:var(--muted)}""",
        """
        const btn=$('#hold'),fill=$('.hold-fill'),label=$('.hold-label'),hint=$('#hint');
        const DUR=1100;let holding=false,done=false,started=0,holdTimer=0,hintTimer=0,prog=0,animP,animT,rwJob=0;
        function stopAnims(){if(animP){animP.cancel();animP=null}if(animT){animT.cancel();animT=null}cancelAnimationFrame(rwJob)}
        function setFill(x){prog=clamp(x,0,1);fill.style.transform='scaleX('+prog+')'}
        function rewindFrom(p){
          if(motion.matches||p<=.001){setFill(0);return}
          const t0=performance.now();
          function step(now){
            const t=(now-t0)/1000;if(t>=.48||motion.matches){setFill(0);return}
            const e=Math.exp(-15*t);setFill(p*e*(Math.cos(13*t)+(15/13)*Math.sin(13*t)));
            rwJob=requestAnimationFrame(step);
          }
          rwJob=requestAnimationFrame(step);
        }
        function startHold(){
          if(holding||done)return;holding=true;started=performance.now();stopAnims();
          btn.setAttribute('data-holding','');hint.textContent='';say('蓄力中 · 需按住 1100 ms');
          if(motion.matches){setFill(1)}else{
            animP=fill.animate([{transform:'scaleX('+prog+')'},{transform:'scaleX(1)'}],{duration:DUR,easing:'cubic-bezier(.45,0,.6,1)',fill:'forwards'});
            animT=label.animate([{translate:'0 0'},{translate:'-.6px 0'},{translate:'.6px 0'},{translate:'0 0'}],{duration:110,iterations:Infinity,delay:DUR*.55});
          }
          holdTimer=setTimeout(finishHold,DUR);
        }
        function finishHold(){
          holding=false;done=true;clearTimeout(holdTimer);stopAnims();setFill(1);
          btn.removeAttribute('data-holding');btn.setAttribute('data-done','');btn.setAttribute('aria-label','已删除');
          hint.textContent='已确认删除';say('确认完成 · 胶囊收缩为 50 px 正圆并描勾');
        }
        function cancelHold(){
          if(!holding)return;holding=false;clearTimeout(holdTimer);
          const cur=motion.matches?0:new DOMMatrixReadOnly(getComputedStyle(fill).transform).a;
          stopAnims();btn.removeAttribute('data-holding');rewindFrom(cur);
          if(performance.now()-started<240){
            hint.textContent='请持续按住以确认删除';clearTimeout(hintTimer);hintTimer=setTimeout(()=>hint.textContent='',1400);
            say('短按取消（< 240 ms）· 已提示并回退');
          }else say('提前松手 · 进度弹簧退回');
        }
        function resetAll(){holding=false;done=false;clearTimeout(holdTimer);clearTimeout(hintTimer);stopAnims();btn.removeAttribute('data-holding');btn.removeAttribute('data-done');btn.removeAttribute('aria-label');setFill(0);hint.textContent='';say('待机态 · 按住满 1100 ms 提交')}
        btn.oncontextmenu=e=>e.preventDefault();
        drag(btn,()=>startHold(),()=>{},()=>cancelHold());
        btn.onkeydown=e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat){e.preventDefault();startHold()}};
        btn.onkeyup=e=>{if(e.key===' '||e.key==='Enter')cancelHold()};
        window.addEventListener('blur',cancelHold);
        $('#restore').onclick=resetAll;
        resetAll();""",
    )

    add(
        'odometer-stepper',
        'Odometer Stepper 滚轮步进器',
        '点击或长按加减按钮，观察 9→0 / 0→9 同向滚动与长按几何加速；触达 0 或 99 时整体轻晃。',
        '独立重写自 gallery/originals/index.html（odometer-stepper）。精确复现 11 格循环带、420 ms 过冲滚动、420 ms 长按起跳 + 140→45 ms 加速及 300 ms 触边轻晃。',
        """
        <div class="stage">
          <div class="stepper">
            <button id="minus" class="step" type="button" aria-label="减少">−</button>
            <div id="reels" class="reels" role="spinbutton" tabindex="0" aria-label="数量" aria-valuemin="0" aria-valuemax="99" aria-valuenow="8">
              <span class="reel" id="r0" aria-hidden="true"><span class="strip"></span></span>
              <span class="reel" id="r1" aria-hidden="true"><span class="strip"></span></span>
            </div>
            <button id="plus" class="step" type="button" aria-label="增加">+</button>
          </div>
        </div>
        <div class="tools">
          <button id="to9">跳至 09（测进位）</button>
          <button id="to0">跳至 00（测触边）</button>
        </div>""",
        """
        .stepper{display:inline-flex;align-items:center;gap:6px;height:54px;padding:5px;border-radius:27px;background:var(--card);border:1px solid var(--line);box-shadow:var(--shadow)}
        .step{width:44px;height:44px;min-height:0;padding:0;border:0;border-radius:50%;font-size:20px;background:var(--soft);transition:scale 350ms cubic-bezier(.3,1.45,.5,1)}
        .step:active,.step[data-press]{scale:.86;transition:scale 120ms}
        .step[aria-disabled=true]{opacity:.38}
        .reels{display:flex;align-items:center;justify-content:center;padding-inline:10px;height:39px;overflow:hidden;font:650 26px/39px var(--font,sans-serif);font-variant-numeric:tabular-nums;mask-image:linear-gradient(transparent,#000 22%,#000 78%,transparent);-webkit-mask-image:linear-gradient(transparent,#000 22%,#000 78%,transparent)}
        .reel{width:.68em;height:39px;overflow:hidden;text-align:center;transition:opacity 200ms}.reel[data-zero]{opacity:.28}
        .strip{display:flex;flex-direction:column}
        .strip span{height:39px;line-height:39px;display:block}""",
        """
        const reelsEl=$('#reels'),minus=$('#minus'),plus=$('#plus'),LINE=39;
        const cols=['#r0','#r1'].map(s=>{
          const el=$(s),strip=el.querySelector('.strip');
          for(let i=0;i<=10;i++){const sp=document.createElement('span');sp.textContent=String(i%10);strip.append(sp)}
          return {el,strip,digit:0,anim:null};
        });
        let value=8,delayT=0,repT=0;
        function settle(col,d){if(col.anim){col.anim.cancel();col.anim=null}col.digit=d;col.strip.style.transform=`translateY(${-d*LINE}px)`}
        function rollCol(col,next,dir){
          const prev=col.digit;if(prev===next&&!col.anim)return;
          if(motion.matches){settle(col,next);return}
          let curY=col.anim?new DOMMatrixReadOnly(getComputedStyle(col.strip).transform).m42:-prev*LINE;
          if(col.anim){col.anim.cancel();col.anim=null}
          let targetIdx=next;
          if(dir>0&&next<prev)targetIdx=10;
          else if(dir<0&&next>prev)curY=-10*LINE;
          const destY=-targetIdx*LINE;
          if(Math.abs(destY-curY)<.5){settle(col,next);return}
          col.digit=next;
          const a=col.strip.animate([{transform:`translateY(${curY}px)`},{transform:`translateY(${destY}px)`}],{duration:420,easing:'cubic-bezier(.25,1.35,.45,1)',fill:'forwards'});
          col.anim=a;
          a.onfinish=()=>{if(col.anim===a){col.anim=null;col.strip.style.transform=`translateY(${-next*LINE}px)`;a.cancel()}};
        }
        function update(next,dir=0){
          const clamped=clamp(next,0,99);
          if(clamped===value&&dir!==0){
            if(!motion.matches)reelsEl.animate([{translate:'0 0'},{translate:(dir*4)+'px 0'},{translate:(-dir*2)+'px 0'},{translate:'0 0'}],{duration:300,easing:'ease-out'});
            say('已触边界 '+value+' · 轻晃反馈');return false;
          }
          value=clamped;
          const t=Math.floor(value/10),o=value%10;
          rollCol(cols[0],t,dir);rollCol(cols[1],o,dir);
          cols[0].el.toggleAttribute('data-zero',t===0);
          reelsEl.setAttribute('aria-valuenow',String(value));
          minus.setAttribute('aria-disabled',String(value===0));plus.setAttribute('aria-disabled',String(value===99));
          say('当前值 '+String(value).padStart(2,'0')+' / 99');return true;
        }
        function bindHold(btn,d){
          const stop=()=>{clearTimeout(delayT);clearTimeout(repT);btn.removeAttribute('data-press')};
          drag(btn,()=>{
            stop();btn.setAttribute('data-press','');
            if(!update(value+d,d))return;
            let iv=140;
            const tick=()=>{if(!update(value+d,d)){stop();return}iv=Math.max(45,iv*.86);repT=setTimeout(tick,iv)};
            delayT=setTimeout(tick,420);
          },()=>{},stop);
          btn.onclick=e=>{if(e.detail===0)update(value+d,d)};
        }
        bindHold(minus,-1);bindHold(plus,1);
        reelsEl.onkeydown=e=>{const m={ArrowUp:1,ArrowRight:1,ArrowDown:-1,ArrowLeft:-1,PageUp:10,PageDown:-10,Home:-99,End:99};if(m[e.key]===undefined)return;e.preventDefault();update(value+m[e.key],Math.sign(m[e.key]))};
        $('#to9').onclick=()=>{settle(cols[0],0);settle(cols[1],9);value=9;update(9,0)};
        $('#to0').onclick=()=>{settle(cols[0],0);settle(cols[1],0);value=0;update(0,0)};
        settle(cols[0],0);settle(cols[1],8);update(8,0);""",
    )

    add(
        'notch-slider',
        'Notch Slider 档位滑块',
        '拖动滑块或用左右方向键在 XS–XL 间切换，观察拖动时滑块展宽（34→44 px）与选中标签上浮。',
        '独立重写自 gallery/originals/inputs.html（notch-slider）。直接增强原生 <input type="range">，完整保留 5 档刻度、拖动展宽与焦点环。',
        """
        <div class="stage">
          <div id="notch" class="notch" style="--v:2">
            <div class="n-labels" aria-hidden="true"><span>XS</span><span>S</span><span data-on>M</span><span>L</span><span>XL</span></div>
            <input id="rng" type="range" min="0" max="4" step="1" value="2" aria-label="尺寸档位" aria-valuetext="M">
            <div class="n-track" aria-hidden="true">
              <span class="n-fill"></span>
              <i style="--n:0"></i><i style="--n:1"></i><i style="--n:2"></i><i style="--n:3"></i><i style="--n:4"></i>
              <span class="n-thumb"></span>
            </div>
          </div>
        </div>
        <div class="tools"><button id="next" class="action">下一档</button></div>""",
        """
        .notch{--spr:cubic-bezier(.3,1.45,.5,1);position:relative;width:min(100%,240px);padding-top:28px}
        .n-labels{position:absolute;inset:0 6px auto;display:flex;justify-content:space-between;font-size:12px;color:var(--muted)}
        .n-labels span{transition:translate 350ms var(--spr),color 200ms}
        .n-labels span[data-on]{color:var(--ink);font-weight:650;translate:0 -3px}
        .notch input[type=range]{position:absolute;left:0;right:0;bottom:0;width:100%;height:34px;margin:0;opacity:0;cursor:pointer;z-index:2}
        .n-track{position:relative;height:34px;border-radius:17px;background:#282a34;border:1px solid #383b4a}
        .notch input:focus-visible + .n-track{outline:2px solid var(--accent);outline-offset:3px}
        .n-fill{position:absolute;left:0;top:0;bottom:0;border-radius:17px;background:#ffffff1c;width:calc(var(--v)*(100% - 40px)/4 + 37px);transition:width 450ms var(--spr)}
        .n-track i{position:absolute;top:50%;left:calc(20px + var(--n)*(100% - 40px)/4);width:4px;height:4px;border-radius:50%;background:#6e7488;translate:-50% -50%}
        .n-thumb{position:absolute;top:2px;left:calc(var(--v)*(100% - 40px)/4 + 2px);width:34px;height:28px;border-radius:14px;background:#f4f4f6;box-shadow:0 2px 6px #0006;transition:left 450ms var(--spr),width 300ms var(--spr),margin-left 300ms var(--spr),scale 120ms}
        .notch[data-drag] .n-thumb{width:44px;margin-left:-5px;scale:.96}""",
        """
        const wrap=$('#notch'),rng=$('#rng'),labs=all('.n-labels span'),names=['XS','S','M','L','XL'];
        function sync(){
          const v=+rng.value;wrap.style.setProperty('--v',v);rng.setAttribute('aria-valuetext',names[v]);
          labs.forEach((s,i)=>s.toggleAttribute('data-on',i===v));
          say('已选档位 '+names[v]+'（'+v+' / 4）');
        }
        rng.oninput=sync;
        rng.onpointerdown=()=>wrap.setAttribute('data-drag','');
        const up=()=>wrap.removeAttribute('data-drag');
        window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);window.addEventListener('blur',up);
        $('#next').onclick=()=>{rng.value=String((+rng.value+1)%5);sync()};
        sync();""",
    )

    add(
        'radial-menu',
        'Radial Menu 扇形菜单',
        '点击主按钮展开 4 个圆弧错峰动作；收起时子项自动 inert 屏蔽焦点，按 Esc 关闭并归还焦点。',
        '独立重写自 gallery/originals/gestures.html（radial-menu）。精确复现 200° 起 46.7° 步进、66 px 半径、45 ms 展开 / 30 ms 反向收起错峰与 inert 保护。',
        """
        <div class="stage">
          <div id="rad" class="radial">
            <div id="items" class="r-items" inert>
              <button type="button" data-act="赞同" style="--n:0" aria-label="赞同">♡</button>
              <button type="button" data-act="收藏" style="--n:1" aria-label="收藏">★</button>
              <button type="button" data-act="分享" style="--n:2" aria-label="分享">↗</button>
              <button type="button" data-act="删除" style="--n:3" aria-label="删除">✕</button>
            </div>
            <button id="fab" class="r-main action" type="button" aria-expanded="false" aria-label="展开快捷动作">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>
            </button>
          </div>
        </div>
        <div class="tools"><button id="toggle">切换展开</button></div>""",
        """
        .radial{--spr:cubic-bezier(.3,1.45,.5,1);position:relative;width:190px;height:146px;display:grid;place-items:end center;padding-bottom:10px}
        .r-main{position:relative;z-index:1;width:52px;height:52px;min-height:0;padding:0;border-radius:50%}
        .r-main svg{transition:rotate 400ms var(--spr)}
        .r-main[aria-expanded=true] svg{rotate:45deg}
        .r-items{position:absolute;inset:0;pointer-events:none}
        .r-items button{position:absolute;left:50%;bottom:16px;width:40px;height:40px;min-height:0;padding:0;margin-left:-20px;border-radius:50%;opacity:0;transform:translate(0,0) scale(.2);transition:transform 450ms var(--spr) calc((3 - var(--n))*30ms),opacity 200ms calc((3 - var(--n))*30ms)}
        .radial[data-open] .r-items{pointer-events:auto}
        .radial[data-open] .r-items button{opacity:1;transform:translate(var(--dx),var(--dy)) scale(1);transition-delay:calc(var(--n)*45ms)}""",
        """
        const rad=$('#rad'),fab=$('#fab'),items=$('#items'),btns=all('#items button');let open=false;
        btns.forEach((b,i)=>{
          const a=(200+i*46.7)*Math.PI/180;
          b.style.setProperty('--dx',(Math.cos(a)*66).toFixed(1)+'px');
          b.style.setProperty('--dy',(Math.sin(a)*66+20).toFixed(1)+'px');
        });
        function setOpen(next,moveFocus=true){
          open=next;rad.toggleAttribute('data-open',open);fab.setAttribute('aria-expanded',String(open));items.inert=!open;
          if(moveFocus)(open?btns[0]:fab).focus();
          say(open?'已展开 · 45 ms 正向扇形错峰':'已收起 · 30 ms 反向收拢且子项 inert');
        }
        fab.onclick=$('#toggle').onclick=()=>setOpen(!open);
        btns.forEach(b=>b.onclick=()=>{const name=b.dataset.act;setOpen(false);say('已触发「'+name+'」并归还焦点')});
        document.onkeydown=e=>{if(e.key==='Escape'&&open)setOpen(true&&false)};
        say('已收起 · 子项带 inert 阻断 Tab');""",
    )
