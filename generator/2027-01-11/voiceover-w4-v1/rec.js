// Records Aurelle for Reel 6, frame by frame at 30 fps: home page (hero, categories, collections), the kundan set and its enquiry form, then more of the home page.
// The page's timers, CSS animations and hero video are slowed by F so they play at normal speed in the 30 fps frames.
const {chromium}=require('playwright');const fs=require('fs');
const F=5,STEP=F*1000/30,SITE='https://jewellerystore.websitemaderight.com';
const CUR=`<svg xmlns="http://www.w3.org/2000/svg" width="40" height="52" viewBox="0 0 17 22"><path d="M1 1v16l4-4 3 7 3-1.3L8 12h6z" fill="#000" stroke="#fff" stroke-width="1.3"/></svg>`;
const ease=x=>x<0?0:x>1?1:x*x*(3-2*x);
// cubic Hermite through (t,y,slope) knots, so the scroll never jerks
const herm=(K,t)=>{if(t<=K[0][0])return K[0][1];for(let i=0;i<K.length-1;i++){const[a,ya,ma]=K[i],[b,yb,mb]=K[i+1];if(t<=b){const h=b-a,s=(t-a)/h,s2=s*s,s3=s2*s;return (2*s3-3*s2+1)*ya+(s3-2*s2+s)*h*ma+(-2*s3+3*s2)*yb+(s3-s2)*h*mb}}return K[K.length-1][1]};
(async()=>{const b=await chromium.launch();
const mk=async(n,w=1440,h=900,d=1)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:d});
 await c.addInitScript(F=>{const si=window.setInterval,st=window.setTimeout;window.__st=st;window.setInterval=(f,d,...a)=>si(f,(d||0)*F,...a);window.setTimeout=(f,d,...a)=>st(f,(d||0)>50?d*F:d,...a)},F);
 const p=await c.newPage();const s=await c.newCDPSession(p);await s.send('Animation.enable');await s.send('Animation.setPlaybackRate',{playbackRate:1/F});
 fs.rmSync('rec/'+n,{recursive:true,force:true});fs.mkdirSync('rec/'+n,{recursive:true});return p};
const go=async(p,u,warm)=>{await p.goto(SITE+u,{waitUntil:'load'});await p.waitForTimeout(1200);
 if(warm)await p.evaluate(async w=>{for(let y=0;y<w;y+=450){scrollTo(0,y);await new Promise(r=>__st(r,110))}scrollTo({top:0,behavior:'instant'})},warm);
 await p.waitForTimeout(500);await dress(p)};
const dress=p=>p.evaluate(s=>{if(!document.getElementById('zz')){const d=document.createElement('div');d.id='zz';d.innerHTML=s;d.style.cssText='position:fixed;z-index:2147483647;pointer-events:none;left:0;top:0;transform:translate(-99px,0)';document.documentElement.appendChild(d)}},CUR);
const tick=p=>p.evaluate(r=>document.querySelectorAll('video').forEach(v=>{if(v.playbackRate!=r)v.playbackRate=r}),1/F);
let last={};
const shot=async(p,n,i)=>{await tick(p);const w=(last[n]||0)+STEP-Date.now();if(w>0)await p.waitForTimeout(w);last[n]=Date.now();await p.screenshot({path:`rec/${n}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:90})};
const cur=(p,x,y)=>p.evaluate(([x,y])=>{const d=document.getElementById('zz');if(d)d.style.transform=`translate(${x}px,${y}px)`},[x,y]);
const scr=(p,y)=>p.evaluate(y=>scrollTo({top:y,behavior:'instant'}),y);
const mv=(p,a,z,e)=>cur(p,a[0]+(z[0]-a[0])*ease(e),a[1]+(z[1]-a[1])*ease(e));
const jobs={
home1:async()=>{const n='home1',p=await mk(n);await go(p,'/',5200);const K=[[8.3,0,0],[12.8,1400,250],[19.0,2760,120]];
 for(let i=0;i<570;i++){await scr(p,herm(K,i/30));await shot(p,n,i)}},
prod:async()=>{const n='prod',VH=750,p=await mk(n,1200,VH,1.2);await go(p,'/jewellery/kundan-ruby-choker-set',1500);
 const box=async q=>{const r=await p.locator(q).first().boundingBox(),y=await p.evaluate(()=>scrollY);return {x:r.x,y:r.y+y,w:r.width,h:r.height}};
 const B=p.locator('a:has-text("Enquire about this piece")').first(),e=await box('a:has-text("Enquire about this piece")');
 const s1=Math.max(0,e.y+e.h/2-VH*.68),a=[1090,330],z=[e.x+e.w*.55,e.y+e.h*.5-s1];let s2,c,g;
 for(let i=0;i<159;i++){
  if(i<=78){await scr(p,s1*ease((i-8)/42));await mv(p,a,z,(i-30)/36)}
  if(i==79){await Promise.all([p.waitForURL(/contact/),B.click()]);await p.waitForLoadState('load');await p.waitForTimeout(900);await dress(p);await cur(p,z[0],z[1]);
   g=await box('[name=piece]');s2=g.y+g.h/2-VH*.52;c=[g.x+g.w*.9,g.y-s2+g.h+16];
   fs.writeFileSync('rec/prod.json',JSON.stringify({cut:79,vw:1200,vh:VH,sel:[g.x+g.w/2,g.y-s2+g.h/2],piece:await p.evaluate(()=>document.querySelector('[name=piece]').selectedOptions[0].text)}));console.log(fs.readFileSync('rec/prod.json','utf8'))}
  if(i>=79){await scr(p,s2*ease((i-84)/30));await mv(p,z,c,(i-96)/30);if(i==128)await p.evaluate(()=>document.querySelector('[name=piece]').focus())}
  await shot(p,n,i)}},
home2:async()=>{const n='home2',p=await mk(n);await go(p,'/',6400);const K=[[0,3880,120],[.8,4010,175],[8.0,5270,175],[8.8,5390,120]];
 await scr(p,3880);await p.waitForTimeout(1500);
 for(let i=0;i<264;i++){await scr(p,herm(K,i/30));await shot(p,n,i)}}};
await Promise.all(Object.entries(jobs).filter(([k])=>!process.argv[2]||process.argv[2].includes(k)).map(([k,j])=>j().catch(e=>console.log('ERR',k,e.message.slice(0,300)))));await b.close()})()
