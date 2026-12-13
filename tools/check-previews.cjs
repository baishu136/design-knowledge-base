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
    case 'composer-dock':await running('.sample');await act();await has('2 次');return '归位轨道与重播';
    case 'heatmap-entry':await running('#grid i');assert.equal(await page.locator('#grid i').count(),84);return '方格数量与入场动画';
    case 'selector-shell':assert(await visible('.sample'));await page.keyboard.press('Escape');await pause(200);assert(!await visible('.sample'));return '打开和 Esc 退出';
    case 'smooth-scroll':await page.waitForFunction(()=>document.querySelector('#status').textContent.includes('已到末尾'));
      await act();await pause(90);await page.dispatchEvent('#log','wheel');await has('已中断');return '末尾定位和反向中断';
    case 'text-shimmer':case 'logo-throbber':case 'inner-gamer':case 'foil-loader':{
      await has('已暂停');
      const value=()=>page.evaluate(n=>{
        const elem=document.querySelector(n);
        const s=getComputedStyle(elem);return [s.backgroundPosition,s.backgroundImage,s.transform].join('/');
      },{'text-shimmer':'.stage strong','logo-throbber':'#orbit','inner-gamer':'#swatch','foil-loader':'#foil i'}[name]);
      await pause(80);const before=await value();await pause(120);assert.equal(await value(),before);
      await act();await pause(620);assert.notEqual(await value(),before);return '暂停保持与恢复后的绘制变化';
    }
    case 'effort-slider':await has('高');await page.focus('#rail input');await page.keyboard.press('ArrowLeft');await has('标准');return '切换档位、键盘回退和吸附目标';
    case 'image-zoom':await has('2.5');await page.dblclick('#picture');await has('复位');return '放大与双击复位';
    case 'rotating-text':await has('写个提纲');await page.check('#reverse');await act();await has('整理笔记');return '切换短语与反向进入';
    case 'button-elevation':await has('悬停');await act();await has('离开');return '悬停、退出状态';
    case 'fast-scroller':assert(await page.locator('#chapters').evaluate(n=>n.scrollTop>0));await pause(2440);
      assert.equal(await page.locator('#thumb').evaluate(n=>getComputedStyle(n).opacity),'0');return '滚动位置与延迟淡出';
    case 'reader-bars':assert(await visible('#reader.hide'));await page.click('#reader');await has('恢复');return '隐藏和恢复上下栏';
    case 'shared-axis-navigation':await has('前进');await act();await has('返回');return '下一页和立即返回';
    case 'chip-glide':await has('收藏');await pause(470);assert(await page.locator('#chips i').evaluate(n=>n.offsetLeft>0));await page.click('#chips button:first-of-type');await has('最近');return '前后缘位移与反选';
    case 'launch-flood':await page.waitForFunction(()=>document.querySelector('#flood').textContent==='已覆盖');
      assert(await page.locator('#flood').evaluate(n=>n.offsetWidth===n.parentElement.clientWidth&&n.offsetHeight===n.parentElement.clientHeight));return '四边覆盖信号与最终宽高';
    case 'session-activity':await has('进入');await act();await has('退出');return '会话进入与退出';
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
    const projects=[...new Set(data.map(e=>e.project))];
    assert.equal(await page.locator('.project').count(),projects.length);
    assert.equal(data.length,Object.keys(codes).length);assert.equal(new Set(data.map(e=>e.code)).size,data.length);
    for(const pid of projects){
      await page.locator('.project[href="#'+pid+'"]').click();
      const group=data.filter(e=>e.project===pid);await page.waitForSelector('.demo');
      assert.equal(await page.locator('.demo').count(),group.length);
      for(const e of group){
        try{
          const link=page.locator('[data-code="'+e.code+'"]');
          assert.equal(e.code,codes[e.id]);assert(e.name.endsWith('（'+e.code+'）'));
          assert.equal(await link.locator('b').textContent(),e.name);
          assert.equal(await link.getAttribute('href'),'../'+e.path);
          assert.equal(await link.locator('..').locator('.doc').getAttribute('href'),'../'+e.doc);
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
      await page.click('#home');await page.waitForSelector('.project');
      await page.fill('input',group[0].code);
      assert.equal(await page.locator('.demo').getAttribute('data-code'),group[0].code);
      await page.fill('input','');
    }
    await page.setViewportSize({width:320,height:700});await fits(page);
    for(const e of data){
      await page.fill('input','（'+e.code+'）');
      assert.equal(await page.locator('.demo').count(),1);assert.equal(await page.locator('.demo').getAttribute('data-code'),e.code);
      await fits(page);
    }
    await page.click('.demo');assert.equal(page.url(),url(data.at(-1).path));
    // Simulate Pages under its project subpath without sending requests off the machine.
    const site='https://baishu136.github.io/design-knowledge-base/';
    const known=new Set(['index.html','previews/index.html',...data.map(e=>e.path)]);
    const web=await context.newPage();web.setDefaultTimeout(4500);
    web.on('pageerror',err=>errors.push(err.message));
    await web.route('**/*',route=>{
      const request=route.request().url();
      const relative=request.slice(site.length).split(/[?#]/)[0];
      const entry=relative.endsWith('/')||!relative?relative+'index.html':relative;
      if(!request.startsWith(site)||!known.has(entry)){
        errors.push('Unexpected online dependency '+request);return route.abort();
      }
      return route.fulfill({path:file(entry),contentType:'text/html; charset=utf-8'});
    });
    await web.goto(site);await web.waitForSelector('.project');
    await web.click('.project[href="#droiddeck"]');
    await web.click('[data-code="4615"]');await web.waitForSelector('#player iframe');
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
    await web.goto(site+'previews/#6613');await frame.locator('#down').click();
    await frame.locator('#status').filter({hasText:'Display'}).waitFor();
    await web.click('#previous');await frame.locator('#chips').waitFor();
    report.pages_routes={mode:'Offline Playwright route fixture for GitHub Pages project subpath',codes:data.length,interactions:['4615','6613','6612']};
    assert.deepEqual(errors,[]);
    if(process.argv.includes('--record'))fs.writeFileSync(file('preview-validation.json'),JSON.stringify(report,null,2)+'\n');
    console.log('Verified',data.length,'codes,',projects.length,'projects and',new Set(data.map(e=>e.path)).size,'HTML demos.');
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
