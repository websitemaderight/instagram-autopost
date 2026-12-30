// Reel 24: one line at a time, starting with "चलिए देखें,"
(()=>{const L=[['होली?',2.5,3.05],['गर्मियों में?',3.7,4.25],['दिवाली?',4.9,5.45],['आज, 31 December?',6.1,7.2]];
REELS.s31={dur:11.8,end:9.4,tb:99,a:'',b:'',shade:'linear-gradient(#000c,#0009 38%,#0000 50%)',cta:'ऐसे दुकानदार को tag करो',imgs:['cal0','cal1'],ct:9.2,zoom:.02,ck:1,move:t=>'translateY(270px) scale(1.24)',
 top:`<style>.ln{position:absolute;left:70px;font-weight:700;line-height:1.22;color:#fff;text-shadow:0 4px 24px #000b;white-space:nowrap}.ln b{color:#FFC93C;display:inline-block;margin-left:24px}</style><div class=ln id=i0 style="top:226px;font-size:72px;color:#FFC93C">चलिए देखें,</div><div class=ln id=i1 style="top:318px;font-size:90px">दुकानदार छुट्टियाँ<br>कहाँ मनाते हैं?</div>`+L.map((x,i)=>`<div class=ln id=l${i} style="top:${556+i*72}px;font-size:62px">${x[0]}<b id=n${i}>दुकान पर।</b></div>`).join(''),
 draw:t=>{const inn=(e,T)=>{const k=t-T;$(e).style.opacity=cl(k*8);$(e).style.transform=`translateY(${26*(1-ea(k*4))}px)`};inn('i0',-1);inn('i1',1);
 L.forEach((x,i)=>{inn('l'+i,x[1]);const k=t-x[2],e=$('n'+i);e.style.opacity=cl(k*10);e.style.transform=`scale(${.7+.3*po(k*1.6)})`;e.style.transformOrigin='0 50%'});
 $('m1').style.opacity=t<7.2?0:t<7.27?1:t<7.35?.35:1}}})();
