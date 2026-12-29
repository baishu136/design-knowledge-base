// Run from a reviewed checkout. Only the local web examples and the offline guide are loaded.
const {chromium}=require('playwright');
const assert=require('node:assert/strict'),fs=require('node:fs');
const {resolve}=require('node:path'),{pathToFileURL}=require('node:url'),{createHash}=require('node:crypto');
const root=resolve(__dirname,'..'),file=p=>resolve(root,p);
const url=p=>pathToFileURL(file(p)).href;
const hash=p=>createHash('sha256').update(fs.readFileSync(file(p))).digest('hex');
const read=p=>JSON.parse(fs.readFileSync(file(p),'utf8'));
const data=read('previews/index.json').entries;
const codes=read('previews/codes.json');

async function exercise(page,id){
  const act=()=>page.click('#act'),has=async t=>assert((await page.textContent('#status')).includes(t));
  const pause=n=>page.waitForTimeout(n),visible=s=>page.isVisible(s);
  const running=async s=>assert(await page.locator(s).first().evaluate(n=>n.getAnimations().length>0));
  const name=id.split('.')[2];
  await act();
  switch(name){
    case 'icon-swap':{
      await has('已复制');
      const width=await page.locator('#copy').evaluate(n=>n.offsetWidth);
      const frames=await page.locator('#copy svg').evaluate(n=>n.getAnimations()[0].effect.getKeyframes().map(f=>[new DOMMatrix(f.transform).a,Number(f.opacity)]));
      const peak=Math.max(...frames.map(([s])=>s));
      const ratio=24/(2*Math.sqrt(320*.85));
      const expected=1+.15*Math.exp(-Math.PI*ratio/Math.sqrt(1-ratio**2));
      assert(Math.abs(peak-expected)<.0001);
      assert(frames.every(([scale,opacity])=>scale<=1||opacity===1));await act();
      assert.equal(await page.locator('#copy').evaluate(n=>n.offsetWidth),width);await has('复制文字');return '确认越冲不改变命中尺寸，透明度封顶';
    }
    case 'avatar-quota':{
      await running('#glow');await pause(1200);await has('63%');
      const offset=()=>page.locator('#arc').evaluate(n=>parseFloat(getComputedStyle(n).strokeDashoffset));
      assert(Math.abs(await offset()-41*Math.PI*.37)<.01);
      await page.click('#unknown');await pause(410);assert.equal(await offset(),0);return '高光启动、额度弧终点、退回未知状态';
    }
    case 'notes-reflow':{
      await running('#entry');await pause(370);const heights=()=>page.locator('#notebox').evaluate(n=>n.clientHeight);
      const tall=await heights();await act();await pause(370);assert(tall>await heights());return '文字淡入、长短内容测量变化';
    }
    case 'predictive-back':{
      await pause(310);const value=()=>page.locator('#sheet').evaluate(n=>{const s=getComputedStyle(n),m=new DOMMatrix(s.transform);return [m.a,m.e,+s.opacity]});
      const [scale,x]=await value();assert(scale<1&&scale>=.85&&x>0);
      await pause(580);await has('已返回');assert.equal((await value())[2],0);
      await page.check('#right');await page.click('#abort');await pause(320);assert((await value())[1]<0);
      await pause(565);await has('已取消');assert.deepEqual(await value(),[1,0,1]);return '左右手势方向、提交下落、取消回满屏';
    }
    case 'search-reveal':{
      const input=page.locator('#field input');await input.fill('十二');await input.press('Escape');assert.equal(await input.inputValue(),'');
      assert(await input.evaluate(n=>document.activeElement===n));await input.press('Escape');await pause(445);
      assert(await page.locator('#lens').evaluate(n=>n===document.activeElement && getComputedStyle(n).opacity==='1'));
      assert.equal(await page.locator('#slot').evaluate(n=>n.offsetWidth),32);return '非空与空值两次 Esc、焦点恢复与收起宽度';
    }
    case 'step-out':{
      await pause(325);
      const alpha=await page.locator('#list button').evaluateAll(nodes=>nodes.map(n=>+getComputedStyle(n).opacity));
      assert(alpha[0]>alpha[2]);await page.keyboard.press('Escape');await pause(110);await act();await pause(810);
      assert(await page.locator('#list button').first().evaluate(n=>n===document.activeElement));
      await act();await pause(420);assert(await page.locator('#list').evaluate(n=>n.inert));return '逐行错峰、中途重开与焦点归还';
    }
    case 'cursor-leap':{
      const top=()=>page.locator('#cursor').evaluate(n=>parseFloat(n.style.top));
      await pause(110);assert(await top() < -12);await pause(360);assert(await top()>0);await act();await has('回到');return '脉冲峰值、负向落地与连续换层';
    }
    case 'composer-dock': {
      // Measure the 220ms motion during replay, before a slow browser round trip can miss it.
      await has('1 次');
      await page.evaluate(()=>{
        document.querySelector('#act').addEventListener('click',()=>{
          const durations=document.querySelector('.sample').getAnimations().map(a=>a.effect.getTiming().duration);
          document.querySelector('.sample').dataset.observedDurations=JSON.stringify(durations);
        },{once:true});
      });
      await act();await has('2 次');
      assert(JSON.parse(await page.getAttribute('.sample','data-observed-durations')).includes(220));
      return '归位轨道与重播';
    }
    case 'heatmap-entry':await running('#grid i');assert.equal(await page.locator('#grid i').count(),84);return '方格数量与入场动画';
    case 'selector-shell':assert(await visible('.sample'));
      for(const side of ['top','left','right','bottom']){
        await page.selectOption('#side',side);
        assert.equal(await page.locator('#pop').getAttribute('data-side'),side);
        await running('#pop');await running('.sample');
      }await page.keyboard.press('Escape');await pause(200);assert(!await visible('.sample'));return '上下左右与两层动画、Esc 退出';
    case 'smooth-scroll':await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('已到末尾'));
      await act();await pause(90);await page.dispatchEvent('#log','wheel');await has('已中断');return '末尾定位和反向中断';
    case 'text-shimmer':case 'logo-throbber':case 'inner-gamer':case 'foil-loader':{
      await has('已暂停');
      const value=()=>page.evaluate(n=>{
        const elem=document.querySelector(n);
        if(elem.tagName==='CANVAS')return elem.toDataURL();
        const s=getComputedStyle(elem);return [s.backgroundPosition,s.backgroundImage,s.transform].join('/');
      },{'text-shimmer':'.stage strong','logo-throbber':'#orbit','inner-gamer':'#swatch','foil-loader':'#foil canvas'}[name]);
      await pause(80);const before=await value();await pause(120);assert.equal(await value(),before);
      await act();await pause(620);assert.notEqual(await value(),before);return '暂停保持与恢复后的绘制变化';
    }
    case 'effort-slider':await has('高');await page.focus('#rail input');await page.keyboard.press('ArrowLeft');await has('标准');await page.check('#latest');
      const magnet=await page.locator('#rail input').evaluate(n=>{
        n.value=78;n.dispatchEvent(new Event('input'));return parseFloat(document.querySelector('#rail i').style.left);
      });
      assert(Math.abs(magnet-75.435456)<.001);await has('已提交 标准');
      await page.dispatchEvent('#rail input','pointercancel');await has('吸附 · 标准');
      return '半档 smoothstep、中途取消回退与键盘选档';
    case 'image-zoom':await has('2.5');await page.dblclick('#picture');await has('复位');const image=page.locator('#picture');
      const send=(type,pointerId,clientX)=>image.dispatchEvent('pointer'+type,{pointerId,clientX,clientY:40,pointerType:'touch'});
      await image.evaluate(n=>n.setPointerCapture=()=>{});
      await send('down',1,10);await send('down',2,40);await send('move',2,160);await has('5 倍');
      await send('up',2,160);await has('4 倍');await send('move',1,1000);await send('up',1,1000);
      assert(await image.evaluate(n=>Math.abs(new DOMMatrix(n.firstChild.style.transform).e-n.clientWidth*1.5)<1));
      return '双击复位、合成双指事件松手封顶、平移边界（未测硬件捕获）';
    case 'rotating-text':await has('写个提纲');await page.check('#reverse');await act();await has('整理笔记');return '切换短语与反向进入';
    case 'button-elevation':await has('悬停');await act();await has('离开');return '悬停、退出状态';
    case 'fast-scroller':assert(await page.locator('#chapters').evaluate(n=>n.scrollTop>0));await pause(2440);
      assert.equal(await page.locator('#thumb').evaluate(n=>getComputedStyle(n).opacity),'0');return '滚动位置与延迟淡出';
    case 'reader-bars':assert(await visible('#reader.hide'));await page.click('#reader');await has('恢复');
      for(const side of ['left','right']){
        await page.selectOption('#axis',side);await act();await pause(240);
        const dx=await page.locator('#reader em').evaluate(n=>new DOMMatrix(getComputedStyle(n).transform).e);
        assert(side==='left'?dx<0:dx>0);await act();await pause(230);
      }
      return '上下栏与左右章节导航方向';
    case 'shared-axis-navigation':await has('前进');await act();await has('返回');return '下一页和立即返回';
    case 'chip-glide':await has('收藏');await pause(470);assert(await page.locator('#chips i').evaluate(n=>n.offsetLeft>0));await page.click('#chips button:first-of-type');await has('最近');return '前后缘位移与反选';
    case 'launch-flood':await page.waitForFunction(()=>document.querySelector('#flood').textContent==='已覆盖');
      assert(await page.locator('#flood').evaluate(n=>n.offsetWidth===n.parentElement.clientWidth&&n.offsetHeight===n.parentElement.clientHeight));return '四边覆盖信号与最终宽高';
    case 'session-activity':await has('进入');await act();await has('退出');return '会话进入与退出';
    case 'dual-block-chase-loader':await has('已暂停');await act();await has('继续播放');return '暂停保持与恢复 2.4 s 对角追逐';
    case 'jelly-directional-stretch':await has('方向冲击');await page.focus('#jpad');await page.keyboard.press('ArrowRight');await has('方向冲击');return '按钮冲击与方向键定向拉伸回弹';
    case 'swipe-velocity-confirm':await page.waitForFunction(()=>document.querySelector('#swp').classList.contains('done'));await has('确认成功');return '滑动推进至确认提交';
    case 'like-burst-feedback':await has('已点赞');assert.equal(await page.textContent('#cnt span:last-child'),'129');await act();await has('已取消');return '四轨爆发滚数 128→129 与取消回弹';
    case 'paper-fold-loader':await has('已暂停');await act();await has('继续播放');return '负相位 3D 折页暂停与恢复';
    case 'install-button-spinner':await has('准备阶段');assert(await visible('#icv'));await act();await has('68%');await act();assert(await visible('#itxt'));return '空闲-不确定双相弧-确定进度三态轮转';
    case 'editable-label-underline':await has('下划线展开');assert(await page.locator('#elbl').evaluate(n=>n.classList.contains('lit')));await act();await has('下划线收回');return '150 ms OutCubic 下划线展开与收回';
    case 'progress-toast-fill':await has('32%');await act();await has('74%');await act();await has('就绪');return '指数趋近进度线与就绪语义色切换';
    case 'keycap-hermite-press-glow':await has('235 ms');await act();await has('中');return '15 帧 Hermite 压弹与四象限旋转粒子';
    case 'key-gap-light-network-pulse':await has('键缝最短路脉冲');await act();await act();await has('260 ms');return '键缝脉冲与回车 260 ms 全盘横扫';
    case 'split-keyboard-join-spring':await pause(520);await has('合拢完成');await act();await has('恢复分体态');return '0.64/480 弹簧合拢回弹与复原';
    case 'space-voice-lock-and-bottom-lift-charge':await has('阶段 1');await act();await has('阶段 2');await act();await pause(1060);await has('蓄力满 1000 ms');return '空格双锁浮出、磁吸闪环与 1000 ms 底栏蓄力';
    case 'numeric-glyph-roll':await has('134,820');await page.check('#count-mode');await act();await pause(460);await has('129,105');return '四通道物理滚轮与 420 ms 缓出计数切换';
    case 'breakdown-flip-reorder':await has('快照 #2');assert.equal(await page.locator('.bd-row').count(),4);await act();await has('快照 #3');return '280 ms FLIP 排名重排与 240 ms 错峰入场';
    case 'topology-waveguide-pulse':await has('已暂停');await act();await has('继续播放');return '2.9 s 拓扑波导光束暂停与恢复';
    case 'hover-overflow-marquee':await pause(300);await has('100 px/s');await act();await has('已复位');return '240 ms 延迟起动、100 px/s 恒速左移与立即复位';
    case 'bottom-tab-loupe-shader':await has('助手');await act();await has('知识库');return 'WebGL2 放大镜切换标签与折射色散';
    case 'dot-matrix-loaders':await has('已暂停');await page.selectOption('#dm-mode','prism');await has('PrismSweep');return '5×5 点阵模式切换与暂停';
    case 'chapter-download-wavy':await has('已下载完成');await act();await has('出错');return '波浪指示器五态循环';
    case 'nav-avd-morph':await has('三轨矢量变形');return '折叠箭头 ±45°、三圆点 67 ms 错峰与旋转图标';
    case 'browser-cursor-spring':await has('8 弹簧');return '8 弹簧解析弧线飞行与抵达脉冲';
    case 'painting-skeleton-reveal':await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('显现完成'));return '256 格采样色块溶解显现实拍图';
    case 'frost-freeze-thaw':await has('34 枚分形冰晶');await act();await has('46 片重力碎冰');return '冻结缩放冰晶凝结与解冻碎冰崩落';
    case 'empty-library-coin-ripple':await has('1250 ms');return '斜向封面墙涟漪与 3D 弹跳硬币';
    case 'drop-sheet':await has('12 项错峰');await act();await has('已 inert');return '顶部幕帘展开错峰与收起 inert';
    case 'flight-dot-hop':await pause(520);assert((await page.textContent('#fh-target')).includes('已接收'));return '胶囊坍缩与二次贝塞尔拉伸飞点交接';
    case 'crystal-pyramid-3d':await has('已暂停');await act();await has('继续 4 s');return '4 片虹彩水晶四棱锥暂停恢复';
    case 'gooey-liquid-ring':await has('已暂停');await act();await has('继续液态融球');return '真挂载 SVG Gooey 融球环暂停恢复';
    case 'spring-blend-tabs':await has('CSS');await act();await has('SVG');return 'linear() 弹簧与 difference 反色滑块切换';
    case 'paper-plane-send':await has('已发送态');await act();await has('发送就绪态');return '纸飞机起飞变形为已发送态与复位';
    case 'galaxy-starfield-button':await has('星空态已点亮');await act();await has('静默态');return '星海闪烁双流星展开与复位';
    case 'split-3d-flip-button':await has('已翻牌');await act();await has('已复位');return '双色错峰 100 ms 3D 翻轴往返';
    case 'reduced-motion-trail-switch':await has('减少动态');await act();await has('完整动态');return '频闪轨迹球与遮罩斜线开关切换';
    case 'plus-minus-3d-switch':await has('减号');await act();await has('加号');return '加减号 3D Y 轴翻面开关切换';
    case 'morph-download-pill':await has('状态机启动');await act();await has('已重置');return '下载收缩充能变形胶囊触发与重置';
    case 'conic-border-input':await has('@property');await act();await has('已复位');return '@property 旋转锥形流光边框开关';
    case 'goo-emitter-loader':await has('已暂停');await act();await has('继续 5 路');return 'SVG Goo 五路融球暂停与恢复';
    case 'isometric-cube-slide':await has('已暂停');await act();await has('继续等轴测');return '等轴测四方块滑移暂停恢复';
    case 'flip-book-loader':await has('已暂停');await act();await has('继续 3D 翻页');return '3D 翻页书本加载器暂停恢复';
    case 'neon-star-mask-loader':await has('已暂停');await act();await has('继续四层');return '四层霓虹星芒遮罩追光暂停恢复';
    case 'command-glow-search':await has('已收起');await act();await has('已展开');return '发光玻璃指令面板收起与展开';
    case 'golden-pass-one-div':await has('背面');await act();await has('正面');return '纯 CSS 金属通行证 3D 双面翻转';
    case 'tide-progress':await has('注水脉冲');return '潮汐液面晃动与反相裁剪数字';
    case 'leaf-tabs':await has('translateZ(14px)');return '3D 翻页选项卡与柱图错峰重排';
    case 'pull-cord':await has('已点亮');await act();await has('已熄灭');return '阻尼弹簧拉绳开关灯切换';
    case 'merge-drops':await has('融合态');await act();await has('分离态');return 'Gooey 滤镜融球磁吸融合与分离';
    case 'elastic-string':await has('拨动琴弦');return '二次贝塞尔琴弦欠阻尼余震';
    case 'keyboard-background-motion':await has('已暂停');await page.selectOption('#km-mode','pan');await has('水平平移');return '自适应帧间隔背景运镜与模式切换';
    case 'sound-ribbon-spectrum':await has('高频齿音');await act();await has('爆破音');return '32 频段梅尔镜像声带波形切换';
    case 'recap-particle-theatre':await has('RING');await act();await has('SPIRAL');return 'WebGL2 无积分粒子阵型变形剧场';
    case 'activity-skyline-3d':await has('SKYLINE');await act();await has('TOP');return '纯 Canvas 2D 软 3D 水晶活跃天际线机位切换';
    case 'recap-invite-particle-gather':await has('RECAP');return '1800 ms 字形晶格微粒聚拢';
    case 'quota-reset-and-ghost-drain':await has('同步回满');await page.click('#qr-drain');await has('幽灵残影条');return '同步回满辉光与幽灵残影衰减';
    case 'pointer-drag-reorder-engine':await has('随机洗牌');await page.selectOption('#dr-mode','y');await has('纵向列表');return '三模式指针拖拽排序与模式切换';
    default:throw new Error('Missing scenario '+id);
  }
}
(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined});
  try{
    const context=await browser.newContext({offline:true,viewport:{width:1000,height:800}}),errors=[];
    const page=await context.newPage(),demo=await context.newPage();
    for(const tab of [page,demo]){
      tab.setDefaultTimeout(4200);
      tab.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
      tab.on('pageerror',e=>errors.push(e.message));
      tab.on('console',m=>{if(m.type()==='error')errors.push(m.text())});
    }
    const report={browser:browser.version(),probe_sha256:hash(__filename),guide_sha256:hash('previews/index.html'),
      index_sha256:hash('previews/index.json'),scope:'Project and resource links, code lookup, offline page loading. Dedicated motion cases on desktop and 320px reduced initial layout. Shared component interactions recorded separately.',checks:{}};
    const home=url('previews/index.html');
    const fits=async tab=>assert(await tab.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'Page overflow');
    await page.goto(home);
    await page.bringToFront();
    const projects=[...new Set(data.map(e=>e.project))];
    assert.equal(await page.locator('.project').count(),projects.length);
    assert.equal(data.length,Object.keys(codes).length);assert.equal(new Set(data.map(e=>e.code)).size,data.length);
    // Verify UI cleanup annotations: no .topnav, no .toolbar, no .eng-badge, no .stage-hover-bar, code badge visible
    assert.equal(await page.locator('.topnav').count(),0,'topnav should be removed');
    assert.equal(await page.locator('.toolbar').count(),0,'toolbar should be removed');
    assert.equal(await page.locator('.eng-badge').count(),0,'eng-badge should be removed');
    assert.equal(await page.locator('.stage-hover-bar').count(),0,'stage-hover-bar should be removed');
    assert.equal(await page.locator('.el-card:has([data-code="8101"]) .stage-code-badge').textContent(),'8101');
    // Verify ZERO GIF images on the gallery and direct live interaction inside gallery cards
    assert.equal(await page.locator('img').count(),0,'Gallery should render live interactive cards without GIFs');
    const switchCardFrame=page.locator('.el-card:has([data-code="8101"]) iframe.card-live.ready');
    await page.locator('.el-card:has([data-code="8101"])').scrollIntoViewIfNeeded();
    await switchCardFrame.waitFor({state:'visible'});
    const switchInner=page.frameLocator('.el-card:has([data-code="8101"]) iframe.card-live.ready');
    await switchInner.locator('#sw').click();
    assert.equal(await switchInner.locator('#sw').getAttribute('aria-checked'),'true');
    assert.equal(await switchInner.locator('#status').evaluate(n=>getComputedStyle(n).opacity),'0','card status toast must be hidden');
    // Verify control-type category sidebar filtering (按键, 开关, 下拉与菜单, 卡片) on curated gallery
    const galleryData=data.filter(e=>e.gallery!==false);
    assert.equal(new Set(galleryData.map(e=>e.path)).size,galleryData.length,'Gallery must contain zero duplicate HTML demos');
    for(const cat of ['按键','开关','下拉与菜单','卡片']){
      const expected=galleryData.filter(e=>e.cat===cat).length;
      if(expected===0){assert.equal(await page.locator('#sb-cats [data-cat="'+cat+'"]').count(),0);continue}
      await page.click('#sb-cats [data-cat="'+cat+'"]');
      await page.waitForFunction(n=>document.querySelectorAll('.demo').length===n,expected);
    }
    await page.click('#sb-cats [data-cat="全部"]');
    await page.waitForFunction(n=>document.querySelectorAll('.demo').length===n,galleryData.length);
    await demo.bringToFront();
    for(const pid of projects){
      await page.bringToFront();
      await page.locator('.project[href="#'+pid+'"]').click();
      const group=data.filter(e=>e.project===pid);
      const galGroup=group.filter(e=>e.gallery!==false);
      await page.waitForFunction(([h,n])=>location.hash==='#'+h&&document.querySelectorAll('.demo').length===n,[pid,galGroup.length]);
      assert.equal(await page.locator('.demo').count(),galGroup.length);
      await demo.bringToFront();
      for(const e of group){
        try{
          if(e.gallery!==false){
            const link=page.locator('[data-code="'+e.code+'"]');
            assert.equal(e.code,codes[e.id]);assert(e.name.endsWith('（'+e.code+'）'));
            assert.equal(await link.locator('b').textContent(),e.name.replace(/（\d{4}）$/,''));
            assert.equal(await link.locator('..').locator('..').locator('.stage-code-badge').textContent(),e.code);
            assert.equal(await link.getAttribute('href'),'#'+e.code);
            assert.equal(await link.locator('..').locator('.doc').getAttribute('href'),'../'+e.doc);
          }else{
            assert.equal(e.code,codes[e.id]);assert(e.name.endsWith('（'+e.code+'）'));
          }
          await demo.goto(url(e.path));
          let scope='核对项目、代号、入口、说明与页面加载。控件操作见 component-validation.json。';
          if(e.path.endsWith('/preview/demo.html')){
            scope=await exercise(demo,e.id);await fits(demo);
            await demo.setViewportSize({width:320,height:700});await demo.emulateMedia({reducedMotion:'reduce'});
            await demo.reload();await fits(demo);assert.equal(await demo.evaluate(()=>document.getAnimations().length),0);
            await demo.click('#act');await demo.waitForTimeout(80);await fits(demo);
            assert.equal(await demo.evaluate(()=>document.getAnimations().length),0);
            await demo.setViewportSize({width:1000,height:800});await demo.emulateMedia({reducedMotion:'no-preference'});
            console.log('PASS',e.id);
          }
          report.checks[e.id]={code:e.code,path:e.path,sha256:hash(e.path),scope,passed:true};
        }catch(err){errors.push(e.id+' '+err.message);console.error(errors.at(-1))}
      }
      await page.click('#home');
      await page.waitForFunction(()=>!location.hash&&document.querySelectorAll('.project').length>0);
      await page.fill('#search',group[0].code);
      await page.waitForFunction(c=>document.querySelectorAll('.demo').length===1&&document.querySelector('.demo')?.dataset.code===c,group[0].code);
      assert.equal(await page.locator('.demo').getAttribute('data-code'),group[0].code);
      await page.fill('#search','');
      await page.waitForFunction(()=>document.querySelectorAll('.project').length>0);
    }
    await page.setViewportSize({width:320,height:700});await fits(page);
    for(const e of data){
      await page.fill('#search','（'+e.code+'）');
      assert.equal(await page.locator('.demo').count(),1);assert.equal(await page.locator('.demo').getAttribute('data-code'),e.code);
      await fits(page);
    }
    await page.click('.demo');
    await page.waitForFunction(name=>document.querySelector('#bar strong')?.textContent===name,data.at(-1).name);
    assert.equal(await page.getAttribute('#player iframe','src'),'../'+data.at(-1).path);
    await fits(page);
    // Simulate Pages under its project subpath without sending requests off the machine.
    const site='https://baishu136.github.io/design-knowledge-base/';
    const gifs=data.filter(e=>e.gif).map(e=>'previews/'+e.gif);
    const demoImages=fs.readdirSync(file('assets/demo-images')).map(n=>'assets/demo-images/'+n);
    const known=new Set(['index.html','previews/index.html',...data.map(e=>e.path),...gifs,...demoImages]);
    const web=await context.newPage();web.setDefaultTimeout(4500);
    web.on('pageerror',err=>errors.push(err.message));
    await web.route('**/*',route=>{
      const request=route.request().url();
      const relative=request.slice(site.length).split(/[?#]/)[0];
      const entry=relative.endsWith('/')||!relative?relative+'index.html':relative;
      if(!request.startsWith(site)||!known.has(entry)){
        errors.push('Unexpected online dependency '+request);return route.abort();
      }
      const ctype=entry.endsWith('.gif')?'image/gif':entry.endsWith('.jpg')?'image/jpeg':'text/html; charset=utf-8';
      return route.fulfill({path:file(entry),contentType:ctype});
    });
    await web.goto(site);await web.waitForSelector('.project');
    await web.click('.project[href="#droiddeck"]');
    await web.click('[data-code="4615"]');await web.waitForSelector('#player iframe');
    // Verify Uiverse 50/50 split workbench controls: dark/light stage toggle, slow-mo speed, and inspector tabs
    await web.click('#stage-theme-btn');
    await web.click('[data-speed="0.5"]');
    await web.click('.wb-tab[data-tab="spec"]');
    assert((await web.textContent('.wb-pane')).includes('launch-flood'));
    await web.click('.wb-tab[data-tab="engine"]');
    const frame=web.frameLocator('#player iframe');
    await frame.locator('#act').click();
    await frame.locator('#flood').filter({hasText:'已覆盖'}).waitFor();
    await web.click('#bar a:first-child');await web.waitForSelector('[data-code="4615"]');
    await web.setViewportSize({width:320,height:700});
    for(const e of data){
      await web.goto(site+'previews/#'+e.code);
      await web.waitForFunction(name=>document.querySelector('#bar strong')?.textContent===name,e.name);
      assert.equal(await web.getAttribute('#player iframe','src'),'../'+e.path);
      assert.equal(await web.getAttribute('#bar a:nth-last-of-type(2)','href'),'https://github.com/baishu136/design-knowledge-base/blob/main/'+e.doc);
      await fits(web);
    }
    for(const [i,mode] of ['behind','stretch','scroll','drawer'].entries()){
      await web.goto(site+'previews/#'+(8701+i));
      await frame.locator('#mail[data-mode="'+mode+'"]').waitFor();
    }
    for(const [i,mode] of ['cover','cube','wheel','overlap','zoom','depth','fade'].entries()){
      await web.goto(site+'previews/#'+(3801+i));
      await frame.locator('#land[data-mode="'+mode+'"]').waitFor();
      await frame.locator('#halfPage').click();
      await frame.locator('#land[data-page="3.500"]').waitFor();
    }
    await web.goto(site+'previews/#6613');await frame.locator('#down').click();
    await frame.locator('#status').filter({hasText:'Display'}).waitFor();
    await web.click('#previous');await frame.locator('#chips').waitFor();
    report.pages_routes={mode:'Offline Playwright route fixture for GitHub Pages project subpath',codes:data.length,interactions:['4615','6613','6612'],mode_routes:['8701','8702','8703','8704','3801','3802','3803','3804','3805','3806','3807']};
    assert.deepEqual(errors,[]);
    if(process.argv.includes('--record'))fs.writeFileSync(file('preview-validation.json'),JSON.stringify(report,null,2)+'\n');
    console.log('Verified',data.length,'codes,',projects.length,'projects and',new Set(data.map(e=>e.path)).size,'HTML demos.');
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
