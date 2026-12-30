// Version 2 (30 Dec 2026): the changes agreed after ChatGPT's review. Loaded last, so it replaces the earlier versions.
{const S=REELS,PEN='<svg width=300 viewBox="0 0 300 300"><path d="M6 294 26 232 236 22l42 42L68 274z" fill=#1c4fa0 /><path d="M6 294 26 232l42 42z" fill=#f0d9b0 /><path d="M6 294l8-24 16 16z" fill=#222 /><path d="M236 22l42 42 14-14a16 16 0 0 0 0-22l-20-20a16 16 0 0 0-22 0z" fill=#0f2f66 /></svg>';
const seg=(t,a,b)=>ea((t-a)/(b-a)),hide=(...i)=>i.forEach(x=>$(x).style.opacity=0),popIn=(e,k,o='0 50%')=>{e.style.opacity=cl(k*10);e.style.transform=`scale(${.6+.4*po(k*1.6)})`;e.style.transformOrigin=o};
// 24: the page turns to 1 January
const L=[['होली?',1.7,2.1],['गर्मियों में?',2.75,3.15],['दिवाली?',3.8,4.2],['आज, 31 December?',4.85,5.7]];
S.s31={...S.s31,dur:11.6,end:9.2,cta:'कल दुकान कितने बजे खुलेगी?',ct:4.6,zoom:.02,
 html:`<style>.pgx{position:absolute;left:366px;top:669px;width:348px;height:431px}.pgx i{position:absolute;inset:0;background:url(r/cal1.png) -366px -669px/1080px 1920px}</style><div class=pgx id=jn style="background:#1a1108"><img src=r/jan.png style="position:absolute;inset:0;width:348px;height:431px;filter:brightness(.82)"></div><div id=pv style="position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:1500px;perspective-origin:540px 900px"><div class=pgx id=pg style="transform-origin:50% 0;backface-visibility:hidden"><i></i><div id=pd style="position:absolute;inset:0;background:#000;opacity:0"></div></div></div>`,
 top:`<style>.ln{position:absolute;left:70px;font-weight:700;line-height:1.22;color:#fff;text-shadow:0 4px 24px #000b;white-space:nowrap}.ln b{color:#FFC93C;display:inline-block;margin-left:24px}</style><div class=ln id=i0 style="top:226px;font-size:72px;color:#FFC93C">चलिए देखें,</div><div class=ln id=i1 style="top:318px;font-size:90px">दुकानदार छुट्टियाँ<br>कहाँ मनाते हैं?</div>`+L.map((x,i)=>`<div class=ln id=l${i} style="top:${550+i*70}px;font-size:60px">${x[0]}<b id=n${i}>दुकान पर।</b></div>`).join('')+`<div class=ln id=g1 style="top:300px;font-size:150px">और कल?</div><div class=ln id=g2 style="top:510px;font-size:112px;color:#FFC93C">Guess करो! 😄</div>`,
 draw:t=>{const inn=(e,T)=>{const k=t-T;$(e).style.opacity=cl(k*8);$(e).style.transform=`translateY(${26*(1-ea(k*4))}px)`};inn('i0',-1);inn('i1',.6);
 L.forEach((x,i)=>{inn('l'+i,x[1]);const k=t-x[2],e=$('n'+i);e.style.opacity=cl(k*10);e.style.transform=`scale(${.7+.3*po(k*1.6)})`;e.style.transformOrigin='0 50%'});
 $('m1').style.opacity=t<5.7?0:t<5.77?1:t<5.85?.35:1;const f=seg(t,6.75,7.3),lit=t>=6.6;$('jn').style.display=$('pv').style.display=lit?'':'none';$('pg').style.transform=`rotateX(${f*120}deg)`;$('pd').style.opacity=f*.5;$('pg').style.opacity=f>.98?0:1;
 if(t>7)for(const e of['i0','i1','l0','l1','l2','l3'])$(e).style.opacity=1-cl((t-7)*7);popIn($('g1'),t-7.3);popIn($('g2'),t-7.95)},
 cov:()=>{hide('l0','l1','l2','l3');$('m1').style.opacity=1;$('i0').style.fontSize='92px';$('i1').style.fontSize='112px';$('i1').style.top='350px'}};
// 25: ends on what the shopkeeper wanted too
S.sun={...S.sun,dur:10.8,end:8.4,tb:2.4,a:'घरवाले: “आज Sunday है,<br>एक चाय और?”',cta:'किसी अपने दुकानदार को भेजो',as:76,zoom:.05,move:()=>'translateY(170px) scale(1.18)',shade:'linear-gradient(#000b,#0009 34%,#0000 48%)',
 top:'<div class=t id=mn style="top:668px;font-size:104px;color:#fff;text-shadow:0 4px 24px #000b">मन तो मेरा भी था।</div>',
 draw:t=>{$('m1').style.opacity=seg(t,2,2.7)-.45*seg(t,5.2,7);$('mn').style.opacity=cl((t-5.2)*3);$('a').style.opacity=1-.55*seg(t,4.9,5.5);$('b').style.filter=`opacity(${1-.55*seg(t,4.9,5.5)})`},ct:3.5,ck:1,cat:250,cas:84,
 cov:()=>hide('mn','b')};
// 26: "and the salary?" before the plate turns
S.boss={...S.boss,move:t=>`translateY(${65-30*seg(t,5,5.8)}px) scale(${1.07+.17*seg(t,5,5.8)})`,dur:9.9,end:7.5,ct:3.75,cta:'और कौन-सा काम छूट गया?',top:S.boss.top+'<div class=t id=sq style="top:480px;font-size:150px;color:#FFD23F;text-shadow:0 4px 24px #000b">और salary?</div>',
 draw:t=>{for(let i=0;i<10;i++){const k=t-.6-i*.28,e=$('g'+i),q=t-3.95-(9-i)*.02;e.style.opacity=q>0?1-cl(q*6):cl(k*12);e.style.transform=`translateY(${q>0?900*q*q:0}px) rotate(${e.dataset.r}deg) scale(${.6+.4*po(k*1.8)})`}popIn($('sq'),t-4.35);
 const k=Math.floor((t-5.1)*20),on=t<5.1?0:k<12?2+k:1;for(let i=0;i<14;i++)$('m'+i).style.opacity=i==on?1:0}};
{const d=S.boss.draw;S.boss.draw=t=>{d(t);$('b').style.visibility=t>4.2?'hidden':''}}
// 27: the phone is busy sooner, and the last line lands the joke
S.call={...S.call,dur:9.9,end:7.5,ct:2.6,html:S.call.html+'<div class=bx id=k3 style="top:540px;background:#FFD84D;font-size:86px;padding:12px 34px;opacity:0">अब Boss बदल गया है।</div><div id=dk class=abs style="inset:0;background:#000"></div><div class=ct id=cvt style="top:250px;font-size:132px;font-weight:700;line-height:1.2;display:none">Job छोड़ने का<br><span style="color:#FFD84D">फ़ायदा?</span></div>',
 draw:T=>{$('dk').style.opacity=0;const q=ea((T-2.2)*4);$('cl').style.opacity=q;$('cl').style.transform=`translateY(${(1-q)*160}px)`;const t=Math.max(0,T-2.2),ph=t%1.1,rg=ph<.62&&t>0;$('av').style.transform=`scale(${1+.22*ph/1.1})`;$('av').style.opacity=1-ph/1.1;$('gr').style.transform=`translateX(${rg?6*Math.sin(t*75):0}px)`;$('s').firstElementChild.style.filter='';
 $('tm').style.marginLeft=(T>.4&&T<2.2?4*Math.sin(T*70)*(T%.9<.35?1:0):0)+'px';$('k2').style.opacity=T>5.3?0:cl((T-1.8)*8);$('k2').style.transform=`scale(${.8+.2*po((T-1.8)*1.6)})`;$('k2').style.transformOrigin='0 50%';popIn($('k3'),T-5.3);
 const n=T<3.1?0:Math.min(9,1+Math.floor((T-3.1)/.2));$('tm').textContent='6:'+p2(12+n);const c=n>8&&T>5.3;$('ms').textContent=!n||c?'Incoming call…':`${n} missed call${n>1?'s':''}`;$('ms').style.fontWeight=n?700:400},
 cov:()=>{for(const e of document.querySelectorAll('.bx,#tm,#dy'))e.style.display='none';$('cvt').style.display='';$('cl').style.transform='translateY(-190px) scale(1)'}};
// 28: same four beats, less waiting, and the tea comes back
{const f=S.face,d=f.draw,M=[[0,0],[1.45,.01],[3.5,2.7],[5.3,5.19],[5.31,6.2],[7.35,6.21],[9.5,9],[11.8,11.9],[20,20]];const map=t=>{for(let i=0;i<M.length-1;i++)if(t<M[i+1][0]){const[a,x]=M[i],[b,y]=M[i+1];return x+(t-a)*(y-x)/(b-a)}return t};
S.face={...f,dur:14.2,end:11.8,cta:'ऐसा scene देखा है?',html:f.html.replace('>भैया जी! कैसे हैं आप?<','>भैया जी!<br>चाय-वाय हो जाए?<').replace('>बोलिए।<','>पहले बताइए,<br>काम क्या है?<').replace('id=y3 style="left:330px;top:112px"','id=y3 style="left:400px;top:34px"').replace('id=y4 style="left:560px;top:112px"','id=y4 style="left:480px;top:34px"'),draw:t=>{d(map(t));$('hh').style.display=$('nx').style.display='none';
 // each line first fills the screen alone, then moves up and stays as the heading
 const two=t>=5.3,u=two?t-5.3:t,L=two?1.75:1.2,k=ea((u-L)/.32),f=(a,b)=>a+(b-a)*k,e=$('kd');e.style.height=f(1920,470)+'px';e.style.background=two?'#7A1230':'#14213d';
 $('kt').innerHTML=two?'जब वही customer<br><b>वापस करने</b> आए…':'जब customer<br><b>सामान ख़रीदने</b> आए…';$('kt').style.fontSize=f(116,82)+'px';$('kt').style.top=f(690,232)+'px';
 $('kn').style.opacity=two?cl((L-u)*12):0;const p=two?po((u-.55)*1.7):1;$('kt').style.opacity=two?cl((u-.5)*9):1;$('kt').style.transform=`scale(${.75+.25*p})`;$('kn').style.transform=`scale(${.75+.25*po(u*1.7)})`},
 cov:()=>{$('kd').style.display='none'}};S.face.html=S.face.html.replace('<div id=cv ','<div id=kd style="position:absolute;left:0;top:0;width:1080px;overflow:hidden;color:#fff;font-weight:700"><div id=kn style="position:absolute;left:70px;top:520px;font-size:84px;transform-origin:0 50%;background:#FFD23F;color:#14213d;border-radius:20px;padding:4px 34px;line-height:1.4">अगले दिन</div><div id=kt style="position:absolute;left:70px;line-height:1.28;white-space:nowrap;transform-origin:0 50%"></div><style>#kt b{color:#FFD23F}</style></div><div id=cv ')}
// 29: closing time in the shop, the lights go off one by one
S.emoji={...S.emoji,dur:9.2,end:6.8,tb:1.1,flat:0,ca:'#fff',cb:'#FFD23F',cw:'#fff',imgs:['shut0','shut1','shut2','shut3'],shade:'linear-gradient(#000c,#000a 34%,#0003 46%,#0000 60%)',zoom:.05,ct:1,cta:'आज का दिन, एक emoji में',
 html:'',top:[['#FFE14D','M56 122q44 52 88 0'],['#FFE14D','M66 132h68'],['#FFE14D','M60 142q40-40 80 0'],['#FFE14D','M66 128q34 26 68 0','<path d="M54 84h30M116 84h30" stroke=#1b1b3a stroke-width=11 stroke-linecap=round />']].map((x,i)=>`<div class=abs id=z${i} style="left:${66+i*222}px;top:745px">${EMO(...x).replace('width=230','width=206')}</div>`).join(''),
 draw:t=>{const o=[1,cl((t-2.6)*14),cl((t-3.6)*14),cl((t-4.6)*9)];$('s').style.filter=`brightness(${1-.25*o[1]-.25*o[2]+.35*o[3]})`;for(let i=0;i<4;i++){$('m'+i).style.opacity=o[i];const j=Math.max(0,Math.sin((t*2.4-i*.8)*2)),k=t-.15-i*.17;$('z'+i).style.transform=`translateY(${-26*j}px) rotate(${5*Math.sin(t*3+i)}deg) scale(${.5+.5*po(k*1.6)})`;$('z'+i).style.opacity=cl(k*9)}},
 cas:94,cov:()=>{hide('b');for(let i=0;i<4;i++)$('z'+i).style.top='600px'}};
// 30: Anu's wording; the viewer comments their own level
{const h=S.hard,d=h.draw;S.hard={...h,dur:8.8,end:6.4,ct:1.9,cta:'अपना level comment करो',
 html:h.html.replace(/<div id=ok[\s\S]*$/,'')+`<div id=ok class=abs style="left:70px;width:860px;top:1300px;background:#ffd24a;border-radius:26px;color:#0b1026;font-weight:700;font-size:60px;line-height:1.3;padding:12px 0;text-align:center;white-space:nowrap">आपका level क्या है?<br>Comment में लिखो!</div>`,
 draw:t=>{d(t<.9?t*1.1/.9:t<1.7?1.1+(t-.9):t<2.5?3.2+(t-1.7)*.8:3.95+(t-2.5));popIn($('ok'),t-3.5,'50% 0');
 // all three choices light up again when the question comes
 const k=cl((t-3.5)*6);if(k){for(const i of[0,1])$('h'+i).style.opacity=.35+.65*k;for(let i=0;i<3;i++){const p=.5+.5*Math.sin(t*5-i*1.1);$('h'+i).style.borderColor=`rgba(255,255,255,${.25+.75*p})`}$('cur').style.opacity=1-k}else $('cur').style.opacity=1},cov:()=>hide('ok')}}
// 32: the pen goes to tick "dance" and thinks again
{const h=S.dance;S.dance={...h,dur:10,end:7.6,ct:2,cta:'कौन-कौन relate करेगा?',html:h.html.replace(/<div id=dl[\s\S]*$/,'')+`<div id=dl class=abs style="left:150px;top:1292px;font-weight:700;font-size:67px;line-height:1.3;color:#c21d1d;transform:rotate(-2deg);white-space:nowrap">ये तो syllabus में नहीं था!!</div><div id=pen class=abs style="left:0;top:0"><div style="transform:scaleY(-1);height:300px">${PEN}</div></div>`,
 draw:t=>{const T=[.25,.85,1.45];for(let i=0;i<4;i++){const k=i<3?cl((t-T[i])/.28):0;$('v'+i).style.strokeDashoffset=1.001-k;$('v'+i).style.opacity=k?1:0}$('c3').style.opacity=cl((t-2.2)*8);
 // pen tip: ticks the three boxes, comes to the fourth, trembles, pulls back
 const P=[[-1,176,552],[.25,176,552],[.4,196,572],[.53,226,524],[.85,176,752],[1,196,772],[1.13,226,724],[1.45,176,952],[1.6,196,972],[1.73,226,924],[2.3,420,1090],[2.9,205,1150],[3.9,205,1150],[4.15,300,1100],[4.5,205,1150],[4.8,205,1150],[5.1,760,1230],[20,760,1230]];let x=0,y=0;for(let i=0;i<P.length-1;i++)if(t>=P[i][0]&&t<P[i+1][0]){const k=ea((t-P[i][0])/(P[i+1][0]-P[i][0]));x=P[i][1]+(P[i+1][1]-P[i][1])*k;y=P[i][2]+(P[i+1][2]-P[i][2])*k}
 const s=t>2.9&&t<4.8?1:0;$('pen').style.transform=`translate(${x-6+s*7*Math.sin(t*34)}px,${y-6+s*5*Math.sin(t*41)}px)`;$('dl').style.opacity=cl((t-5)*8);$('pen').style.opacity=1-cl((t-5.1)*5)},cov:()=>{hide('c3','dl');$('pen').style.transform='translate(520px,1130px)'}}}
// 33: starts on the first photo, ends with a camera click
{const h=S.team,d=h.draw;S.team={...h,dur:9.8,end:7.4,tb:-1,ct:.5,cta:'One-man team को भेजो',html:h.html+'<div id=fl class=abs style="inset:0;background:#fff;opacity:0"></div>',draw:t=>{d(t<3.3?(t<.8?1.9+t*.3:2.3+(t-.8)*(3.2/2.5)):5.5+(t-3.9<0?0:t-3.9));$('fl').style.opacity=t>4.25?.8*(1-cl((t-4.25)*5)):0},cov:()=>{$('fl').style.opacity=0}}}
// 31: an empty doorway, then the meme clip Anu supplied (laid in by meme31.sh)
S.pile={dur:12.8,end:10.4,ct:1.2,ck:1,tb:99,flat:1,a:'',b:'',cw:'#fff',zoom:.09,cta:'दुकानदार समझेंगे 😄',imgs:['leave'],shade:'linear-gradient(#000b,#0009 24%,#0000 40%)',
 top:`<div class=t id=qq style="top:236px;font-size:80px;color:#fff;text-shadow:0 4px 24px #000b">“एक customer<br>ख़ाली हाथ गया।<br><span id=q2 style="color:#FFD23F">क्या फ़र्क़ पड़ता है?”</span></div>`+S.pile.html.slice(S.pile.html.indexOf('<div id=mm')),
 draw:t=>{$('q2').style.opacity=cl((t-1.1)*8);$('mm').style.display=t>=3.4?'':'none'},cov:()=>{hide('q2')}};
// 34: the bill tells it, then the meme clip Anu supplied (laid in by meme34.sh)
{const h=S.disc;S.disc={...h,a:'',dur:12.7,end:10.3,ct:1.6,cta:'ऐसे customers के नाम ❤️',
 html:`<div style="position:absolute;inset:0;background:#F6A6B8"></div><div class=t id=kt style="left:70px;top:520px;font-weight:700;font-size:108px;line-height:1.42;white-space:nowrap;color:#231a05">जब customer<br><span style="position:relative;display:inline-block"><i id=kb style="position:absolute;left:-16px;right:-16px;top:14px;bottom:10px;background:#FFD23F;border-radius:14px;transform-origin:0 50%"></i><span style="position:relative">बिना discount माँगे</span></span><br>पूरा bill दे दे…</div>`+h.html.slice(h.html.indexOf('<div id=mm')),
 draw:t=>{// Anu, 30 Dec: no cash memo; the line has the screen to itself, then the clip
 $('kb').style.transform='scaleX('+ea((t-.7)/.45)+')';const m=t>=2.6;$('mm').style.display=m?'':'none';$('w').style.color=m?'#fff':'#231a05'},cov:()=>{}}
}
}
