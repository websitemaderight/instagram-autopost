"""Short Reel generator: config -> HTML page with window.setT(t). Safe zones: top 220, bottom 350, right 150."""
import json, sys, html
def esc(x): return x
def build(c):
    hook_end = c['hook_end']
    if c.get('kind') == 'funny':
        t2 = t3 = 999; t4 = hook_end + c.get('pause', 1.4)
    else:
        t2, t3, t4 = hook_end, hook_end + 3.8, hook_end + 3.8 + c.get('sol_dur', 5.6)
    c['dur'] = t4 + 3.6
    if c['mode'] == 'chat':
        hook_html = f'''<div id="phone"><div id="hdr"><span class="back">←</span><div id="av">🙂</div><div><div id="nm">{c.get('contact','+91 98•• ••• •21')}</div><div id="st">online</div></div></div>
 <div id="msgs"></div><div id="bar"><div class="in2">Message</div><div class="mic">🎤</div></div></div>'''
    else:
        hook_html = '''<div id="lock"><div id="clk">11:47</div><div id="dt">''' + c.get("date","Saturday, 26 December") + '''</div><div id="msgs"></div></div>'''
    sites = json.dumps(c['sites']); STEP=c.get('step',1.15); SCR=c.get('scroll',90); msgs = json.dumps(c['msgs'], ensure_ascii=False)
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="gfl.css"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:'Noto Sans','Noto Sans Devanagari','Noto Color Emoji',sans-serif;background:#0b141a;position:relative}}
#cap{{position:absolute;top:0;left:0;right:0;height:500px;background:#F9F8F3;padding:240px 90px 0;text-align:center}}
#cap .c{{font-size:60px;font-weight:600;line-height:1.3;color:#10231F}}
#wm{{position:absolute;top:440px;left:0;right:0;text-align:center;font-size:28px;color:#6b7a75;font-weight:500}}
#phone{{position:absolute;top:500px;left:0;right:0;bottom:0;background:#EFE7DE}}
#hdr{{height:140px;background:#F0F2F5;display:flex;align-items:center;padding:0 34px;gap:26px;border-bottom:1px solid #d9dcdf}}
#hdr .back{{font-size:54px;color:#54656f}}
#av{{width:92px;height:92px;border-radius:50%;background:#c9d3d9;display:flex;align-items:center;justify-content:center;font-size:50px}}
#nm{{font-size:42px;font-weight:500;color:#111b21}} #st{{font-size:30px;color:#667781;margin-top:4px}} #st.typ{{color:#008069}}
#phone #msgs{{position:absolute;top:140px;left:0;right:0;bottom:480px;overflow:hidden;padding:20px 160px 20px 40px;display:flex;flex-direction:column;justify-content:flex-end}}
.m{{display:flex;margin:8px 0}} .m.out{{justify-content:flex-end}}
.b{{max-width:740px;padding:16px 24px 12px;border-radius:22px;font-size:43px;line-height:1.3;color:#111b21;box-shadow:0 1px 1px rgba(0,0,0,.13)}}
.in .b{{background:#fff;border-top-left-radius:6px}} .out .b{{background:#D9FDD3;border-top-right-radius:6px}}
.t{{font-size:25px;color:#667781;margin-left:20px;float:right;margin-top:20px}} .tk{{color:#53bdeb;margin-left:6px}}
.ph{{display:inline-block;background:#c7d7c9;border-radius:14px;padding:30px 40px;font-size:40px;color:#3b4a46}}
#typing{{display:none;margin:8px 0}} #typing .b{{background:#fff;padding:24px 28px}}
.d{{display:inline-block;width:15px;height:15px;border-radius:50%;background:#8696a0;margin:0 5px}}
#bar{{position:absolute;left:0;right:0;bottom:360px;height:104px;display:flex;align-items:center;padding:0 24px;gap:18px}}
#bar .in2{{flex:1;height:92px;border-radius:46px;background:#fff;font-size:40px;color:#8696a0;display:flex;align-items:center;padding:0 34px}}
#bar .mic{{width:92px;height:92px;border-radius:50%;background:#00A884;display:flex;align-items:center;justify-content:center;font-size:42px}}
#lock{{position:absolute;top:500px;left:0;right:0;bottom:0;background:linear-gradient(160deg,#2b3a67,#6a3e6e 60%,#c0745f)}}
#clk{{text-align:center;color:#fff;font-size:170px;font-weight:300;margin-top:40px}} #dt{{text-align:center;color:#fff;font-size:40px;opacity:.85}}
#lock #msgs{{position:absolute;top:400px;left:50px;right:170px;}}
.n{{background:rgba(245,245,245,.88);border-radius:34px;padding:24px 30px;margin-bottom:18px;display:flex;gap:22px;align-items:center}}
.n .ic{{width:76px;height:76px;border-radius:18px;background:#25D366;display:flex;align-items:center;justify-content:center;font-size:42px;flex:none}}
.n .tx{{font-size:36px;color:#111;line-height:1.3}} .n .tx b{{display:block;font-size:30px;color:#555;font-weight:600}}
.sc{{position:absolute;inset:0;opacity:0;display:flex;flex-direction:column;align-items:center;text-align:center}}
#s2{{background:#10231F;justify-content:center;padding:0 110px 200px}}
#s2 .a{{font-size:88px;font-weight:600;color:#fff;line-height:1.25}} #s2 .b2{{font-size:60px;color:#9FEBD0;line-height:1.35;margin-top:56px;font-weight:500}}
#s3{{background:#F9F8F3;padding:240px 90px 0}}
#s3 .a{{font-size:82px;font-weight:600;color:#10231F;line-height:1.2}} #s3 .b2{{font-size:46px;color:#3b4a46;line-height:1.4;margin-top:26px}}
#ph{{margin-top:44px;width:500px;height:860px;border-radius:60px;background:#10231F;padding:16px;position:relative;box-shadow:0 30px 60px rgba(16,35,31,.25)}}
#ph .scr{{width:100%;height:100%;border-radius:46px;overflow:hidden;position:relative;background:#fff}} #ph img{{position:absolute;left:0;top:0;width:100%;opacity:0}}
#chip{{position:absolute;bottom:-38px;left:50%;transform:translateX(-50%);background:#006B54;color:#fff;font-size:42px;font-weight:600;padding:16px 42px;border-radius:50px;white-space:nowrap}}
#end{{position:absolute;inset:0;background:#F9F8F3;opacity:0;display:flex;flex-direction:column;align-items:center;padding:330px 110px 0;text-align:center}}
#end img{{width:600px;margin-bottom:100px}} #end .p{{font-size:76px;font-weight:600;color:#10231F;line-height:1.2}}
#end .s{{font-size:52px;color:#10231F;margin-top:36px}} #end .k{{display:inline-block;background:#006B54;color:#fff;border-radius:60px;padding:28px 56px;font-size:54px;font-weight:600;margin-top:64px}}
#end .tag{{font-size:40px;color:#3b4a46;margin-top:44px}}
#cover{{position:absolute;inset:0;background:#10231F;display:none;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 90px}}
#cover .h{{font-size:104px;font-weight:700;color:#fff;line-height:1.2}} #cover .e{{font-size:180px;margin-bottom:30px}} #cover .w{{font-size:40px;color:#9FEBD0;margin-top:50px;font-weight:600}}
</style></head><body>
<div id="cap"><div class="c">{c['caption']}</div></div><div id="wm"><b>WebsiteMadeRight</b> · We build websites for small businesses</div>
{hook_html}
<div class="sc" id="s2"><div class="a" id="s2a">{c['problem'][0]}</div><div class="b2" id="s2b">{c['problem'][1]}</div></div>
<div class="sc" id="s3"><div class="a">{c['solution'][0]}</div><div class="b2">{c['solution'][1]}</div>
<div id="ph" style="{'width:%dpx;height:%dpx' % tuple(c['ph']) if c.get('ph') else ''}"><div class="scr">{''.join(f'<img src="{s[0]}.jpg">' for s in c['sites'])}</div><div id="chip"></div></div></div>
<div id="ov" style="position:absolute;left:0;right:0;top:730px;text-align:center;opacity:0"><span style="display:inline-block;background:#10231F;color:#fff;font-size:76px;font-weight:700;padding:30px 60px;border-radius:40px;box-shadow:0 20px 50px rgba(0,0,0,.3)"></span></div>
<div id="end"><img src="logo.svg">{(c.get('end_html') or '<div class="p">We build websites<br>for small businesses.</div>') if c.get('kind')=='funny' else '<div class="p">Websites starting<br>from ₹7,999</div><div class="s">Free preview before you pay.</div>'}
<div class="k">{c['hook']}</div><div class="tag">{c['hook_sub']}</div></div>
<div id="cover"><div class="e">{c['cover'][0]}</div><div class="h">{c['cover'][1]}</div><div class="w">WebsiteMadeRight</div></div>
<script>
const TL={c.get("typ_lead",0.7)}, OV={json.dumps(c.get("overlay") or [999,0,""], ensure_ascii=False)}, STEP={STEP}, SCR={SCR}, MODE="{c['mode']}", S={msgs}, SITES={sites}, T2={t2}, T3={t3}, T4={t4};
const box=document.getElementById('msgs');
const typing=document.createElement('div');typing.id='typing';typing.innerHTML='<div class="b"><span class="d"></span><span class="d"></span><span class="d"></span></div>';
const DR=S.filter(m=>m[1]=='draft');const S2=S.filter(m=>m[1]!='draft');
const els=S2.map(([t,s,x,c])=>{{const d=document.createElement('div');
 if(MODE=='chat'){{d.className='m '+s;d.innerHTML=`<div class="b">${{x}}<span class="t">${{c}}${{s=='out'?'<span class="tk">✓✓</span>':''}}</span></div>`;}}
 else{{d.className='n';const hi=s.startsWith('Mummy');if(hi)d.style.background='#fff';d.innerHTML=`<div class="ic" style="${{hi?'background:#FF6B8A':''}}">${{hi?'❤️':'💬'}}</div><div class="tx" style="${{hi?'font-size:48px;font-weight:700':''}}"><b>${{s}} · now</b>${{x}}</div>`;}}
 box.appendChild(d);return d}});
if(MODE=='chat')box.appendChild(typing);
function ease(p){{p=Math.max(0,Math.min(1,p));return 1-Math.pow(1-p,3)}}
window.setT=function(t){{
 document.getElementById('cover').style.display=t<0?'flex':'none';
 let ty=false;
 S2.forEach(([st,s],i)=>{{const e=els[i];const p=ease((t-st)/0.25);e.style.display=t>=st?'flex':'none';e.style.opacity=p;
  e.style.transform=MODE=='chat'?`translateY(${{24*(1-p)}}px) scale(${{0.96+0.04*p}})`:`translateY(${{-40*(1-p)}}px)`;
  if(MODE=='chat'&&s=='in'&&t>=st-TL&&t<st&&(i==0||S2[i-1][1]=='out'||st-S2[i-1][0]>0.8))ty=true;}});
 if(MODE=='chat'){{const bar=document.querySelector('#bar .in2');let txt='';DR.forEach(([st,s,x,d])=>{{if(t>=st&&t<st+d){{const p=(t-st)/d;const n=Math.floor(x.length*Math.min(1,p/0.55));const k=p<0.75?n:Math.floor(x.length*Math.max(0,1-(p-0.75)/0.2));txt=x.slice(0,k)+(Math.floor(t*3)%2?'|':'');}}}});bar.textContent=txt||'Message';bar.style.color=txt?'#111b21':'#8696a0';}}
 if(MODE=='chat'){{typing.style.display=ty?'flex':'none';box.appendChild(typing);
  typing.querySelectorAll('.d').forEach((d,j)=>d.style.transform=`translateY(${{-8*Math.max(0,Math.sin(t*6-j*0.9))}}px)`);
  const st=document.getElementById('st');st.textContent=ty?'typing…':'online';st.className=ty?'typ':'';}}
 const f=(a,b)=>ease((t-a)/0.4)*(1-ease((t-b)/0.4));
 document.getElementById('s2').style.opacity=f(T2,T3+0.6);
 document.getElementById('s2a').style.opacity=ease((t-T2-0.3)/0.4);document.getElementById('s2b').style.opacity=ease((t-T2-1.5)/0.4);
 document.getElementById('s3').style.opacity=f(T3,T4+0.6);
 const imgs=document.querySelectorAll('#ph img');const k=Math.max(0,Math.min(SITES.length-1,Math.floor((t-T3-0.6)/STEP)));
 imgs.forEach((im,i)=>{{im.style.opacity=i==k?1:0;const lt=t-T3-0.6-i*STEP;im.style.transform=`translateY(${{-Math.max(0,Math.min(STEP,lt))*SCR}}px)`}});
 if(SITES.length)document.getElementById('chip').textContent=SITES[k][1];
 const ov=document.getElementById('ov');ov.firstChild.textContent=OV[2];const op=ease((t-OV[0])/0.25)*(1-ease((t-OV[0]-OV[1])/0.25));ov.style.opacity=op;ov.style.transform=`scale(${{0.8+0.2*op}})`;
 document.getElementById('end').style.opacity=ease((t-T4)/0.4);
}};
setT(0);
</script></body></html>'''
if __name__=="__main__":
    cfgs=json.load(open(sys.argv[1]))
    for c in cfgs:
        h=build(c); open(f"{c['id']}.html","w").write(h); c['_dur']=c['dur']
    json.dump([{k:c[k] for k in ('id','dur','msgs','mode')} for c in cfgs],open('meta.json','w'),ensure_ascii=False)
