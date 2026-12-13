// Local, opt-in browser probe. Requires Playwright + Chromium. No install, HTTP or upstream script execution.
// Run from the knowledge base with: node tools/check-switcher.cjs [--record]
const {chromium} = require('playwright');
const {createHash} = require('node:crypto');
const fs = require('node:fs');
const {resolve, join} = require('node:path');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');

const root = resolve(__dirname, '..');
const project = join(root, 'projects/smooth-option-switcher');
const sha = '190a9fca0dcaed44767b723cfc2edb179d6dfdc8';
const ref = resolve(root, '../source-repositories/smooth-option-switcher-' + sha.slice(0,12), 'skills/smooth-option-switcher/references');
const demo = join(project, 'animations/primary-glide/examples/switcher.html');
const record = process.argv.includes('--record');
const hash = f => createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const near = (x,y) => assert(Math.abs(x-y) < 1.2, x+' vs '+y);
const report = {
  commit:sha, playwright:require('playwright/package.json').version, javascript_enabled:false,
  input_sha256:Object.fromEntries(['example.html','accessible.html','styles.css','production.css'].map(f=>[f,hash(join(ref,f))])),
  example_sha256:hash(demo), probe_sha256:hash(__filename), observations:{}
};

async function run(browser) {
  report.chromium = browser.version();
  const context = await browser.newContext({javaScriptEnabled:false,offline:true,viewport:{width:900,height:440},deviceScaleFactor:2});
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', error=>errors.push(error.message));
  const box = selector=>page.locator(selector).boundingBox();
  const state = ()=>page.locator('input:checked').evaluateAll(inputs=>inputs.map(i=>i.id || i.value));
  const key = k=>page.keyboard.press(k);
  const focus = ()=>page.locator(':focus').evaluate(e=>e.id || e.value);
  const css = (sel,k)=>page.locator(sel).evaluate((e,k)=>getComputedStyle(e)[k],k);
  const settle = ()=>page.evaluate(()=>document.getAnimations().forEach(a=>a.finish()));
  const freeze = t=>page.evaluate(t=>{
    const anims=document.getAnimations();
    for (const a of anims) {a.pause(); a.currentTime=t;}
    return anims.length;
  },t);
  const open = async file=>{
    await page.goto(pathToFileURL(file).href);
    assert.equal(await page.locator('script').count(),0);
    await page.evaluate(()=>document.body.offsetWidth);
  };
  await open(join(ref,'example.html'));
  assert.deepEqual(await state(),['free','monthly']);
  const slider = await box('.slider'), preview = await box('.version-menu');
  await page.mouse.click(preview.x+10,preview.y+preview.height/2);
  assert.deepEqual(await state(),['premium','monthly']);
  const samples = async primary=>page.evaluate(primary=>{
    const all=document.getAnimations();
    all.forEach(a=>a.pause());
    const get=s=>getComputedStyle(document.querySelector(s));
    return [0,100,250,490].map(ms=>{
      all.forEach(a=>a.currentTime=ms);
      return primary ? {ms, x:new DOMMatrix(get('.slider').transform).m41,
        scale:new DOMMatrix(get('.version-menu').transform).m11, premiumZ:Number(get('.premium').zIndex)}
        : {ms,left:parseFloat(get('.menu-slider').left)};
    });
  },primary);
  const primary = await samples(true);
  await settle();
  near((await box('.slider')).x-slider.x,slider.width);
  assert.equal(await css('.dot','width'),'0px');
  assert.equal(await css('.premium','opacity'),'0');
  await page.locator('.annual').click();
  const secondary = await samples(false);
  await settle();
  for(let i=1;i<4;i++) {
    assert(primary[i].x>primary[i-1].x && primary[i].scale>primary[i-1].scale);
    assert(secondary[i].left>secondary[i-1].left);
  }
  await page.locator('.free-wrapper').click();
  await settle();
  assert.deepEqual(await state(),['free','annual']);
  await page.locator('.premium').click();
  await settle();
  assert.deepEqual(await state(),['premium','annual']);
  report.observations.canonical={primary, secondary, normal_reopen:await state()};
  // Do not assume that z-index or suboption hit testing instantly follows radio state.
  await page.locator('.free-wrapper').click();
  const r=await box('.btn-wrapper'), x=r.x+.75*r.width-25, y=r.y+.5*r.height;
  const hits=[];
  for(const ms of [0,25,100,150,300]) {
    assert(await freeze(ms)>0);
    const target=await page.evaluate(([x,y])=>document.elementFromPoint(x,y).className,[x,y]);
    hits.push({ms, target, premiumZ:Number(await css('.premium','zIndex'))});
  }
  // Allow the browser to paint the paused frame with page scripts disabled.
  const frames=()=>page.waitForTimeout(80);
  await settle();
  await page.locator('.premium').click();
  await settle();
  assert.deepEqual(await state(),['premium','annual']);
  await page.locator('.free-wrapper').click();
  assert(await freeze(25)>0);
  await frames();
  const frozenTarget=await page.evaluate(([x,y])=>document.elementFromPoint(x,y).className,[x,y]);
  await page.mouse.click(x,y);
  const earlyClick = await state();
  report.observations.collapse={probe:'x=track.left + 0.75*width - 25 CSS px, y=center', hits, frozenTarget, at_25ms:earlyClick};
  await open(join(ref,'accessible.html'));
  await page.setViewportSize({width:320,height:440});
  const track=await box('.btn-wrapper');
  near(track.width,288);
  assert.equal(await css('#annual','display'),'none');
  await key('Tab'); assert.equal(await focus(),'free');
  await key('ArrowRight'); await settle();
  assert.equal(await css('.premium-wrapper','outlineStyle'),'solid');
  await key('Tab'); assert.equal(await focus(),'monthly');
  await key('ArrowRight'); await settle();
  assert.equal(await focus(),'annual');
  assert.equal(await css('.annual','outlineStyle'),'solid');
  await key('ArrowLeft');
  assert(await freeze(100)>0);
  await page.emulateMedia({reducedMotion:'reduce'});
  assert.equal(await css('.menu-slider','transitionDuration'),'0s');
  assert.equal(await page.evaluate(()=>document.getAnimations().length),0);
  await key('Shift+Tab'); assert.equal(await focus(),'premium');
  await key('ArrowLeft'); assert.deepEqual(await state(),['free','monthly']);
  report.observations.accessible={viewport:320,width:track.width,keyboard:true,focus_outline:true,midflight_reduce:true};
  await page.emulateMedia({reducedMotion:'no-preference'});
  await open(demo);
  const demoWidths=[];
  for (const width of [280,320,395,560]) {
    await page.setViewportSize({width,height:440});
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    demoWidths.push(width);
  }
  // Match each upstream CSS track at equal times, independent of wall clock and video sampling.
  const calibrated=async outer=>page.evaluate(outer=>{
    const tracks=document.getAnimations();tracks.forEach(a=>a.pause());
    return [0,100,250,490].map(ms=>{
      tracks.forEach(a=>a.currentTime=ms);
      const style=(s,p)=>getComputedStyle(document.querySelector(s),p);
      return outer?{ms,x:new DOMMatrix(style('.rail','::before').transform).m41,
        scale:new DOMMatrix(style('.period').transform).m11,dot:parseFloat(style('.period i').width)}
        :{ms,left:parseFloat(style('.period','::before').left)};
    });
  },outer);
  await page.click('.plus');
  const outer=await calibrated(true);await settle();
  await page.click('.period label:last-child');
  const inner=await calibrated(false);await settle();
  for(let i=0;i<4;i++){
    near(outer[i].x,primary[i].x);
    assert(Math.abs(outer[i].scale-primary[i].scale)<.002);
    near(inner[i].left,secondary[i].left);
  }
  assert(outer[0].dot===4 && outer[3].dot<.05);
  await open(demo);
  await key('Tab'); assert.equal(await focus(),'basic');
  await key('ArrowRight'); await settle(); assert.equal(await focus(),'plus');
  assert.equal(await css('.tier','outlineStyle'),'solid');
  await key('Tab'); await key('ArrowRight'); await settle();
  assert.deepEqual(await state(),['plus','year']);
  await key('Shift+Tab'); await key('ArrowLeft');
  assert(await freeze(25)>0);
  await frames();
  const rail=await box('.rail');
  const clickRight=()=>page.mouse.click(rail.x+.75*rail.width-25,rail.y+rail.height/2);
  await clickRight();
  const reopened=await state();
  assert.deepEqual(reopened,['plus','year']);
  await settle();
  for (let i=0;i<10;i++) {
    await page.mouse.click(rail.x+.25*rail.width,rail.y+rail.height/2);
    assert.deepEqual(await state(),['basic','year']);
    await page.waitForTimeout(25);
    await clickRight();
    assert.deepEqual(await state(),['plus','year']);
    await page.waitForTimeout(25);
  }
  await settle();
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.locator('.basic').click();
  await clickRight();
  assert.equal(await page.evaluate(()=>document.getAnimations().length),0);
  assert.deepEqual(await state(),['plus','year']);
  const shot=await page.screenshot();
  if (record) fs.writeFileSync(join(project,'animations/primary-glide/examples/annual.png'),shot);
  report.observations.reimplementation={outer,inner,viewports_without_page_overflow:demoWidths,keyboard:true,early_reopen:reopened,
    rapid_round_trips:10,reduced_motion:true,screenshot_sha256:createHash('sha256').update(shot).digest('hex')};
  assert.deepEqual(errors,[]);
  report.scope='Isolated CSS state, hit tests and paused transitions. A probe records upstream behavior, including unexpected hits. No FPS, screen reader or device testing.';
  console.log(JSON.stringify(report,null,2));
  if (record) fs.writeFileSync(join(project,'references/browser-probe.json'),JSON.stringify(report,null,2)+'\n');
}
(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined});
  try {await run(browser);} finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
