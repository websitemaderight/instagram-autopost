import json,sys
def build(c):
    K=1.16
    shots=c['shots']
    layers=""
    for i,s in enumerate(shots):
        if s.get('clock'):
            inner=f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#16213f,#0b1020);color:#fff;text-align:center"><div style="margin-top:200px;font-size:40px;opacity:.8">{s["date"]}</div><div style="font-size:170px;font-weight:300;line-height:1.1">{s["clock"]}</div><div style="margin:90px 40px 0;background:rgba(245,245,245,.92);color:#111;border-radius:30px;padding:26px 30px;text-align:left;font-size:34px;line-height:1.3"><b style="display:block;font-size:26px;color:#666">REMINDER · now</b>{s["note"]}</div></div>'
        else:
            inner=f'<img src="{s["img"]}.jpg" style="position:absolute;left:0;top:0;width:100%">'
        ring=''
        if s.get('ring'):
            x,y,w,h=[v*K for v in s['ring']]
            ring=f'<div class="ring" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>'
        layers+=f'<div class="shot" id="s{i}">{inner}{ring}</div>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="gfl.css"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:'Noto Sans','Noto Sans Devanagari','Noto Color Emoji',sans-serif;background:#F9F8F3;position:relative}}
#wm{{position:absolute;top:226px;left:0;right:0;text-align:center;font-size:28px;color:#3b4a46}}
#ph{{position:absolute;left:{(1080-580-32)/2}px;top:278px;width:{580+32}px;height:{int(960*K)+32}px;border-radius:64px;background:#10231F;padding:16px;box-shadow:0 30px 60px rgba(16,35,31,.25)}}
#scr{{width:100%;height:100%;border-radius:48px;overflow:hidden;position:relative;background:#fff}}
.shot{{position:absolute;inset:0;opacity:0;transform-origin:50% 50%}}
.ring{{position:absolute;border:8px solid #FFB800;border-radius:18px;box-shadow:0 0 0 6px rgba(255,184,0,.25)}}
#cap{{position:absolute;left:0;right:0;top:1452px;text-align:center}}
#cap span{{display:inline-block;background:#10231F;color:#fff;font-size:58px;font-weight:700;padding:16px 44px;border-radius:30px}}
#end{{position:absolute;inset:0;background:#F9F8F3;opacity:0;display:flex;flex-direction:column;align-items:center;padding:330px 110px 0;text-align:center}}
#end img{{width:600px;margin-bottom:100px}} #end .p{{font-size:76px;font-weight:600;color:#10231F;line-height:1.25}}
#end .s{{font-size:50px;color:#10231F;margin-top:36px;line-height:1.35}} #end .k{{display:inline-block;background:#006B54;color:#fff;border-radius:60px;padding:28px 56px;font-size:54px;font-weight:600;margin-top:64px}}
#end .tag{{font-size:40px;color:#3b4a46;margin-top:44px}}
#cover{{position:absolute;inset:0;background:#10231F;display:none;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 90px}}
#cover .h{{font-size:100px;font-weight:700;color:#fff;line-height:1.25}} #cover .e{{font-size:180px;margin-bottom:30px}} #cover .w{{font-size:40px;color:#9FEBD0;margin-top:50px;font-weight:600}}
</style></head><body>
<div id="wm"><b>WebsiteMadeRight</b> · We build websites for small businesses</div>
<div id="ph"><div id="scr">{layers}</div></div>
<div id="cap"><span></span></div>
<div id="end"><img src="logo.svg"><div class="p">{c['end'][0]}</div><div class="s">{c['end'][1]}</div><div class="k">{c['hook']}</div><div class="tag">{c['hook_sub']}</div></div>
<div id="cover"><div class="e">{c['cover'][0]}</div><div class="h">{c['cover'][1]}</div><div class="w">WebsiteMadeRight</div></div>
<script>
const SH={json.dumps(shots,ensure_ascii=False)},TE={c['t_end']},TK={c['t_hook']};
function ease(p){{p=Math.max(0,Math.min(1,p));return 1-Math.pow(1-p,3)}}
window.setT=function(t){{
 document.getElementById('cover').style.display=t<0?'flex':'none';
 let cap='';
 SH.forEach((s,i)=>{{const e=document.getElementById('s'+i);const a=ease((t-s.t0)/0.35);const last=i==SH.length-1;const b=last?1:1-ease((t-s.t1)/0.35);e.style.opacity=t>=s.t0?Math.min(a,b>0?1:0)*(t<s.t1+0.35||last?1:0):0;
  const p=Math.max(0,Math.min(1,(t-s.t0)/(s.t1-s.t0)));
  if(s.zoom){{const z=1+(s.zoom[2]-1)*ease(p*1.6);e.style.transformOrigin=`${{s.zoom[0]/5}}% ${{s.zoom[1]/9.6}}%`;e.style.transform=`scale(${{z}})`;}}
  else if(s.pan){{e.style.transform=`translateY(${{-s.pan*ease(p*1.3)}}px)`;}}
  const r=e.querySelector('.ring');if(r){{const q=ease((t-s.t0-(s.rd||0.5))/0.3);r.style.opacity=q;r.style.transform=`scale(${{1.15-0.15*q}})`;}}
  if(t>=s.t0&&t<s.t1)cap=s.cap||'';}});
 const c=document.getElementById('cap');c.firstChild.textContent=cap;c.style.opacity=(cap&&t<TE)?1:0;
 const en=document.getElementById('end');en.style.opacity=ease((t-TE)/0.4);
 const k=en.querySelector('.k'),tg=en.querySelector('.tag');const q=ease((t-TK)/0.35);k.style.opacity=q;k.style.transform=`scale(${{0.85+0.15*q}})`;tg.style.opacity=q;
}};setT(0);
</script></body></html>'''
cfgs=json.load(open(sys.argv[1]))
for c in cfgs: open(c['id']+'.html','w').write(build(c))
json.dump([{'id':c['id'],'dur':c['dur']} for c in cfgs],open('meta.json','w'))
