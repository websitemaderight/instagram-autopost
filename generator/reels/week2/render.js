const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const meta=JSON.parse(fs.readFileSync(__dirname+'/meta.json'));const b=await chromium.launch();
for(const m of meta){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/'+m.id+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const dir=__dirname+'/fr_'+m.id;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
await p.evaluate(()=>setT(-1));await p.screenshot({path:__dirname+'/'+m.id+'-cover.jpg',type:'jpeg',quality:92});
const n=Math.round(m.dur*30);for(let i=0;i<n;i++){await p.evaluate(t=>setT(t),i/30);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await p.close();}await b.close();})();
