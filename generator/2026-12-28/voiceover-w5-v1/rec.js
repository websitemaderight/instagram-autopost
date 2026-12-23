// Records the websites we built for Reel 7. Drape Room on a phone is filmed frame by frame (moving hero); the rest are tall screenshots that the renderer scrolls.
const {chromium}=require('playwright');const fs=require('fs');
const F=5,STEP=F*1000/30;
const S={drape:'https://clothingstore.websitemaderight.com/',aurelle:'https://jewellerystore.websitemaderight.com/',food:'https://localfoodstore.websitemaderight.com/',salon:'https://salonbookings.websitemaderight.com/'};
const herm=(t,a,v)=>t<a?0:t<a+1?v*(t-a)**2/2:v*(t-a-.5);
(async()=>{const b=await chromium.launch();
const open=async(u,w,h,d,mob,slow)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:d,isMobile:mob,hasTouch:mob});
 if(slow)await c.addInitScript(F=>{const si=window.setInterval,st=window.setTimeout;window.__st=st;window.setInterval=(f,d,...a)=>si(f,(d||0)*F,...a);window.setTimeout=(f,d,...a)=>st(f,(d||0)>50?d*F:d,...a)},F);
 const p=await c.newPage();if(slow){const s=await c.newCDPSession(p);await s.send('Animation.enable');await s.send('Animation.setPlaybackRate',{playbackRate:1/F})}
 await p.goto(u,{waitUntil:'load'});await p.waitForTimeout(1500);
 await p.evaluate(async()=>{for(let y=0;y<5200;y+=450){scrollTo(0,y);await new Promise(r=>(window.__st||setTimeout)(r,120))}scrollTo({top:0,behavior:'instant'})});// close the store's own offer strips, so they can't be mistaken for our offer
 for(let k=0;k<3;k++){const x=p.locator('button[aria-label*="ismiss" i],button[aria-label*="close" i]').filter({visible:true}).first();if(await x.count())await x.click({timeout:1500}).catch(()=>{});}
 await p.waitForTimeout(900);return p};
const jobs=[];
for(const[n,u]of Object.entries(S).filter(([n])=>!process.argv[2]||n==process.argv[2])){
 jobs.push((async()=>{const p=await open(u,1080,1920,1,false);await p.screenshot({path:`rec/${n}-wide.jpg`,type:'jpeg',quality:92,fullPage:true,clip:{x:0,y:0,width:1080,height:3000}});await p.close()})());
 jobs.push((async()=>{const p=await open(u,412,892,1.5,true);await p.screenshot({path:`rec/${n}-phone.jpg`,type:'jpeg',quality:92,fullPage:true,clip:{x:0,y:0,width:412,height:3200}});await p.close()})())}
await Promise.all(jobs.map(j=>j.catch(e=>console.log('ERR',e.message.slice(0,200)))));
const p=await open(S.drape,412,892,1.5,true,true);fs.mkdirSync('rec/drape',{recursive:true});let last=0;
for(let i=0;i<390;i++){await p.evaluate(([y,r])=>{scrollTo({top:y,behavior:'instant'});document.querySelectorAll('video').forEach(v=>{if(v.playbackRate!=r)v.playbackRate=r})},[herm(i/30,4.0,165),1/F]);
 const w=last+STEP-Date.now();if(w>0)await p.waitForTimeout(w);last=Date.now();await p.screenshot({path:`rec/drape/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:92})}
await b.close();console.log('done')})()
