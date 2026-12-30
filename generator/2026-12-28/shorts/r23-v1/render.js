const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/reel.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>load());
const st=process.argv[2];if(st){for(const t of st.split(',')){await p.evaluate(t=>t=='c'?cover():setT(+t),t);await p.screenshot({path:`${__dirname}/st_${t}.jpg`,type:'jpeg',quality:93})}}
else{fs.mkdirSync(__dirname+'/fr',{recursive:true});const N=Math.round(8.9*30);for(let i=0;i<N;i++){await p.evaluate(t=>setT(t),i/30);await p.screenshot({path:`${__dirname}/fr/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}}
await b.close()})()
