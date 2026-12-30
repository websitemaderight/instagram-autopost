// Replaces the Sunday short (25). Proven idea DRlm5mpjHCv: a parked car blocks the shop, the driver is a customer
REELS.car={dur:11.6,end:9.2,ct:.5,tb:99,flat:1,a:'',b:'',cw:'#fff',zoom:.05,cta:'किसी दुकानदार को भेजो 😄',imgs:['car0','car1'],shade:'linear-gradient(#0006,#0003 28%,#0000 34%)',
 top:`<style>.k{position:absolute;left:70px;top:236px;width:860px;font-weight:700;line-height:1.26;color:#fff;text-shadow:0 4px 24px #000b}</style>
<div id=dk class=abs style="inset:0;background:#0008"></div>
<div id=k1 class=k style="font-size:100px">दुकान के सामने<br>गाड़ी किसने<br><span style="color:#FFD23F">खड़ी की?! 😡</span></div>
<div id=k2 class=abs style="left:70px;top:1090px;width:840px;transform-origin:30% 100%"><div style="background:#fff;border-radius:48px;padding:40px 48px;font-weight:700;color:#10231F"><div style="font-size:42px;color:#006B54;margin-bottom:8px">गाड़ी वाला:</div><div style="font-size:84px;line-height:1.28">“भैया, आपसे ही<br>सामान लेना है।”</div></div><div style="position:absolute;left:180px;bottom:-46px;border:26px solid transparent;border-top:50px solid #fff;border-bottom:0"></div></div>
<div id=k3 class=k style="font-size:108px;color:#FFD23F">अरे, आइए आइए!</div><div id=k4 class=k style="top:396px;font-size:80px">गाड़ी यहीं रहने दीजिए! 😄</div>`,
 draw:t=>{const B=t>=5.5;$('m1').style.opacity=+B;$('k1').style.display=t<2.9?'':'none';const on=t>=2.9&&!B;$('dk').style.opacity=on?1:0;$('k2').style.display=on?'':'none';$('k2').style.transform='scale('+(.7+.3*po((t-2.9)*1.8))+')';
 $('k3').style.display=B?'':'none';$('k3').style.transform='scale('+(.8+.2*po((t-5.5)*1.8))+')';$('k3').style.transformOrigin='0 50%';$('k4').style.opacity=cl((t-6.7)*8)},
 move:t=>t<.35?`translateX(${Math.sin(t*90)*14*(1-t/.35)}px)`:''};
