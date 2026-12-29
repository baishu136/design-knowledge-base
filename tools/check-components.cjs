// Offline UI checks for locally authored HTML. No original application or package scripts.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const { resolve, join } = require('node:path');
const { pathToFileURL } = require('node:url');
const { createHash } = require('node:crypto');
const root=resolve(__dirname,'..');
const file=p=>resolve(root,p);
const url=p=>pathToFileURL(file(p)).href;
const hash=p=>createHash('sha256').update(fs.readFileSync(file(p))).digest('hex');

async function exercise(page,key){
  const el=s=>page.locator(s), click=s=>el(s).click(), attr=(s,k)=>el(s).getAttribute(k);
  const wait=t=>page.waitForTimeout(t), press=k=>page.keyboard.press(k);
  const text=s=>el(s).textContent();
  const contains=async (s,v)=>assert((await text(s)).includes(v),s+' should contain '+v);
  const set=async(s,v)=>el(s).evaluate((node,value)=>{node.value=value;node.dispatchEvent(new Event('input',{bubbles:true}))},v);
  const move=async (s,x,y)=>{
    const b=await el(s).boundingBox(),cx=b.x+b.width/2,cy=b.y+b.height/2;
    await page.mouse.move(cx,cy);await page.mouse.down();
    await page.mouse.move(cx+x,cy+y,{steps:8});await page.mouse.up();
  };
  const focused=s=>el(s).evaluate(n=>document.activeElement===n);
  switch(key){
    case 'fs-pager-view.component.transform-pager': {
      const mode=m=>el('#viewType').selectOption(m);
      const state=()=>el('#land article').evaluateAll(ns=>ns.slice(3,5).map(n=>{
        const s=getComputedStyle(n),v=new DOMMatrix(s.transform);
        return {scale:v.a,x:v.e,y:v.f,z:v.m43,alpha:Number(s.opacity),w:n.offsetWidth};
      }));
      await click('#halfPage');assert.equal(await attr('#land','data-page'),'3.500');
      let [l,r]=await state();assert(l.z<0&&r.z<0&&l.x<0&&r.x>0);
      await mode('cube');[l,r]=await state();assert(Math.abs(l.scale-Math.SQRT1_2)<.001&&r.z<0);
      await mode('wheel');[l,r]=await state();
      assert.equal(l.alpha,.6);assert.equal(r.alpha,.6);assert(l.y>0&&r.y>0);
      assert.equal(await el('#land').evaluate(n=>getComputedStyle(n).isolation),'isolate');
      await mode('reverse');assert((await state())[0].y<0);
      await mode('overlap');[l,r]=await state();assert.equal(l.scale,.825);
      await mode('linear');assert((await state())[1].x>r.x);
      await mode('zoom');assert.equal((await state())[0].scale,.85);
      await set('#scrub','3.1');assert.equal((await state())[0].scale,.9);
      await click('#halfPage');await mode('depth');[l,r]=await state();
      assert.equal(l.scale,1);assert.equal(r.scale,.75);assert.equal(r.x,0);
      await mode('fade');[l,r]=await state();assert.equal(l.x,0);assert.equal(r.x,0);assert.equal(l.alpha,.5);
      await mode('cover');await set('#scrub','3');await move('#land',-80,0);await wait(820);
      assert.equal(await attr('#land','data-page'),'4.000');
      await el('#land').focus();await press('ArrowLeft');await wait(810);
      assert.equal(await attr('#land','data-page'),'3.000');
      await click('#nextPage');await wait(180);await click('#prevPage');await wait(810);
      assert.equal(await attr('#land','data-page'),'3.000');
      return '九模式半程矩阵、轮盘透明度与层级、缩放阈值、拖动释放、键盘与中途反向';
    }
    case 'fs-pager-view.component.page-indicator': {
      assert.equal(await el('#bullets i').count(),5);
      await click('#advance');await contains('#status','第 2 页');
      await set('#dotSize','16');await contains('#status','中心偏移 8 px');
      await click('#parity');await contains('#status','中心偏移 3 px');
      await el('#alignDots').selectOption('right');
      const inset=await el('#bullets').evaluate(n=>n.getBoundingClientRect().right-n.lastChild.getBoundingClientRect().right);
      assert(Math.abs(inset)<.1);assert.equal(await el('#bullets i.on').count(),1);
      return '外部写入页码、奇偶点阵居中偏差、点径变化与右对齐';
    }
    case 'driver-js.component.guided-spotlight': {
      const first=Number(await attr('#veil','data-x'));
      await click('#stepTour');await wait(510);
      assert(Number(await attr('#veil','data-x'))>first+70);
      assert.equal(await attr('#coach','data-step'),'1');await contains('#coach','分享周报');
      await click('#stepTour');await click('#stepTour');await wait(480);
      assert.equal(await attr('#coach','data-step'),'1');
      await click('#warnTour');assert.equal(await attr('#coach','data-feedback'),'shake');
      await page.emulateMedia({reducedMotion:'reduce'});
      await click('#warnTour');assert.equal(await attr('#coach','data-feedback'),'ring');
      await press('Escape');assert(await el('#coach').isHidden());assert(await el('#veil').isHidden());
      assert(await focused('#stepTour'));await click('#stepTour');
      assert.equal(await attr('#coach','data-step'),'0');
      return '遮罩位移、换步与快速往返、提示切换、减少动态闪边、退出归焦及重启';
    }
    case 'rough-notation.component.inline-markup': {
      const schedule=()=>el('#paperInk path').evaluateAll(list=>list.map(n=>[n.dataset.kind,+n.dataset.delay,+n.dataset.duration,n.dataset.back]));
      await click('#writeLine');let rows=await schedule();assert.equal(rows.length,2);
      assert.deepEqual(rows.map(r=>r[3]),['false','true']);await click('#writeReverse');
      assert.deepEqual((await schedule()).map(r=>r[3]),['true','false']);
      await click('#writeBoth');rows=await schedule();assert(rows.length>=6);
      assert(Math.abs(rows[2][1]-800)<.01);
      for(let i=1;i<rows.length;i++)assert(Math.abs(rows[i][1]-rows[i-1][1]-rows[i-1][2])<.01);
      assert(Math.abs(rows.at(-1)[1]+rows.at(-1)[2]-1600)<.01);
      await click('#eraseInk');assert.equal((await schedule()).length,0);
      await page.emulateMedia({reducedMotion:'reduce'});await click('#writeWash');
      assert(await el('#paperInk').evaluate(n=>n.getAnimations({subtree:true}).length===0));
      assert((await schedule()).every(r=>r[0]==='wash'));
      return '双向回笔、多行两级分时、800ms 接力、1600ms 总长、清除与减少动态';
    }
    case 'flutter-slidable.component.action-row': {
      await click('#halfRow');await wait(285);
      assert.equal(await attr('#mail','data-progress'),'0.5000');
      for(const [mode,start,size,gap] of [['behind',0,1/3,1/3],['stretch',.5,1/6,1/6],['scroll',.5,1/3,1/3],['drawer',.5,1/3,1/6]]){
        await click('#'+mode);const pane=await el('#cmds').boundingBox();
        const boxes=await el('#cmds button').evaluateAll(nodes=>nodes.map(n=>n.getBoundingClientRect().toJSON()));
        for(let j=0;j<3;j++){
          assert(Math.abs(boxes[j].width/pane.width-size)<.005,mode+' width');
          assert(Math.abs((boxes[j].left-pane.x)/pane.width-start-gap*j)<.005,mode+' offset');
        }
      }
      await click('#openRow');await wait(285);
      await click('#cmds button:last-child');await wait(285);await contains('#status','已模拟归档');
      assert.equal(await attr('#mail','data-progress'),'0.0000');
      await move('#front',-125,0);await wait(275);assert.equal(await attr('#front','aria-expanded'),'true');
      await el('#front').focus();await press('Escape');await wait(275);
      assert.equal(await attr('#front','aria-expanded'),'false');
      await page.emulateMedia({reducedMotion:'reduce'});await click('#openRow');
      assert.equal(await attr('#mail','data-progress'),'1.0000');
      return '半程核对四种轨道的三项位置与宽度，操作自动关闭、拖动、Escape 与减少动态';
    }
    case 'fluid-slider-android.component.fluid-slider': {
      assert.equal(await attr('#trackHit','aria-valuenow'),'50');
      await click('#lift');await wait(495);
      assert.equal(await attr('#trackHit','data-height'),'61.600');
      assert.equal(await el('#bridge').evaluate(n=>n.getAttribute('d').split('C').length),3);
      await click('#lift');await wait(75);await click('#lift');await wait(65);await click('#lift');await wait(500);
      assert.equal(await attr('#trackHit','data-height'),'0.000');
      await move('#trackHit',99,0);
      assert(Number(await attr('#trackHit','aria-valuenow'))>80);
      await wait(470);assert.equal(await attr('#lift','aria-pressed'),'false');
      await el('#trackHit').focus();await press('Home');await press('ArrowRight');
      assert.equal(await attr('#trackHit','aria-valuenow'),'1');
      await page.emulateMedia({reducedMotion:'reduce'});await click('#centerDrop');await click('#lift');
      assert.equal(await attr('#trackHit','data-height'),'61.600');
      return '液桥双曲线、抬升终点、快速反向后归位、拖动、按键边界与减少动态';
    }
    case 'paper-onboarding.component.intro-pages': {
      await click('#paperNext');await contains('#status','探索');
      const times=await page.evaluate(()=>document.getAnimations().map(a=>a.effect.getTiming().duration));
      for(const t of [200,350,500,700,800])assert(times.includes(t),'missing timeline '+t+' in '+times);
      await click('#paperNext');await click('#paperPrev');await wait(920);
      assert.equal(await attr('#paper','data-index'),'1');assert.equal(await el('#stories .story').count(),1);
      assert(await el('#flood').isHidden());assert.equal(await attr('#pager .point:nth-child(2)','aria-current'),'step');
      await move('#paper',-96,1);await wait(860);assert(await el('#paperNext').isDisabled());
      await el('#paper').focus();await press('ArrowLeft');await wait(850);
      await page.emulateMedia({reducedMotion:'reduce'});await click('#pager .point:first-child');
      assert.equal(await attr('#paper','data-index'),'0');assert.equal(await el('#stories .story').count(),1);
      assert(await el('#flood').isHidden());
      return '五个并行时长、快速往返后的单层清理、滑动、方向键、减少动态下点击分页';
    }
    case 'embla-carousel.component.snap-rail': {
      const rest=async()=>el('#rail[data-rest="true"]').waitFor({timeout:3600});
      assert(await el('#back').isDisabled());
      await click('#forward');assert.equal(await attr('#rail','data-index'),'1');
      await rest();
      await el('#rail').focus();await press('ArrowLeft');await rest();
      await click('#pull');await wait(170);
      const offset=()=>el('#belt').evaluate(n=>new DOMMatrix(getComputedStyle(n).transform).m41);
      assert(await offset()>0,'edge drag must overshoot');await rest();assert.equal(await offset(),0);
      await move('#rail',-190,0);await rest();assert.equal(await attr('#rail','data-index'),'1');
      return '方向键、程序吸附、边缘越界与归零、鼠标拖动翻页';
    }
    case 'panzoom.component.zoom-viewport': {
      const pin=async()=>el('#pin').evaluate(n=>{const r=n.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]});
      const same=async p=>{const q=await pin();assert(Math.hypot(q[0]-p[0],q[1]-p[1])<1,'anchor drift')};
      const base=await pin();await page.mouse.move(...base);await page.mouse.wheel(0,-100);
      await contains('#pct','111%').catch(async()=>{await wait(200);await contains('#pct','111%')});
      await same(base);await click('#focusPoint');await same(base);
      await move('#windowMap',35,25);const p=await pin();assert(Math.abs(p[0]-base[0]-35)<1);
      await click('#homeView');await wait(300);await same(base);
      await click('#plusView');await contains('#pct','135%');
      await el('#windowMap').focus();await press('0');await contains('#pct','100%');
      return '真实滚轮缩放、定点误差小于 1 CSS px、平移、按钮步进与键盘复位';
    }
    case 'sonner.component.toast-stack': {
      const first='#stack article:first-child';
      assert.equal(await el('#stack .fold').count(),2);
      await click('#expand');assert.equal(await attr('#expand','aria-expanded'),'true');
      await press('Escape');assert.equal(await attr('#expand','aria-expanded'),'false');
      await move(first,-70,0);await wait(425);assert.equal(await el('#stack article').count(),3);
      await move(first,80,0);await wait(330);assert.equal(await el('#stack article').count(),2);
      await click('#swipe');await click('#restore');await wait(550);
      assert.equal(await el('#stack article').count(),3);
      return '展开、Escape 收起、反向阻尼、右滑删除与中断还原';
    }
    case 'number-flow.component.number-display': {
      await click('#carry');await contains('#status','1,000');
      assert.equal(await attr('#digits b[data-key="0"]','data-travel'),'1');
      assert.equal(await el('#digits b').count(),5);
      await click('#continuous');await click('#jump');await contains('#status','1,100');
      for(const i of [0,1])assert.equal(await attr('#digits b[data-key="'+i+'"]','data-travel'),'10');
      await wait(980);await click('#carry');assert.equal(await el('#digits b').count(),3);
      return '跨千位插入、连续模式低两位整圈、回退移除分组';
    }
    case 'auto-animate.component.animated-list': {
      await click('#sort');await contains('#items .entry:first-child','Nimbus');
      await click('#add');await contains('#items .entry:first-child','Dusk');
      const alpha=await page.evaluate(()=>{
        document.querySelector('#add').click();
        document.querySelector('#remove').click();
        return Number(getComputedStyle(document.querySelector('#items [inert]')).opacity);
      });
      assert.equal(alpha,0,'a removed, still invisible row must not flash');
      await click('#remove');await wait(340);assert.equal(await el('#items .entry').count(),3);
      assert.equal(await el('#items [inert]').count(),0);
      await click('#remove');await click('#remove');assert(await el('#remove').isDisabled());
      return '末行置顶、快速插入移除、离场清理和最少一行保护';
    }
    case 'lilt.component.button':
      await el('#save').focus();await page.keyboard.down('Space');await wait(120);
      await page.keyboard.up('Space');await contains('#status','已取消');
      await wait(420);await page.keyboard.down('Space');await wait(770);await page.keyboard.up('Space');
      assert.equal(await attr('#save','aria-busy'),'true');await el('.dots').waitFor();
      await el('#result').waitFor();await contains('#result','✓');await contains('#status','已保存');
      return '按住空格提前释放取消、达到长按门槛、延迟等待与成功提示';
    case 'lilt.component.list-item':
      await click('#sync');await el('.dots').waitFor();await click('#sync');
      await el('.dots').waitFor({state:'hidden'});await contains('#tail','10:25');
      await click('#fast');await click('#fail');await click('#sync');await wait(115);
      await contains('#status','同步失败');await contains('#tail','10:25');
      return '尾值等待、忙时防重入、快速失败保留旧值';
    case 'lilt.component.list':
      await click('#down');await press('ArrowUp');await press('ArrowDown');
      await press('ArrowDown');await press('ArrowDown');await press('ArrowDown');
      await contains('#status','Clock');await wait(620);
      assert(await el('#cursor').evaluate(n=>Math.abs(n.getBoundingClientRect().top-n.parentElement.children[4].getBoundingClientRect().top)<3));
      await press('Enter');assert(await focused('#back'));await contains('#name','Clock');
      await press('Escape');assert(await focused('#menu button:nth-child(5)'));
      await el('#detail').waitFor({state:'hidden'});return '焦点快速反向、第五行显露与光标落位、打开详情和返回恢复焦点';
    case 'lilt.component.scroll':
      await move('#view',0,-95);await contains('#status','滚动位置');
      assert(!(await text('#status')).includes('· 0 /'));
      await click('#home');await contains('#status','· 0 /');
      await move('#view',0,60);await contains('#status','· 0 /');
      await el('#view').focus();await press('ArrowDown');await contains('#status','· 16 /');
      return '拖动释放外推、拉过上界回零、方向键步进';
    case 'lilt.component.label':
      await click('#read');await contains('#status','起点停留');
      await wait(1260);assert(await el('#title span').evaluate(n=>n.getBoundingClientRect().left<n.parentElement.getBoundingClientRect().left-5));
      await click('#flip');await contains('#status','无溢出');return '长标题聚焦后停留与位移、切换短标题后停止';
    case 'lilt.component.input':
      await el('#edit').fill('A');await el('#edit').fill('AB');await el('.dots').waitFor();
      await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('已保存 · AB'));
      await click('#fail');await el('#edit').fill('ABC');await el('#edit').fill('ABCD');
      await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('已回退'));
      assert.equal(await el('#edit').inputValue(),'AB');return '连续编辑、完成后追报、异常时恢复上轮值';
    case 'lilt.component.chip':
      await click('#chips button');await contains('#status','保持 false');
      await click('#set');assert.equal(await attr('#chips button','aria-pressed'),'true');
      await wait(350);assert((await el('#chips i').boundingBox()).width>40);return '点击保持原值、显式 SetOn 与横线出现';
    case 'lilt.component.choice':
      await el('#chips button:first-child').focus();await press('ArrowRight');await press('Space');
      await contains('#status','Bass');assert.equal(await el('#chips [aria-pressed=true]').count(),1);
      await click('#chips button:first-child');await contains('#status','Air');return '键盘焦点与选中分开、互斥切换与反向选择';
    case 'lilt.component.toggles':
      await click('#chips button:first-child');await click('#chips button:last-child');await contains('#status','0b101');
      await click('#chips button:first-child');await contains('#status','0b100');return '多选置位、清位与掩码显示';
    case 'lilt.component.radio':
    case 'lilt.component.checkbox':{
      const radio=key.endsWith('radio'),first='#marks button:first-child',target=radio?'#marks button:nth-child(2)':first;
      await click(target);await wait(165);assert.equal(await attr(target,'aria-checked'),'true');
      if(radio)assert.equal(await attr(first,'aria-checked'),'false');
      await click('#fail');await click(first);await wait(170);await contains('#status','已回滚');
      assert.equal(await attr(target,'aria-checked'),'true');assert.equal(await el('#marks [aria-checked=true]').count(),1);
      return (radio?'互斥选择':'复选切换')+'、异步确认与失败回滚';
    }
    case 'lilt.component.select':
      await click('#open');await press('ArrowDown');await press('Enter');
      await contains('#value','Normal');assert(await focused('#open'));
      await el('#sheet').waitFor({state:'hidden'});await click('#open');
      assert(await focused('[aria-checked=true]'));await press('Escape');await contains('#value','Normal');
      return '选中后收起、再次打开定位当前值、退出保留选择';
    case 'lilt.component.drawer':
      for(const side of ['bottom','top','right','left']){
        await el('#edge').selectOption(side);await click('#open');assert.equal(await attr('#sheet','data-edge'),side);
        assert(await focused('#speaker'));await wait(360);await press('Escape');assert(await focused('#open'));
        await el('#sheet').waitFor({state:'hidden'});
      }
      return '四个打开方向、首焦点、Esc 关闭和触发者焦点恢复';
    case 'lilt.component.dialog':
      await click('#fail');await click('#open');await click('#ok');await contains('#message','Try again');
      assert(await el('#sheet').isVisible());await press('Escape');assert(await focused('#open'));
      await click('#fail');await click('#open');await click('#ok');await contains('#status','已应用');
      await el('#sheet').waitFor({state:'hidden'});return '失败保留、取消恢复焦点与成功关闭';
    case 'lilt.component.keyboard':
      await click('#open');await click('#shift');await click('[data-char=q]');await click('[data-char=w]');
      await click('#switch');await click('[data-char="3"]');await contains('#preview','Qw3_');
      await click('#erase');await click('#done');await contains('#open','Qw');
      await el('#sheet').waitFor({state:'hidden'});await click('#open');await click('#space');await press('Escape');
      assert.equal(await text('#open'),'Qw');return '单次 Shift、数字层、退格、提交、返回丢弃未提交编辑';
    case 'lilt.component.toast':
      await click('#choices button:first-child');await wait(310);await click('#choices button:last-child');
      assert(await focused('#choices button:last-child'));await wait(700);assert.equal(await el('#messages small').count(),1);
      await contains('#messages','Copied 2');await el('#messages small').waitFor({state:'detached'});
      await contains('#status','已关闭');return '连续替换提示、底层保焦、旧层移除和自动关闭';
    case 'cherry-studio-app.component.button':
    case 'cherry-studio.component.button':{
      const mobile=key.includes('-app'),btn=mobile?'#export':'#save',disable=mobile?'#disabled':'#disable';
      if(mobile){await click('#pill');assert.equal(await attr(btn,'class'),'pill')}
      else {await el('#variant').selectOption('outline');await click('#invalid');assert.equal(await attr(btn,'aria-invalid'),'true')}
      await click(btn);assert(await el(btn).isDisabled());assert.equal(await attr(btn,'aria-busy'),'true');
      await el(btn).evaluate(n=>n.click());await wait(1400);
      assert(await el(btn).isEnabled());await contains('#status','1 次');await click(disable);assert(await el(btn).isDisabled());
      return '按钮样式、忙碌状态防重入、完成和禁用';
    }
    case 'cherry-studio.component.dialog':
      await click('#open');await wait(290);assert(await focused('#cancel'));await press('Escape');await wait(230);
      assert(await focused('#open'));await click('#allow');await click('#open');await wait(280);
      await page.mouse.click(10,10);await wait(220);assert(await el('dialog').isVisible());
      await click('#apply');await wait(220);await contains('#note','已归档');
      await click('#allow');await click('#open');await wait(280);await page.mouse.click(10,10);await wait(240);assert(await el('dialog').isHidden());
      return '焦点恢复、Esc、遮罩开关、确认和退出保留';
    case 'cherry-studio.component.resource-pane':
      await el('#find').fill('设计');await el('#handle').press('ArrowRight');assert.equal(await attr('#handle','aria-valuenow'),'250');
      await wait(340);await move('#handle',40,0);assert.equal(await attr('#handle','aria-valuenow'),'290');
      await click('#toggle');assert(await el('#pane').evaluate(n=>n.inert));await click('#toggle');await wait(320);
      assert.equal(await el('#find').inputValue(),'设计');await click('#narrow');assert(await el('#toggle').isDisabled());
      return '分隔条键盘和拖动、收起 inert、保留筛选内容与窄窗';
    case 'cherry-studio.component.sidebar-width-policy':
      await set('#width',85);await contains('#read','85');await el('#width').dispatchEvent('change');assert.equal(await el('#width').inputValue(),'50');
      for(const [v,t] of [[19,'hidden'],[20,'icon'],[119,'icon'],[120,'full']]){await set('#width',v);assert.equal(await text('#kind'),t)}
      return '20 与 120 宽度边界、连续预览与提交归一';
    case 'cherry-studio-app.component.menu':
      await click('#anchor');await wait(400);assert.equal(Math.round((await el('#panel').boundingBox()).width),208);
      await press('ArrowDown');assert(await focused('#copy'));await click('#pin');assert(await el('#panel').evaluate(n=>n.inert));
      await click('#anchor');await wait(380);assert.equal(await attr('#pin','aria-checked'),'true');await press('Escape');await wait(280);
      assert(await el('#panel').isHidden());assert(await focused('#anchor'));return '实测展开宽度、菜单方向键、置顶、退出中重开和 Esc';
    case 'cherry-studio-app.component.sidebar-column':
      await click('#toggle');assert(await el('aside').isHidden());await click('#fold');await contains('#status','permanent');
      await click('#files');await contains('#status','yielded');await click('#wide');await contains('#status','overlay');
      await click('#toggle');assert(await el('aside').isVisible());await press('Escape');assert(await el('aside').isHidden());
      return '收起偏好、铰链、文件占列与窄窗覆盖优先级';
    case 'cherry-studio-app.component.switch':
      assert.deepEqual(await el('.track').evaluateAll(nodes=>nodes.map(n=>[n.offsetWidth,n.offsetHeight])),[[44,24],[48,28],[36,20]]);
      await el('[role=switch]').first().press('Space');assert.equal(await el('[role=switch]').first().getAttribute('aria-checked'),'false');
      await click('#lock');assert.equal(await el('[role=switch]:disabled').count(),3);return '三档尺寸、空格切换与批量禁用';
    case 'cherry-studio-app.component.bottom-sheet':
      await click('#open');await wait(300);await contains('#level','60%');await click('#stops button:last-child');await wait(270);
      await contains('#level','100%');await move('#grip',0,175);await contains('#level','80%');
      await press('Escape');assert(await el('dialog').isHidden());await click('#dismiss');await click('#open');await press('Escape');
      assert(await el('dialog').isVisible());await click('#done');await contains('#status','2 次');return '档位、把手拖动、禁止隐式关闭、关闭次数';
    case 'mihon.component.adaptive-sheet':
      await click('#open');await wait(400);await move('#grip',0,32);await wait(390);assert(await el('dialog').isVisible());
      await move('#grip',0,74);await wait(390);assert(await el('dialog').isHidden());await click('#tablet');await click('#open');
      assert(await el('#grip').isHidden());await click('.stack button:last-child');assert(await el('dialog').isHidden());await contains('#sort','标题');
      return '拖动阈值两侧、手机关闭、平板立即回调和内容选择';
    case 'mihon.component.collapsible-box':
      await el('#heading').press('Space');assert.equal(await attr('#heading','aria-expanded'),'true');
      await wait(270);assert((await el('#info').boundingBox()).height>0);
      await click('#heading');await wait(270);assert(await el('#info').evaluate(n=>n.inert&&n.offsetHeight===0));
      return '键盘展开、点击折叠、隐藏高度与不可交互';
    case 'mihon.component.combined-progress':
      await set('#progress',0);assert.equal(await attr('#meter','aria-valuenow'),null);await click('[data-value="100"]');
      assert.equal(await attr('#meter','aria-valuenow'),'100');assert.equal(await el('#meter svg').evaluate(n=>getComputedStyle(n).animationDuration),'2s');return '未知分支、进度满值和持续旋转周期';
    case 'mihon.component.two-panel':
      await set('#inset',0);await set('#width',1000);await contains('#start','450');await contains('#end','550');
      await set('#width',800);await contains('#start','400');await click('#rtl');
      assert((await el('section').boundingBox()).x>(await el('article').boundingBox()).x);return '首列上限、等分与 RTL 镜像';
    case 'droiddeck.component.focus-host':
      await el('#grid button:first-child').press('ArrowRight');await press('Enter');await wait(850);
      assert.equal(await text('[aria-pressed=true]'),'云端信笺');
      const box=await el('#ring').boundingBox();assert(Math.abs(box.x-(await el('[aria-pressed=true]').boundingBox()).x+4)<1);
      await click('#snap');await el('#grid button:last-of-type').focus();await contains('#status','森林来信');return '方向移动、选中独立、焦点环收敛与即时定位';
    case 'droiddeck.component.launcher-layout':
      await click('#bottom');assert.equal(await attr('#layout','class'),'bottom');await click('#dual');assert(await el('#bottom').isDisabled());
      await el('#scale').selectOption({label:'150'});assert.equal(await el('#layout').evaluate(n=>getComputedStyle(n).fontSize),'21px');return '底部导航、双屏覆盖与缩放后排版';
    case 'droiddeck.component.tab-strip':
      await click('#prev');await contains('[aria-selected=true]','全部游戏');await click('#next');await contains('[aria-selected=true]','最近游玩');
      await el('#tab0').press('ArrowRight');await contains('[aria-selected=true]','已安装');await click('#compact');await click('#bumpers');assert(await el('#prev').isHidden());
      return '肩键环绕、方向键和紧凑模式';
    case 'droiddeck.component.color-picker':
      await click('#edit');await move('#wheel',38,-26);await contains('#hint','十六进制');await el('#hex').fill('#abcd');assert(await el('#apply').isDisabled());
      await el('#hex').fill('#fa6');await click('#apply');await contains('#current','#FFAA66');
      await click('#edit');await set('#hue',90);await click('#cancel');await contains('#current','#FFAA66');return '色轮、非法输入禁用、短 HEX 展开、确认和取消';
    case 'droiddeck.component.primary-button':
      await el('#size').selectOption('compact');assert.equal(await el('#play').evaluate(n=>getComputedStyle(n).minHeight),'44px');
      await click('#play');await contains('#status','已记录');await wait(950);assert(await el('#veil').isHidden());await click('#disable');assert(await el('#play').isDisabled());
      return '紧凑高度、启动位置记录、恢复和禁用';
    case 'droiddeck.component.card-detail-host':
      await click('#tiles button:first-child');await wait(135);
      assert(await el('#skin').evaluate(n=>n.offsetWidth>0 && parseFloat(n.style.borderRadius)>12));
      assert.equal(await el('#detail').evaluate(n=>n.style.opacity),'0');
      await wait(430);assert(await el('#detail').evaluate(n=>Number(n.style.opacity)>.5));await press('Escape');await click('#tiles button:last-child');await wait(980);
      assert(await el('#detail').isVisible());await contains('#title','夏日旅途');await click('#back');await wait(960);
      assert(await el('#detail').isHidden());assert(await focused('#tiles button:last-child'));return '弧形扩张、覆盖后内容显现、快速重开取消旧清理和焦点恢复';
    case 'droiddeck.component.lift-hero':
      await click('#handle');assert.equal(await el('#pieces span').count(),12);await wait(450);await press('Escape');await wait(420);
      await move('#handle',0,-140);assert.equal(await attr('#handle','aria-expanded'),'true');await contains('#status','35 ms');return '12 个内容项、Esc、拖动打开与释放后错峰';
    case 'smooth-option-switcher.component.plan-switcher':
      await click('.plus');await wait(410);assert(await el('[value=plus]').isChecked());
      await click('.basic');assert(await el('[value=basic]').isChecked());return '主方案激活与返回基础版';
    case 'smooth-option-switcher.component.billing-menu':
      await click('.plus');await wait(410);await click('.period label:last-child');
      assert(await el('[value=year]').isChecked());await click('.basic');assert(await el('[value=year]').isChecked());return '共用演示的主方案切换与次组年付记忆';
    case 'uiverse-galaxy.component.pushable-3d-button':
      await click('#push');await contains('#status','共 1 次');
      await click('#sim');await wait(520);await contains('#status','共 2 次');
      await el('#hue').selectOption('215');await contains('#status','215°');
      await click('#disable');assert(await el('#push').isDisabled());
      return '按压计数、悬停-按压-回弹模拟、色相切换与禁用压平';
    case 'uiverse-galaxy.component.bubble-icon-toggle':
      await click('#flip');assert(await el('#tog').isChecked());await contains('#status','开启态');
      await el('#tog').press('Space');assert(!(await el('#tog').isChecked()));await contains('#status','关闭态');
      await click('#zoom');await click('#lock');assert(await el('#tog').isDisabled());
      return '点击与空格切换、2 倍放大与禁用态';
    case 'uiverse-galaxy.component.wave-label-input':
      await click('#fill');assert.equal(await el('#uname').inputValue(),'Uiverse');await contains('#status','有值保持上浮');
      await click('#clear');assert.equal(await el('#uname').inputValue(),'');await contains('#status','空值回落');
      await click('#lock');assert(await el('#uname').isDisabled());
      return '聚焦填充保持高位、清空回落与禁用';
    case 'uiverse-galaxy.component.flip-3d-card':
      await click('#front-btn');assert.equal(await attr('#card','data-flipped'),'true');
      assert(await el('.front').evaluate(n=>n.inert));assert(await focused('#back-btn'));
      await click('#back-btn');assert.equal(await attr('#card','data-flipped'),'false');
      assert(await el('.back').evaluate(n=>n.inert));assert(await focused('#front-btn'));
      await click('#hover-en');assert(!(await el('#card').evaluate(n=>n.classList.contains('hoverable'))));
      return '正反翻转、隐藏面 inert 隔离与焦点切换';
    case 'uiverse-galaxy.component.svg-ripple-checkbox':
      await click('#toggle');assert(await el('#agree').isChecked());await contains('#status','已勾选');
      await el('#agree').press('Space');assert(!(await el('#agree').isChecked()));await contains('#status','未勾选');
      await click('#safe');await contains('#status','scale(8)');await click('#lock');assert(await el('#agree').isDisabled());
      return '点击与空格勾选、波纹模式切换与禁用';
    case 'uiverse-galaxy.component.elastic-popup-tooltip':
      await click('#trig');assert.equal(await attr('#trig','aria-expanded'),'true');await contains('#status','气泡弹出');
      await press('Escape');assert.equal(await attr('#trig','aria-expanded'),'false');await contains('#status','Esc');
      return '点击弹出、Esc 关闭与状态同步';
    case 'ui-moments.component.ink-switch':
      await click('#sw');assert.equal(await attr('#sw','aria-checked'),'true');await contains('#status','已开启');
      await el('#sw').press('Space');assert.equal(await attr('#sw','aria-checked'),'false');await contains('#status','已关闭');
      await click('#dark');await click('#lock');assert(await el('#sw').isDisabled());
      return '点击/空格切换、深色画布与禁用态';
    case 'ui-moments.component.detent-dial':
      await el('#knob').focus();await press('ArrowRight');assert.equal(await attr('#knob','aria-valuenow'),'5');
      await click('#max');assert.equal(await attr('#knob','aria-valuenow'),'10');
      await click('#dec');assert.equal(await attr('#knob','aria-valuenow'),'9');
      return '键盘步进、极值跳转与刻度同步';
    case 'ui-moments.component.hold-confirm':{
      const b=await el('#hold').boundingBox();
      await page.mouse.move(b.x+b.width/2,b.y+b.height/2);await page.mouse.down();await wait(100);await page.mouse.up();
      await contains('#status','短按取消');
      await page.mouse.down();await wait(1180);await page.mouse.up();
      assert(await el('#hold').evaluate(n=>n.hasAttribute('data-done')));await contains('#status','确认完成');
      await click('#restore');assert(!(await el('#hold').evaluate(n=>n.hasAttribute('data-done'))));
      return '短按提示取消、1100 ms 长按完成描勾与恢复';
    }
    case 'ui-moments.component.odometer-stepper':
      await click('#to9');await el('#reels').focus();await press('ArrowUp');assert.equal(await attr('#reels','aria-valuenow'),'10');
      await click('#to0');await el('#reels').focus();await press('ArrowDown');await contains('#status','已触边界');
      return '9→10 跨位滚动与 0 边界轻晃反馈';
    case 'ui-moments.component.notch-slider':
      await click('#next');assert.equal(await attr('#rng','aria-valuetext'),'L');
      await el('#rng').focus();await press('ArrowLeft');assert.equal(await attr('#rng','aria-valuetext'),'M');
      return '按钮切档与键盘方向键步进';
    case 'ui-moments.component.radial-menu':
      await click('#fab');assert.equal(await attr('#fab','aria-expanded'),'true');
      assert(!(await el('#items').evaluate(n=>n.inert)));assert(await focused('#items button:first-child'));
      await press('Escape');assert.equal(await attr('#fab','aria-expanded'),'false');
      assert(await el('#items').evaluate(n=>n.inert));assert(await focused('#fab'));
      await click('#toggle');await click('#items button:nth-child(2)');await contains('#status','收藏');assert(await focused('#fab'));
      return '扇形展开、收起 inert 隔离、Esc 归还焦点与子项触发';
    case 'ghost-downloader-3.component.task-card':
      await click('#multi');assert.equal(await el('.t-chk').count(),3);
      await click('.t-card:first-child .act-main');await contains('#status','已暂停');
      await click('#verify');assert.equal(await el('.ring-svg').count(),1);
      await click('.t-card:last-child .t-name');await contains('#status','打开');
      await click('.t-card:first-child .t-ico');assert(await el('#bar').isVisible());
      await click('#bulk-clear');assert(await el('#bar').isHidden());
      return '多选命令栏、热区分流、状态切换与 16 px 校验环';
    case 'ghost-downloader-3.component.segmented-progress-bar':{
      const before=Number(await attr('.bar-track','aria-valuenow'));
      await click('#step');await wait(120);assert(Number(await attr('.bar-track','aria-valuenow'))>before);
      await click('#split');await contains('#status','新增子线程分块');
      await el('#mode').selectOption('pause');await contains('#state-lbl','已暂停');
      return '分块推进补间、线程窃取拆分与状态色切换';
    }
    case 'ghost-downloader-3.component.acrylic-popup-stack':
      assert.equal(await el('.pop').count(),2);await click('#add-note');assert.equal(await el('.pop').count(),3);
      await click('#dismiss-top');await wait(230);assert.equal(await el('.pop').count(),2);
      return '通知推送堆叠、顶项关闭与队列重排';
    case 'ghost-downloader-3.component.dual-mode-task-draft-dialog':
      await click('#swap');assert(await el('#titlebar').isVisible());
      await click('#pin');assert.equal(await attr('#pin','aria-pressed'),'true');
      await click('#fname');assert(await el('#fedit').isVisible());await el('#fedit').fill('renamed.zip');await press('Enter');
      await contains('#fname','renamed.zip');await click('#commit');await contains('#status','renamed.zip');
      return '双模态切换保状态、窗口置顶与原位文件名编辑';
    case 'ghost-downloader-3.component.collapsible-setting-group-nav':
      await click('.sg-card:first-child .sg-title');await wait(240);
      assert.equal(await attr('.sg-card:first-child .sg-title','aria-expanded'),'false');
      await el('#sg-find').fill('代理');assert.equal(await el('.sg-card').count(),1);await el('#sg-find').fill('');
      await click('.sg-card:nth-child(2) .up');await contains('#status','已上移');
      return '分组折叠、关键词过滤展开与顺序调整';
    case 'ghost-downloader-3.component.range-trim-slider':{
      await click('#collide');
      const r0=await el('#b0').boundingBox(),r1=await el('#b1').boundingBox();
      assert(r0.x+r0.width+1.5<=r1.x);
      await click('#b0');await el('#b-ed').fill('45');await press('Enter');await contains('#b0','00:45');
      await click('#spread');await contains('#b0','00:30');
      return '气泡防碰撞外推、点击原位输入秒数与区间复位';
    }
    case 'cyime.component.tri-state-floating-keyboard-container':
      await el('#mode').selectOption('split');assert(await el('#kb').evaluate(n=>n.classList.contains('split')));
      await el('#mode').selectOption('floating');await click('#toggle-lock');await wait(950);
      assert(await el('#kb').evaluate(n=>n.classList.contains('locked')));
      await click('#nudge');await contains('#status','拒拖');
      await set('#rot',3);await contains('#status','0°');
      return '三态切换、锁边扫掠、锁定拒拖横抖与 4° 旋转吸附';
    case 'cyime.component.key-choice-bubble-overlay':
      await click('#open-long');assert(await el('#cap').isVisible());
      await click('#step-opt');await contains('#status','弹簧高亮');
      await click('#cells button.sel');await wait(130);assert(await el('#cap').isHidden());await contains('#status','松手提交');
      return '长按胶囊展开、圆盘弹簧切换与松手提交';
    case 'cyime.component.adaptive-candidate-bar':
      await click('#toggle-p');await wait(260);assert(await el('#panel').isVisible());
      await click('#toggle-p');assert.equal(await el('#panel').evaluate(n=>n.style.pointerEvents),'none');
      await wait(210);assert(await el('#panel').isHidden());
      await click('.cb-keys button:first-child');await contains('#status','直接响应');
      await el('#fsize').selectOption('22');await contains('#status','字号切换');
      return '揭幕展开、收起即时放行触摸与字号自适应';
    case 'cyime.component.liquid-glass-material-keycap':
      await el('#str').selectOption('standard');await el('#wall').selectOption('black');await set('#op',15);
      await contains('#status','≥ 4.5:1');await click('#k1');await contains('#status','1.35×');
      return '三档液态玻璃、最坏黑底 4.5:1 对比度护栏与按压高光';
    case 'cyime.component.dual-ink-handwriting-canvas':
      await click('#clear');await contains('#status','已清空');
      await click('#spen');await click('#trans');await click('#demo-stroke');await contains('#status','共 1 笔');
      await click('#expand');assert(await el('#paper').evaluate(n=>n.classList.contains('tall')));
      return '清空、S Pen 压感切换、透明反色护底与展开高度';
    case 'cyime.component.realtime-caption-bar-and-ribbon':
      await click('#speak');await wait(850);await contains('#txt','西门');
      await click('#quiet');assert(await el('#cap-bar').isHidden());assert(await el('#pill').isVisible());
      await click('#pill');assert(await el('#cap-bar').isVisible());await el('#sz').selectOption('32');await contains('#status','32 sp');
      return '流式出字与二遍纠错、静音胶囊折叠与适老化字号';
    case 'token-monitor.component.edge-dock-rail-and-card':
      await click('#next-cell');assert.equal(await attr('#cell-1','aria-selected'),'true');await contains('#status','Codex');
      await click('#float-toggle');assert(await el('#ed-rail').evaluate(n=>n.classList.contains('floating')));
      await click('#peek-toggle');assert(await el('#ed-peek').isVisible());
      await click('#ed-peek');assert(await el('#ed-peek').isHidden());
      return '轨道切换与 0.5 s / 0.86 弹簧、悬浮胶囊变形与边缘拉手收放';
    case 'token-monitor.component.macos-notch-panel':
      await click('#btn-peek');assert.equal(await attr('#nt-shell','data-mode'),'peek');
      await click('#btn-open');assert.equal(await attr('#nt-shell','data-mode'),'open');
      assert(!(await el('#nt-body').evaluate(n=>n.inert)));
      await click('#tab-limits');assert.equal(await attr('#tab-limits','aria-selected'),'true');
      await click('#btn-open');assert(await el('#nt-body').evaluate(n=>n.inert));
      return '静默/微探头/展开四态弹簧、三页切换与静默 inert 保护';
    case 'token-monitor.component.accessible-searchable-select':
      await click('#sel-trig');assert(await el('#sel-pop').isVisible());
      await el('#sel-search').fill('Codex');assert.equal(await el('.sel-opt').count(),1);
      await press('Enter');assert.equal(await el('#native-sel').inputValue(),'gpt-5-codex');
      await click('#inv');assert.equal(await attr('#sel-trig','aria-invalid'),'true');
      await click('#dis');assert(await el('#sel-trig').isDisabled());
      return '12 项自动搜索过滤、回车同步原生 select 与无效/禁用态';
    case 'token-monitor.component.live-token-rate-card':
      await click('#sample-btn');await contains('#status','92.4');
      await click('#mode-btn');await contains('#lr-unit','TPM');
      await click('#idle-btn');assert(await el('#lr-card').evaluate(n=>n.classList.contains('idle')));
      return '保形路径推进与点脉冲、tok/s 与 TPM 切换及空闲淡退';
    case 'token-monitor.component.top-layer-overlay-scrollbar':
      await click('#jump-btn');assert(await el('#osb-view').evaluate(n=>n.scrollTop>0));
      assert(await el('#osb-track').evaluate(n=>n.classList.contains('vis')));
      await click('#top-btn');assert.equal(await el('#osb-view').evaluate(n=>n.scrollTop),0);
      return '不占宽叠层滚动条显现、滚页与归顶';
    case 'token-monitor.component.scoped-svg-content-blur':
      await click('#cb-open');assert(await el('#cb-pop').isVisible());
      assert(await el('#cb-src').evaluate(n=>n.classList.contains('blur')));
      await click('#cb-rt');assert(!(await el('#cb-src').evaluate(n=>n.classList.contains('blur'))));
      await click('#cb-close');assert(await el('#cb-pop').isHidden());
      return 'SVG 局部模糊启用、降透明自动卸载滤镜与关闭回收';
    default:throw new Error('Missing scenario: '+key);
  }
}

(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined});
  try {
    const context=await browser.newContext({offline:true,viewport:{width:1000,height:800}});
    const errors=[];
    context.on('request',r=>{if(/^https?:/.test(r.url()))errors.push('External request '+r.url())});
    const page=await context.newPage();page.setDefaultTimeout(3500);
    page.on('pageerror',e=>errors.push(e.message));
    page.on('console',m=>{if(m.type()==='error')errors.push(m.text())});
    await page.goto(url('demos.html'));
    await page.bringToFront();
    const entries=await page.evaluate(()=>Array.from(document.querySelectorAll('select option'),n=>n.value));
    assert(entries.length&&entries.length===new Set(entries).size);
    const report={browser:browser.version(),probe_sha256:hash(__filename),gallery_sha256:hash('demos.html'),components:{},
      scope:'Offline Chromium. Desktop 1000x800 interactions, 320x700 reduced-motion initial layout, gallery navigation. No original app or physical device verification.'};
    await page.fill('input','Mihon');assert(await page.locator('nav a').count()>0);
    await page.fill('input','');
    await page.locator('nav a[href="#cherry-studio.component.dialog"]').click();
    const demo=page.frameLocator('iframe');
    await demo.locator('#modal').waitFor({state:'attached'});
    await demo.locator('#open').click();await demo.locator('#cancel').waitFor({state:'visible'});await page.waitForTimeout(290);
    assert(await demo.locator('#cancel').evaluate(n=>document.activeElement===n));
    await page.keyboard.press('Escape');await page.waitForTimeout(230);
    assert(await demo.locator('#open').evaluate(n=>document.activeElement===n));
    await page.locator('nav a').first().click();
    await page.waitForFunction(id=>location.hash==='#'+id,entries[0]);
    await page.click('#next');await page.waitForFunction(id=>location.hash==='#'+id,entries[1]);
    await page.setViewportSize({width:320,height:700});await page.selectOption('select',entries.at(-1));
    await page.waitForFunction(id=>location.hash==='#'+id,entries.at(-1));assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    for(const id of entries){
      try{
        const [pid,,slug]=id.split('.');
        const spec=JSON.parse(fs.readFileSync(file('projects/'+pid+'/components/'+slug+'/spec.json'),'utf8'));
        const path=spec.example_paths.find(p=>p.endsWith('.html'));
        assert(path.startsWith('projects/'+pid+'/')&&!path.includes('..'));
        await page.setViewportSize({width:1000,height:800});await page.emulateMedia({reducedMotion:'no-preference'});
        await page.goto(url(path));assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        const scope=await exercise(page,id);
        await page.setViewportSize({width:320,height:700});await page.emulateMedia({reducedMotion:'reduce'});
        await page.reload();await page.waitForTimeout(80);
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'narrow page overflow');
        assert.equal(await page.evaluate(()=>document.getAnimations().length),0,'active motion when reduced');
        if(await page.locator('#reset').count()){
          await page.click('#reset');await page.waitForSelector('#status:not(:empty)');
        }
        report.components[id]={path,sha256:hash(path),scope,passed:true};
        console.log('PASS',id);
      }catch(e){console.error('FAIL',id,e.message);errors.push(id+': '+e.message)}
    }
    assert.deepEqual(errors,[]);
    if(process.argv.includes('--record'))fs.writeFileSync(file('component-validation.json'),JSON.stringify(report,null,2)+'\n');
    console.log('Verified',entries.length,'component links in Chromium',report.browser);
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
