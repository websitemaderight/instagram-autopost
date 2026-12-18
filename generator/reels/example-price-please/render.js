const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/reel.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const fps=30,dur=24;require('fs').mkdirSync(__dirname+'/fr',{recursive:true});
for(let i=0;i<fps*dur;i++){await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:`${__dirname}/fr/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
