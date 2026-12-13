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
    const entries=await page.evaluate(()=>Array.from(document.querySelectorAll('select option'),n=>n.value));
    assert(entries.length&&entries.length===new Set(entries).size);
    const report={browser:browser.version(),probe_sha256:hash(__filename),gallery_sha256:hash('demos.html'),components:{},
      scope:'Offline Chromium. Desktop 1000x800 interactions, 320x700 reduced-motion initial layout, gallery navigation. No original app or physical device verification.'};
    await page.fill('input','Mihon');assert(await page.locator('nav a').count()>0);
    await page.fill('input','');
    await page.locator('nav a[href="#cherry-studio.component.dialog"]').click();
    const demo=page.frameLocator('iframe');
    await demo.locator('#modal').waitFor({state:'attached'});
    await demo.locator('#open').click();await page.waitForTimeout(290);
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
