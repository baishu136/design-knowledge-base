// Capture only the independently authored local HTML studies. No upstream applications or external assets.
const {chromium}=require('playwright');
const sharp=require('sharp');
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
const {createHash}=require('node:crypto'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),file=p=>path.resolve(root,p);
const sha=p=>createHash('sha256').update(fs.readFileSync(file(p))).digest('hex');
const index=JSON.parse(fs.readFileSync(file('previews/index.json'))).entries.filter(e=>e.type==='animation');
const manifest='previews/recordings.json';
const selected=process.argv.slice(2);
const all=selected.length===0;
const prior=!all&&fs.existsSync(file(manifest))?JSON.parse(fs.readFileSync(file(manifest))).clips:{};
const timeline={
  3801:['#nextPage',960,'#prevPage',940],
  3802:['#nextPage',960,'#prevPage',940],
  3803:['#nextPage',960,'#prevPage',940],
  3804:['#nextPage',960,'#prevPage',940],
  3805:['#nextPage',960,'#prevPage',940],
  3806:['#nextPage',960,'#prevPage',940],
  3807:['#nextPage',960,'#prevPage',940],
  1801:[360,'#stepTour',940,'#stepTour',940],1802:[460,'#warnTour',810,'#warnTour',690],
  2801:['#eraseInk',220,'#writeLine',1090],2802:['#eraseInk',220,'#writeWash',1080],2803:['#eraseInk',240,'#writeBoth',1900],
  8701:['#behind','#halfRow',700,'#openRow',640,'#closeRow',470],
  8702:['#stretch','#halfRow',700,'#openRow',640,'#closeRow',470],
  8703:['#scroll','#halfRow',700,'#openRow',640,'#closeRow',470],
  8704:['#drawer','#halfRow',700,'#openRow',640,'#closeRow',470],
  6701:['#lift',730,'#lift',620],6702:['#trace',2080],
  7701:['#paperNext',990,'#paperNext',960],7702:['#paperNext',900,'#paperPrev',900],7703:['#paperNext',1050,'#paperNext',950,'#paperReplay',920],
  4701:['#forward',1080,'#back',980],4702:['#pull',1450],
  5701:['#focusPoint',370,'#focusPoint',450,'#homeView',530],5702:['#plusView',460,'#plusView',460,'#homeView',580],
  1701:['#expand',840,'#expand',630],1702:['#swipe',990,'#restore',540],
  2701:['#carry',1080,'#continuous','#jump',1170],2702:['#carry',1150,'#carry',1120],
  3701:['#sort',600,'#sort',520],3702:['#add',780,'#add',590],3703:['#remove',530,'#remove',550],
  1617:['#act',710,'#act',630],1618:['#act',1470,'#unknown',480],
  2617:['#abort',925,'#act',900],2618:['#act',825,'#act',610],
  3618:['#act',685,'esc',550],4620:['#act',1150,'esc',520],6624:['#act',1000,'#act',960],
  1611:['#act',420,'#act',430],1612:[2400],1613:['#act',560,'#act',400],
  1614:['#anchor',650,'esc',340],1615:['#open',480,'#stops button:last-child',510,'esc',300],
  1616:['#act',600,'#act',600],
  2611:['#open',680,'esc',460],2612:['#act',550,'#act',400],2613:[2000],
  2614:['#act',440,'#act',2360],2615:['#act',650,'#act',360],2616:['#act',620,'#act',370],
  3611:['#act',480],3612:['#open',700,'esc',340],3613:['#act',610],
  3614:['#toggle',630,'#toggle',440],3615:['#act',620,'#act',280],3616:['#act',1050,'#act',1050],3617:[3000],
  4611:['down:#play',400,'up',1040],4612:['#act',650,'#act',680,'#act',550],
  4613:['focus:#grid button:nth-child(2)',590,'focus:#grid button:nth-child(3)',680,'focus:#grid button:first-child',590],
  4614:[3150],4615:['#act',720],4616:['#handle',1160,'esc',460],4617:[1900],
  4618:['#tiles button:first-child',980,'#back',900],4619:['#act',820,'#act',440],
  5611:['.period label:last-child',650,'.period label:first-child',500],
  5612:['.plus',760,'.basic',600],5613:['.plus',650,'.period label:last-child',610,'.basic',520],
  6611:['#hold','#fail','down:#save',120,'up',2420],6612:['#chips button:nth-child(2)',520,'#chips button:nth-child(3)',520,'#chips button:first-child',500],
  6613:['#down',380,'#down',370,'#up',430,'#up',480],6614:['#hold','down:#save',280,'esc','up',730],
  6615:['#open',740,'esc',470],6616:['drag',680,'#home',500],
  6617:['#open',750,'esc',510],6618:['down:#save',850,'up',1200],
  6619:['#marks button',630,'#marks button',470],6620:['#read',5200],
  6621:['#enter',680,'back-down',300,'back-up',580],
  6622:['#down',140,'#down',140,'#down',160,'#down',250,'#down',280,'#down',780],
  6623:['#choices button:first-child',760,'#choices button:last-child',2600],
  7611:['#sim',950],7612:['#flip',450,'#flip',450],7613:['#fill',550,'#clear',500],
  7614:['#toggle',950,'#toggle',950],7615:['#toggle',1000,'#toggle',450],
  7616:['#pin',550,'#pin',450],7617:[2400],
  8611:['#flip',720,'#flip',650],8612:['#max',580,'#dec',420,'#dec',420],
  8613:['down:#hold',1200,'up',620,'#restore',350],
  8614:['#to9',160,'down:#plus',90,'up',520,'down:#minus',90,'up',520],
  8615:['#act',540,'#act',540],8616:['#act',950],8617:['#act',750,'#act',480],8618:[2400],
  9311:['#add-note',520,'#dismiss-top',480],9312:['#step',420,'#split',420,'#step',420],
  9313:['#act',1300,'#act',450,'#act',350],
  9314:['.sg-card:first-child .sg-title',380,'.sg-card:nth-child(2) .sg-title',420],
  9315:['#act',380,'#act',360],9316:['#act',420,'#act',420,'#act',420],
  9811:['#act',560,'#act',560],9812:['#act',340,'#act',340,'#act',400],
  9813:['#open-long',340,'#step-opt',340,'#step-opt',340,'#cancel-opt',340],
  9814:['#act',680,'#act',380],9815:['#toggle-lock',1050,'#nudge',480],
  9816:['#act',420,'#act',580,'#act',1120],9817:['#pull-sim',620,'#toggle-p',420],
  9911:['#act',760,'#act',760],9912:['#btn-peek',380,'#btn-open',820,'#tab-limits',360,'#btn-open',540],
  9913:['#next-cell',640,'#next-cell',640,'#float-toggle',380],
  9914:['#act',540,'#act',540],9915:[2900],
  9916:['#sample-btn',640,'#sample-btn',640,'#mode-btn',320],
  9917:['#act',1300,'#act',280],
  1619:['#act',460,'#act',460,'#act',460],1620:[1700],
  2619:['#act',620,'#act',420,'#act',420],2620:['#act',720,'#act',520],
  3619:['#act',620,'#act',620],3620:['#act',1900],
  4621:['#act',980,'#act',980],4622:['#act',1150,'#act',950],
  4623:['#act',760,'#act',520],4624:['#act',620,'#act',620],
  7618:[2000],7619:[2200],
  7620:['#act',460,'#act',460,'#act',460],
  7621:['#act',980,'#act',420],
  7622:['#act',1400,'#act',360],
  7623:['#act',480,'#act',480],
  7624:['#act',820,'#act',720],
  7625:['#act',580,'#act',580],
  7626:['#act',2600],
  7627:['#act',1400,'#act',340],
  7628:[2200],7629:[1600],7630:[2200],7631:[2000],
  7632:['#act',460,'#act',460],
  7633:['#act',860,'#act',860],
  8619:['#act',750,'#act',750],8620:['#act',620,'#act',620],
  8621:['#act',720,'#act',680],8622:['#act',680,'#act',680],
  8623:['#act',920],
  9818:[2000],9819:['#act',620,'#act',620,'#act',620],
  9918:['#act',1100,'#act',1100],9919:['#act',650,'#act',650],
  9920:['#act',1400],9921:['#qr-drain',420,'#act',1450],
  9922:['#act',420,'#act',420]
};
async function capture(context,e){
  const p=await context.newPage(),errors=[],code=Number(e.code);
  try{
    p.setDefaultTimeout(5500);
    p.on('pageerror',err=>errors.push(err.message));
    p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
    const bottom=[1615,2611].includes(code);
    const viewport={width:code===3614?670:500,height:bottom?530:720};
    await p.setViewportSize(viewport);
    await p.goto(pathToFileURL(file(e.path)).href);
    if(e.project==='fs-pager-view')await p.selectOption('#viewType',['cover','cube','wheel','overlap','zoom','depth','fade'][code-3801]);
    if(code===5611){await p.click('.plus');await p.waitForTimeout(520)}
    if(code===2615)await p.selectOption('#axis','right');
    if(code===4614)await p.locator('#speed').evaluate(n=>{n.value=10;n.dispatchEvent(new Event('input'))});
    if(code===4613)await p.focus('#grid button:first-child');
    if(code===6622)await p.waitForTimeout(180);
    const subject=e.project==='lilt'?'.unit':e.project==='smooth-option-switcher'?'.choice':code===4616?'#hero':'.stage';
    const bounds=await p.locator(subject).boundingBox();
    let clip={x:Math.round(bounds.x),y:Math.round(bounds.y),width:Math.round(bounds.width),height:Math.round(bounds.height)};
    if(bottom)clip={x:0,y:0,width:500,height:530};
    if(code===3612)clip={x:0,y:180,width:500,height:360};
    if(subject==='.choice'){clip.x-=16;clip.y-=15;clip.width+=32;clip.height+=30}
    assert(clip.y+clip.height<=viewport.height+1,'subject clipped: '+JSON.stringify(clip));
    const frames=[],times=[];
    async function snap(){
      times.push(performance.now());
      frames.push(await p.screenshot({clip,animations:'allow',type:'png',caret:'hide'}));
    }
    async function during(ms){
      const end=performance.now()+ms;
      do{
        const now=performance.now();await snap();
        const step=ms>1800?86:ms>800?60:42;
        const sleep=step-(performance.now()-now);
        if(sleep>1)await p.waitForTimeout(sleep);
      }while(performance.now()<end);
    }
    async function center(selector){
      const b=await p.locator(selector).boundingBox();return [b.x+b.width/2,b.y+b.height/2];
    }
    await p.waitForTimeout(170);
    const actions=timeline[code];
    assert(actions,'Missing timeline: '+code);
    if(typeof actions[0]!=='number')await snap();
    for(const action of actions){
      if(typeof action==='number'){await during(action);continue}
      if(action==='esc')await p.keyboard.press('Escape');
      else if(action==='back-down')await p.keyboard.down('Escape');
      else if(action==='back-up')await p.keyboard.up('Escape');
      else if(action.startsWith('focus:'))await p.focus(action.slice(6));
      else if(action.startsWith('down:')){await p.mouse.move(...await center(action.slice(5)));await p.mouse.down()}
      else if(action==='up')await p.mouse.up();
      else if(action==='drag'){
        const [x,y]=await center('#view');await p.mouse.move(x,y+75);await p.mouse.down();
        for(let j=1;j<=10;j++){await p.mouse.move(x,y+75-j*16);await snap()}
        await p.mouse.up();
      }else await p.locator(action).evaluate(n=>n.click());
    }
    assert.deepEqual(errors,[]);
    const width=340,height=Math.round(width*clip.height/clip.width);
    const raw=[];
    for(const f of frames)raw.push(await sharp(f).resize(width,height,{fit:'fill'}).removeAlpha().raw().toBuffer());
    const unique=new Set(raw.map(b=>createHash('sha256').update(b).digest('hex'))).size;
    assert(unique>=3,'too few distinct frames: '+unique);
    const delays=times.map((t,i)=>Math.max(40,Math.min(240,Math.round(((times[i+1]||t+70)-t)/10)*10)));
    if(typeof actions[0]!=='number'){delays[0]=400;delays[delays.length-1]=520}
    const target='previews/'+e.project+'/'+code+'.gif';
    const gif=await sharp(Buffer.concat(raw),{raw:{width,height:height*raw.length,channels:3,pageHeight:height}})
      .gif({colours:128,dither:0,delay:delays,loop:0,effort:4,interFrameMaxError:1}).toBuffer();
    const meta=await sharp(gif).metadata();
    assert(meta.pages>=3&&meta.loop===0,'invalid loop '+meta.pages);
    fs.writeFileSync(file(target),gif);
    console.log(code,meta.pages,Math.round(gif.length/1024)+'KB');
    return {id:e.id,code:e.code,path:target,demo:e.path,source_sha256:sha(e.path),sha256:sha(target),
      width,height,frames:meta.pages,actions,viewport,clip,browser:context.browser().version(),recorder_sha256:sha(__filename)};
  }finally{await p.close()}
}
(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined});
  const errors=[];
  try{
    const context=await browser.newContext({offline:true,reducedMotion:'no-preference',deviceScaleFactor:1});
    const queue=index.filter(e=>all||selected.includes(e.code));
    if(!all)assert.equal(queue.length,selected.length,'Unknown or duplicate codes');
    const worker=async()=>{while(queue.length){
      const e=queue.shift();
      try{prior[e.code]=await capture(context,e)}catch(err){console.error(e.code,err.message);errors.push(e.code)}
    }};
    await Promise.all([worker(),worker()]);
    const report={scope:'Looping GIFs captured in Chromium from local independent HTML studies. Cropped to the interaction area, sampled, resized and quantized. Some frames held for readability. Not native footage or timing measurements.',clips:prior};
    fs.writeFileSync(file(manifest),JSON.stringify(report,null,2)+'\n');
    assert.deepEqual(errors,[]);
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
