#!/usr/bin/env python3
"""Render websitemaderight Instagram slides (1080x1350 JPEG) from templates."""
import json, os, subprocess, sys
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
BUILD = os.path.join(ROOT, "build")
os.makedirs(OUT, exist_ok=True); os.makedirs(BUILD, exist_ok=True)

GREEN = "#006B54"; INK = "#10231F"; NAVY = "#0A2033"; CREAM = "#F9F8F3"; MINT = "#E7F1E9"; WA = "#25D366"

LOGO = f"""<svg viewBox="0 0 48 40" width="58" height="48"><rect x="2" y="2" width="44" height="36" rx="7" fill="#fff" stroke="{NAVY}" stroke-width="3.5"/>
<rect x="2" y="2" width="44" height="9" rx="6" fill="{NAVY}"/><circle cx="9" cy="6.5" r="1.6" fill="#fff"/><circle cx="14" cy="6.5" r="1.6" fill="#fff"/><circle cx="19" cy="6.5" r="1.6" fill="#fff"/>
<path d="M13 24 l7 7 l14 -15" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>"""

def brand(dark=False):
    f = "brand/horizontal-dark.svg" if dark else "brand/horizontal.svg"
    return f'<div class="brand"><img src="{f}" style="height:58px;display:block" alt="WebsiteMadeRight"></div>'

CSS = f"""
@import url('fonts/local.css');
@import url('fonts/noto.css');
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:'DM Sans','Noto Sans Devanagari','Noto Color Emoji',sans-serif;color:{INK};background:{CREAM};position:relative}}
.serif{{font-family:'Instrument Serif',serif;font-weight:400;letter-spacing:-1px;line-height:.98}}
.brand{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:34px;letter-spacing:-.5px}}
.top{{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center}}
.pill{{background:{MINT};color:{GREEN};font-weight:700;font-size:24px;padding:12px 22px;border-radius:40px;text-transform:uppercase;letter-spacing:2px}}
.foot{{position:absolute;left:72px;right:72px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:500}}
.wa{{display:inline-flex;align-items:center;gap:12px;background:{GREEN};color:#fff;font-weight:700;padding:20px 30px;border-radius:16px;font-size:28px}}
.phone{{position:absolute;border:16px solid {INK};border-radius:58px;overflow:hidden;background:#fff;box-shadow:0 40px 80px rgba(16,35,31,.25)}}
.phone img{{width:100%;height:100%;object-fit:cover;object-position:left top;display:block}}
.num{{font-family:'Instrument Serif',serif;font-size:220px;color:{GREEN};line-height:.8}}
ul.ticks{{list-style:none}} ul.ticks li{{font-size:36px;padding:16px 0 16px 64px;position:relative;border-bottom:2px solid #dfe7e1;line-height:1.25}}
ul.ticks li:before{{content:'✓';position:absolute;left:0;top:14px;width:44px;height:44px;border-radius:50%;background:{GREEN};color:#fff;font-size:26px;display:flex;align-items:center;justify-content:center;font-weight:700}}
.swipe{{font-weight:700;color:{GREEN}}}
"""

WA_ICON = '<svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.1.1.6-.1 1.1z"/></svg>'

CHAT_ICON = '<svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H9l-5 4v-4H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/></svg>'

def sig(s, default="@websitemaderight"):
    # brand signature: says what we do, not just the handle
    if s.get("sig"):
        return '<span style="text-align:right;line-height:1.25"><b>WebsiteMadeRight</b><br><span style="font-size:22px;opacity:.8">We build websites for small businesses</span></span>'
    return f'<span>{default}</span>'

def foot(s, default_cta="Get your free website preview", right="websitemaderight.com"):
    if s.get("hook"):
        return f'<div class="foot"><span class="wa">{CHAT_ICON}{s["hook"]}</span>{sig(s)}</div>'
    if s.get("swipe"):
        return f'<div class="foot"><span class="swipe" style="font-size:30px">{s["swipe"]}</span>{sig(s)}</div>'
    if s.get("soft"):
        return f'<div class="foot"><span style="color:{GREEN};font-weight:700">{s["soft"]}</span><span>@websitemaderight</span></div>'
    return f'<div class="foot">{cta(s.get("cta", default_cta))}<span>{right}</span></div>'

def cta(text="Get your free website preview"):
    return f'<span class="wa">{WA_ICON}{text}</span>'

def shot(name): return f"shots/{name}.jpg"

# ---------- templates ----------
def t_showcase(s):
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;top:190px;width:500px">
 <div class="serif" style="font-size:96px">{s['title']}</div>
 <div class="serif" style="font-size:96px;color:{GREEN};font-style:italic;margin-top:6px">{s.get('accent','')}</div>
 <p style="font-size:32px;line-height:1.4;margin-top:36px;color:#3b4a46">{s['body']}</p>
 <div style="margin-top:36px;font-size:26px;color:#5c6b66">A website we built<br><b style="color:{INK};font-size:30px">{s['site']}</b></div>
</div>
<div style="position:absolute;right:-40px;top:150px;width:520px;height:1010px;background:{MINT};border-radius:60px 0 0 60px"></div>
<div class="phone" style="right:{s.get('px',70)}px;top:{s.get('pt',190)}px;width:{s.get('pw',440)}px;height:{s.get('phh',880)}px"><img src="{shot(s['shot'])}"></div>
{f'<div style="position:absolute;left:580px;top:{s.get("ry",228)}px;width:420px;height:{s.get("rh",80)}px;border:7px solid #FFB800;border-radius:16px"></div><div style="position:absolute;left:72px;top:{s.get("cy",800)}px;width:466px;background:#FFD66E;color:#10231F;border-radius:22px;padding:22px 28px;font-size:30px;font-weight:700;line-height:1.3;box-shadow:0 14px 30px rgba(16,35,31,.15)">{s["callout"]}</div>' if s.get('callout') else ''}
{foot(s)}"""

def t_cover(s):  # dark green carousel/statement cover
    return f"""<body style="background:{GREEN};color:#fff">
<div class="top">{brand(True)}<span class="pill" style="background:rgba(255,255,255,.14);color:#fff">{s.get('tag','Tips')}</span></div>
<div style="position:absolute;left:72px;right:72px;top:330px">
 {f'<div style="font-size:40px;font-weight:700;color:#9FEBD0;margin-bottom:28px">{s["kicker"]}</div>' if s.get('kicker') else ''}
 <div class="serif" style="font-size:{s.get('size',132)}px">{s['title']}</div>
 <div class="serif" style="font-size:{s.get('size',132)}px;font-style:italic;color:#9FEBD0">{s.get('accent','')}</div>
 <p style="font-size:36px;line-height:1.4;margin-top:48px;opacity:.9;max-width:820px">{s.get('body','')}</p>
</div>
<div class="foot" style="color:#fff"><span style="font-weight:700">{s.get('footl','Swipe to read →')}</span>{sig(s) if s.get('sig') else '<span style="opacity:.8">@websitemaderight</span>'}</div></body>"""

def t_point(s):  # numbered carousel slide
    return f"""<div class="top">{brand()}<span style="font-size:26px;color:#5c6b66">{s['page']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:260px">
 <div class="num">{s['n']}</div>
 <div class="serif" style="font-size:92px;margin-top:40px">{s['title']}</div>
 <p style="font-size:38px;line-height:1.45;margin-top:40px;color:#3b4a46">{s['body']}</p>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:150px;background:{MINT};border-radius:24px;padding:30px 36px;font-size:30px;line-height:1.4"><b style="color:{GREEN}">The fix:</b> {s['fix']}</div>
<div class="foot" style="bottom:52px;font-size:24px;color:#5c6b66"><span>websitemaderight.com</span><span class="swipe">{s.get('next','Swipe →')}</span></div>"""

def t_end(s):  # carousel last slide CTA
    return f"""<body style="background:{MINT}">
<div class="top">{brand()}</div>
<div style="position:absolute;left:72px;right:72px;top:300px;text-align:center">
 <div class="serif" style="font-size:118px">{s['title']}</div>
 <div class="serif" style="font-size:118px;color:{GREEN};font-style:italic">{s.get('accent','')}</div>
 <p style="font-size:36px;line-height:1.45;margin:48px auto 0;max-width:820px;color:#3b4a46">{s['body']}</p>
 <div style="margin-top:64px">{f'<span class="wa" style="font-size:36px;padding:24px 38px">{CHAT_ICON}{s["hook"]}</span>' if s.get('hook') else cta(s.get('cta','Message us on WhatsApp'))}</div>
 <p style="font-size:30px;margin-top:36px;font-weight:700">{s.get('sub','+91 94672 80004 · websitemaderight.com')}</p>
</div></body>"""

def t_list(s):
    items = "".join(f"<li>{i}</li>" for i in s['items'])
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:200px">
 <div class="serif" style="font-size:104px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div>
 <ul class="ticks" style="margin-top:50px">{items}</ul>
 <p style="font-size:26px;color:#5c6b66;margin-top:28px">{s.get('note','')}</p>
</div>
{foot(s)}"""

def t_steps(s):
    rows = "".join(f"""<div style="display:flex;gap:36px;align-items:flex-start;padding:30px 0;border-bottom:2px solid #dfe7e1">
<div style="font-family:'Instrument Serif';font-size:88px;color:{GREEN};line-height:.9;width:110px">0{i+1}</div>
<div><div style="font-size:40px;font-weight:700">{t}</div><div style="font-size:30px;color:#4b5b56;margin-top:8px;line-height:1.35">{d}</div></div></div>"""
        for i, (t, d) in enumerate(s['steps']))
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:190px">
 <div class="serif" style="font-size:100px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div>
 <div style="margin-top:30px">{rows}</div></div>
{foot(s)}"""

def t_price(s):
    cards = "".join(f"""<div style="background:#fff;border:2px solid #dfe7e1;border-radius:28px;padding:34px 40px;display:flex;justify-content:space-between;align-items:center;margin-bottom:24px">
<div><div style="font-size:40px;font-weight:700">{n}</div><div style="font-size:28px;color:#4b5b56;margin-top:6px">{d}</div></div>
<div style="text-align:right"><div style="font-size:22px;color:#5c6b66">From</div><div style="font-size:56px;font-weight:700;color:{GREEN}">{p}</div></div></div>"""
        for n, d, p in s['plans'])
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:190px">
 <div class="serif" style="font-size:100px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div>
 <p style="font-size:32px;color:#3b4a46;margin:24px 0 44px">{s['body']}</p>{cards}
 <p style="font-size:24px;color:#5c6b66;margin-top:12px">{s.get('note','')}</p></div>
{foot(s) if s.get('hook') else '<div class="foot">'+cta('Ask us which plan fits')+'<span>websitemaderight.com</span></div>'}"""

def t_big(s):  # big statement on cream
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:270px">
 <div style="font-size:34px;font-weight:700;color:{GREEN};text-transform:uppercase;letter-spacing:3px">{s.get('kicker','')}</div>
 <div class="serif" style="font-size:150px;margin-top:24px">{s['title']}</div>
 <div class="serif" style="font-size:150px;color:{GREEN};font-style:italic">{s.get('accent','')}</div>
 <p style="font-size:38px;line-height:1.45;margin-top:44px;color:#3b4a46;max-width:880px">{s['body']}</p>
 <p style="font-size:24px;color:#5c6b66;margin-top:30px">{s.get('source','')}</p></div>
{foot(s)}"""

def t_grid(s):
    ph = "".join(f'<div style="text-align:center"><div class="phone" style="position:relative;width:290px;height:580px;border-width:11px;border-radius:40px"><img src="{shot(k)}"></div><div style="font-size:26px;font-weight:700;margin-top:18px">{n}</div></div>' for k, n in s['sites'])
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:180px"><div class="serif" style="font-size:96px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div></div>
<div style="position:absolute;left:40px;right:40px;top:440px;display:flex;justify-content:space-around">{ph}</div>
<div class="foot">{cta()}<span>{s.get('footr','Swipe →')}</span></div>"""

def t_chat(s):  # chat-screen joke
    rows = ""
    for side, text in s['msgs']:
        if side == "in":
            rows += f'<div style="display:flex;margin:14px 0"><div style="background:#fff;border-radius:6px 26px 26px 26px;padding:20px 28px;font-size:36px;box-shadow:0 2px 0 #dfe7e1;max-width:720px">{text}</div></div>'
        else:
            rows += f'<div style="display:flex;justify-content:flex-end;margin:14px 0"><div style="background:#D9FDD3;border-radius:26px 6px 26px 26px;padding:20px 28px;font-size:36px;max-width:720px">{text}</div></div>'
    return f"""<div class="top">{brand()}<span class="pill">{s['tag']}</span></div>
<div style="position:absolute;left:72px;right:72px;top:180px">
 <div class="serif" style="font-size:92px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div>
 <div style="background:{MINT};border-radius:34px;padding:30px 34px;margin-top:40px">{rows}</div>
 <p style="font-size:34px;line-height:1.4;margin-top:34px;color:#3b4a46">{s.get('body','')}</p></div>
{foot(s)}"""

def t_bold(s):  # feed-native: bright colour, one big line, emoji
    bg=s.get('bg','#FFD84D'); fg=s.get('fg',INK)
    return f"""<body style="background:{bg};color:{fg}">
<div style="position:absolute;left:80px;right:80px;top:150px;font-size:40px;font-weight:700;opacity:.8">{s.get('kicker','')}</div>
<div style="position:absolute;left:80px;right:80px;top:250px;bottom:250px;display:flex;flex-direction:column;justify-content:center">
 <div style="font-size:{s.get('size',96)}px;font-weight:800;line-height:1.12;letter-spacing:-1px">{s['title']}</div>
 <div style="font-size:46px;line-height:1.35;margin-top:40px;font-weight:500">{s.get('body','')}</div></div>
<div style="position:absolute;right:80px;top:120px;font-size:150px;transform:rotate(12deg)">{s.get('emoji','')}</div>
<div class="foot" style="color:{fg}"><span style="background:{fg};color:{bg};font-weight:700;padding:18px 28px;border-radius:16px">{s.get('hook','')}</span>{sig(s) if s.get('sig') else '<span style="font-weight:700">@websitemaderight</span>'}</div></body>"""

def t_notes(s):  # feed-native: phone Notes app screenshot
    items="".join(f'<div style="display:flex;gap:22px;margin:22px 0"><span style="color:#E0A500;font-weight:700">{i+1}.</span><span>{t}</span></div>' for i,t in enumerate(s['items']))
    return f"""<body style="background:#FFFDF6">
<div style="position:absolute;top:0;left:0;right:0;height:120px;display:flex;align-items:center;justify-content:space-between;padding:0 64px;color:#E0A500;font-size:38px;font-weight:600"><span>‹ Notes</span><span>⋯</span></div>
<div style="position:absolute;left:80px;right:80px;top:170px">
 <div style="font-size:30px;color:#8a8576">{s.get('date','')}</div>
 <div style="font-size:{s.get('tsize',66)}px;font-weight:800;line-height:1.15;margin-top:16px">{s['title']}</div>
 <div style="font-size:{s.get('isize',44)}px;line-height:1.35;margin-top:34px">{items}</div>
 <div style="font-size:{s.get('bsize',40)}px;line-height:1.3;margin-top:{s.get('bgap',20)}px;color:#5c574b">{s.get('body','')}</div></div>
<div class="foot"><span class="wa" style="background:#E0A500">{CHAT_ICON}{s.get('hook','')}</span>{sig(s)}</div></body>"""

def t_fact(s):  # sourced fact, big number
    return f"""<body style="background:{NAVY};color:#fff">
<div class="top">{brand(True)}<span class="pill" style="background:rgba(255,255,255,.14);color:#fff">{s.get('tag','Did you know?')}</span></div>
<div style="position:absolute;left:72px;right:72px;top:300px">
 <div style="font-size:44px;font-weight:600;opacity:.85">{s.get('kicker','')}</div>
 <div class="serif" style="font-size:300px;color:#9FEBD0;line-height:.9;margin-top:20px">{s['big']}</div>
 <div class="serif" style="font-size:92px;margin-top:20px">{s['title']}</div>
 <p style="font-size:36px;line-height:1.45;margin-top:40px;opacity:.9">{s.get('body','')}</p>
 <p style="font-size:24px;margin-top:40px;opacity:.6">{s.get('source','')}</p></div>
<div class="foot" style="color:#fff"><span class="wa">{CHAT_ICON}{s.get('hook','')}</span>{sig(s,'<span style="opacity:.8">@websitemaderight</span>') if not s.get('sig') else sig(s)}</div></body>"""

def t_tip(s):  # carousel inner slide: number, one point, signature on every slide
    bg = s.get('bg', CREAM)
    return f"""<body style="background:{bg}">
<div class="top">{brand()}<span style="font-size:28px;color:#5c6b66;font-weight:600">{s.get('page','')}</span></div>
<div style="position:absolute;left:80px;right:80px;top:180px;bottom:190px;display:flex;flex-direction:column;justify-content:center">
 <div class="num" style="font-size:300px">{s.get('n','')}</div>
 <div class="serif" style="font-size:124px;margin-top:60px">{s['title']}</div>
 <p style="font-size:50px;line-height:1.4;margin-top:50px;color:#3b4a46">{s.get('body','')}</p>
</div>
{foot(s)}</body>"""

def t_shutter(s):  # feed-native: half-down shop shutter, late-night customer joke
    ribs = "".join(f'<div style="height:34px;border-bottom:4px solid #8f979b;background:linear-gradient(#c9cfd2,#aab2b6)"></div>' for _ in range(14))
    return f"""<body style="background:#1d2430;color:#fff">
<div style="position:absolute;top:0;left:0;right:0;height:520px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.5)">{ribs}
 <div style="position:absolute;bottom:0;left:0;right:0;height:46px;background:#6f777b"></div>
 <div style="position:absolute;bottom:8px;left:50%;width:120px;margin-left:-60px;height:26px;border-radius:6px;background:#3c4346"></div></div>
<div style="position:absolute;top:520px;left:0;right:0;height:120px;background:linear-gradient(rgba(255,214,120,.55),rgba(255,214,120,0))"></div>
<div style="position:absolute;left:80px;right:80px;top:600px">
 <div style="font-size:40px;font-weight:700;color:#FFD66E">{s.get('kicker','')}</div>
 <div style="font-size:86px;font-weight:800;line-height:1.15;margin-top:26px">{s['title']}</div>
 <div style="font-size:58px;font-weight:700;line-height:1.3;margin-top:60px;color:#9FEBD0">{s.get('punch','')}</div></div>
<div class="foot" style="color:#fff"><span style="background:#fff;color:#1d2430;font-weight:700;padding:16px 26px;border-radius:16px;font-size:26px">{s.get('hook','')}</span>{sig(s)}</div></body>"""

def t_receipt(s):  # feed-native: shop bill with a stamp punchline
    rows = "".join(f'<div style="display:flex;justify-content:space-between;padding:12px 0"><span>{a}</span><span style="{"font-family:DM Sans,Noto Sans Devanagari;font-weight:600" if not b.startswith("₹") else ""}">{b}</span></div>' for a, b in s['rows'])
    return f"""<body style="background:{s.get('bg','#FFB4A2')}">
<div style="position:absolute;left:80px;right:80px;top:90px;font-size:56px;font-weight:800;line-height:1.2">{s.get('kicker','')}</div>
<div style="position:absolute;left:140px;right:140px;top:270px;background:#fffdf7;padding:56px 60px 80px;font-family:'Courier New','Noto Sans Devanagari',monospace;font-size:34px;color:#222;transform:rotate(-2deg);box-shadow:0 30px 60px rgba(0,0,0,.18)">
 <div style="text-align:center;font-weight:700;font-size:40px">{s['shop']}</div>
 <div style="text-align:center;font-size:26px;margin-top:6px;color:#555">{s.get('sub','')}</div>
 <div style="border-top:3px dashed #999;margin:26px 0 10px"></div>{rows}
 <div style="border-top:3px dashed #999;margin:10px 0"></div>
 <div style="display:flex;justify-content:space-between;font-weight:700;font-size:40px;padding:10px 0"><span>TOTAL</span><span>{s['total']}</span></div>
 <div style="margin:40px auto 0;width:fit-content;border:6px solid #C0392B;color:#C0392B;font-family:'DM Sans','Noto Sans Devanagari';font-weight:800;font-size:58px;padding:10px 34px;border-radius:14px;transform:rotate(-7deg)">{s['stamp']}</div>
</div>
<div class="foot"><span style="background:{INK};color:#fff;font-weight:700;padding:16px 26px;border-radius:16px;font-size:26px">{s.get('hook','')}</span>{sig(s)}</div></body>"""

def t_roll(s):  # feed-native: phone camera roll of near-identical shots
    import random
    random.seed(7)
    tiles = ""
    for i in range(s.get('count', 28)):
        dx, dy = random.randint(-10, 10), random.randint(-10, 10)
        sc = random.choice([1.1, 1.2, 1.3, 1.4]); br = random.choice([.8, .88, .95, 1.0]); rot = random.choice([-4, -2, 0, 2, 4])
        sel = 'outline:8px solid #0A84FF;outline-offset:-8px;' if i == 0 else ''
        tiles += f'<div style="width:100%;height:212px;overflow:hidden;position:relative;{sel}"><img src="{s["img"]}" style="position:absolute;width:100%;height:100%;object-fit:cover;transform:translate({dx}px,{dy}px) scale({sc}) rotate({rot}deg);filter:brightness({br})">{"<div style=&quot;position:absolute;right:10px;bottom:10px;width:40px;height:40px;border-radius:50%;background:#0A84FF;color:#fff;font-size:26px;display:flex;align-items:center;justify-content:center;font-weight:700&quot;>✓</div>" if i==0 else ""}</div>'
    return f"""<body style="background:#fff">
<div style="position:absolute;top:0;left:0;right:0;height:300px;padding:70px 80px 0">
 <div style="font-size:30px;color:#8e8e93;font-weight:600">{s.get('kicker','')}</div>
 <div style="font-size:74px;font-weight:800;line-height:1.1;margin-top:14px">{s['title']}</div></div>
<div style="position:absolute;top:300px;left:0;right:0;height:660px;overflow:hidden;display:grid;grid-template-columns:repeat(5,1fr);grid-auto-rows:212px;gap:4px">{tiles}</div>
<div style="position:absolute;top:960px;left:0;right:0;height:120px;background:linear-gradient(rgba(255,255,255,0),#fff);margin-top:-120px"></div>
<div style="position:absolute;left:80px;right:80px;top:990px;font-size:72px;font-weight:800;line-height:1.15;color:#0A84FF">{s['punch']}</div>
<div class="foot"><span style="background:{INK};color:#fff;font-weight:700;padding:16px 26px;border-radius:16px;font-size:26px">{s.get('hook','')}</span>{sig(s)}</div></body>"""

def t_poll(s):  # feed-native: four options, comment a letter
    bg = s.get('bg', '#C9B8FF')
    opts = "".join(f'<div style="display:flex;gap:30px;align-items:center;background:#fff;border-radius:28px;padding:30px 36px;margin-bottom:24px;box-shadow:0 6px 0 rgba(16,35,31,.15)"><span style="flex:none;width:84px;height:84px;border-radius:50%;background:{INK};color:#fff;font-size:44px;font-weight:800;display:flex;align-items:center;justify-content:center">{"ABCD"[i]}</span><span style="font-size:42px;font-weight:600;line-height:1.25">{o}</span></div>' for i, o in enumerate(s['opts']))
    return f"""<body style="background:{bg}">
<div style="position:absolute;left:80px;right:80px;top:110px">
 <div style="font-size:40px;font-weight:700;opacity:.75">{s.get('kicker','')}</div>
 <div style="font-size:100px;font-weight:800;line-height:1.1;margin:16px 0 50px">{s['title']}</div>{opts}</div>
<div class="foot"><span style="background:{INK};color:#fff;font-weight:700;padding:16px 26px;border-radius:16px;font-size:26px">{s.get('hook','')}</span>{sig(s)}</div></body>"""

def t_listing(s):  # split: Google listing says open | shop door is closed
    ribs = "".join('<div style="height:30px;border-bottom:3px solid #8f979b;background:linear-gradient(#cfd5d8,#aab2b6)"></div>' for _ in range(13))
    pill = lambda t, c: f'<div style="display:inline-block;background:{c};color:#fff;font-weight:700;font-size:28px;padding:10px 22px;border-radius:40px;margin-bottom:22px">{t}</div>'
    left = f"""<div style="position:absolute;left:70px;top:120px;width:440px">{pill('On Google', '#1a73e8')}
 <div style="background:#fff;border-radius:34px;height:560px;box-shadow:0 20px 40px rgba(16,35,31,.14);padding:22px 24px;color:#202124;font-family:Arial,'Noto Sans Devanagari',sans-serif;overflow:hidden">
  <div style="border-radius:40px;padding:14px 22px;font-size:24px;color:#202124;box-shadow:0 1px 6px rgba(32,33,36,.28)">🔍&nbsp; boutique near me</div>
  <div style="font-size:30px;margin-top:22px">Places</div>
  <div style="height:120px;border-radius:18px;margin-top:14px;background:#d8f0e0;position:relative;overflow:hidden">
   <div style="position:absolute;left:-20px;right:-20px;top:54px;height:10px;background:#fff;transform:rotate(-8deg)"></div>
   <div style="position:absolute;left:160px;top:-20px;width:10px;height:180px;background:#fff;transform:rotate(14deg)"></div>
   <div style="position:absolute;left:206px;top:28px;width:40px;height:40px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#ea4335;border:4px solid #fff"></div></div>
  <div style="display:flex;gap:16px;margin-top:22px">
   <div style="flex:1;min-width:0">
    <div style="font-size:29px;font-weight:700">{s.get('biz','Your Business')}</div>
    <div style="font-size:22px;color:#4d5156;margin-top:8px">4.8 <span style="color:#fbbc04">★</span> (126) · {s.get('cat','Boutique')}</div>
    <div style="font-size:24px;margin-top:8px"><span style="color:#188038;font-weight:700">Open</span> <span style="color:#4d5156">· Closes 9 pm</span></div></div>
   <img src="img/thumb.jpg" style="width:120px;height:120px;border-radius:16px;object-fit:cover;flex:none"></div>
  <div style="display:flex;gap:10px;margin-top:22px">{''.join(f'<span style="border:2px solid #dadce0;border-radius:40px;padding:8px 16px;font-size:21px;color:#0b57d0;font-weight:600">{x}</span>' for x in ['Directions','Call','Website'])}</div>
 </div></div>"""
    right = f"""<div style="position:absolute;left:570px;top:120px;width:440px">{pill('At your shop', '#C0392B')}
 <div style="background:#3b2f2a;border-radius:34px;height:560px;overflow:hidden;position:relative;box-shadow:0 20px 40px rgba(16,35,31,.14)">
  <div style="height:96px;background:#006B54;color:#fff;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center;letter-spacing:1px">{s.get('board','YOUR BUSINESS')}</div>
  <div style="position:absolute;left:24px;right:24px;top:116px;bottom:0;overflow:hidden">{ribs}</div>
  <div style="position:absolute;left:50%;top:200px;width:2px;height:60px;background:#222;transform:translateX(-90px) rotate(-20deg);transform-origin:top"></div>
  <div style="position:absolute;left:50%;top:200px;width:2px;height:60px;background:#222;transform:translateX(90px) rotate(20deg);transform-origin:top"></div>
  <div style="position:absolute;left:50%;top:250px;transform:translateX(-50%) rotate(-3deg);background:#fffdf3;color:#C0392B;border:5px solid #C0392B;border-radius:14px;padding:16px 24px;text-align:center;width:300px;box-shadow:0 10px 20px rgba(0,0,0,.35)">
   <div style="font-size:40px;font-weight:800;line-height:1.1">Sorry,<br>we're closed</div><div style="font-size:30px;font-weight:700;margin-top:8px;color:#222">आज बंद है</div></div>
  <div style="position:absolute;left:50%;bottom:26px;transform:translateX(-50%);width:54px;height:60px;border-radius:10px;background:#c9a227;box-shadow:inset 0 -6px 0 rgba(0,0,0,.2)"></div>
 </div></div>"""
    return f"""<body style="background:{CREAM}">{left}{right}
<div style="position:absolute;left:0;right:0;top:830px;text-align:center;font-size:30px;font-weight:700;color:#5c6b66">{s.get('when','Same day. Same time.')}</div>
<div style="position:absolute;left:80px;right:80px;top:900px">
 <div class="serif" style="font-size:104px;line-height:1">{s['title']}</div>
 <div class="serif" style="font-size:104px;line-height:1;font-style:italic;color:{GREEN};margin-top:6px">{s.get('accent','')}</div></div>
{foot(s)}</body>"""

def t_howto(s):  # numbered steps, big and saveable
    rows = "".join(f'<div style="display:flex;gap:34px;align-items:flex-start;padding:24px 0;border-bottom:2px solid #dfe7e1"><div style="flex:none;width:84px;height:84px;border-radius:50%;background:{GREEN};color:#fff;font-size:44px;font-weight:700;display:flex;align-items:center;justify-content:center">{i+1}</div><div style="font-size:42px;line-height:1.3;padding-top:14px">{t}</div></div>' for i, t in enumerate(s['steps']))
    return f"""<div class="top">{brand()}<span class="pill">{s.get('tag','')}</span></div>
<div style="position:absolute;left:80px;right:80px;top:180px">
 <div class="serif" style="font-size:110px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div>
 <div style="margin-top:30px">{rows}</div>
 <p style="font-size:30px;line-height:1.4;color:#4b5b56;margin-top:30px">{s.get('note','')}</p>
 <p style="font-size:24px;color:#5c6b66;margin-top:14px">{s.get('source','')}</p></div>
{foot(s)}"""

T = dict(chat=t_chat, showcase=t_showcase, cover=t_cover, point=t_point, end=t_end, list=t_list, steps=t_steps, price=t_price, big=t_big, grid=t_grid, bold=t_bold, notes=t_notes, fact=t_fact, tip=t_tip, shutter=t_shutter, receipt=t_receipt, roll=t_roll, poll=t_poll, listing=t_listing, howto=t_howto)

def t_sleep(s):  # photo: owner asleep, phone lock screen filling with orders
    def n(t,b,ago,o=1):
        return f'<div style="background:rgba(245,245,247,.86);border-radius:26px;padding:20px 22px;margin-bottom:14px;display:flex;gap:16px;opacity:{o};color:#111"><div style="width:52px;height:52px;border-radius:13px;background:{GREEN};flex:none;display:flex;align-items:center;justify-content:center"><span style="font-size:30px">🛍️</span></div><div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:21px;color:#555"><b style="color:#333">YOUR WEBSITE</b><span>{ago}</span></div><div style="font-size:26px;font-weight:700;margin-top:4px">{t}</div><div style="font-size:24px;margin-top:2px">{b}</div></div></div>'
    ns="".join(n(*x) for x in s['notes'])
    return f"""<body style="background:#0b1220;color:#fff">
<img src="img/sleep.jpg" style="position:absolute;left:-40px;top:0;height:1350px;filter:brightness(.6) saturate(.8)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,18,40,.55),rgba(10,18,40,.15) 40%,rgba(8,12,24,.92) 78%)"></div>
<div style="position:absolute;right:60px;top:70px;width:520px;height:700px;border:12px solid #15171c;border-radius:64px;background:linear-gradient(160deg,#1b2a4a,#0d1426);box-shadow:0 0 120px 30px rgba(140,180,255,.35);overflow:hidden;transform:rotate(4deg)">
 <div style="text-align:center;margin-top:46px;font-size:26px;opacity:.85">{s.get('date','')}</div>
 <div style="text-align:center;font-size:120px;font-weight:600;line-height:1;margin-top:4px">{s['time']}</div>
 <div style="padding:34px 22px 0">{ns}</div></div>
<div style="position:absolute;left:72px;right:72px;top:860px">
 <div class="serif" style="font-size:118px">{s['title']}</div>
 <p style="font-size:36px;line-height:1.35;margin-top:22px;color:#dfe7f5">{s.get('body','')}</p></div>
<div class="foot" style="color:#fff"><span class="swipe" style="font-size:30px;color:#9FEBD0">{s.get('swipe','')}</span>{sig(s)}</div></body>"""

T['sleep']=t_sleep

def t_wa(s):  # feed-native: WhatsApp-style chat; text, link-card or photo-row messages
    rows=""
    for m in s['msgs']:
        side,text,tm=m[0],m[1],m[2]
        tick='<span style="color:#53bdeb;margin-left:8px">✓✓</span>' if side=='out' else ''
        col="#D9FDD3" if side=="out" else "#fff"
        if isinstance(text,list):
            for im,pr,tm2 in text:
                rows+=f'<div style="display:flex;justify-content:flex-end;margin:0 0 {s.get("gap",22)}px"><div style="background:{col};border-radius:18px 4px 18px 18px;padding:8px;box-shadow:0 2px 2px rgba(0,0,0,.12)"><img src="{im}" style="width:{s.get("pwid",190)}px;height:{s.get("phei",200)}px;object-fit:cover;object-position:top;border-radius:12px;display:block"><div style="display:flex;justify-content:space-between;align-items:baseline;padding:6px 6px 0"><b style="font-size:30px">{pr}</b><span style="font-size:19px;color:#667781">{tm2}{tick}</span></div></div></div>'
            continue
        else:
            card=f'<div style="background:#c9efc2;border-radius:14px;overflow:hidden;margin-bottom:12px;display:flex"><img src="{shot(s["shot"])}" style="width:150px;height:150px;object-fit:cover;object-position:8% 52%"><div style="padding:16px 20px"><div style="font-size:28px;font-weight:700;line-height:1.2">{s["ltitle"]}</div><div style="font-size:23px;color:#4d5d57;margin-top:6px">{s["ldesc"]}</div><div style="font-size:22px;color:#6b7b75;margin-top:6px">{s["ldom"]}</div></div></div><div style="color:#027eb5;font-size:32px;margin-bottom:6px">{s["lurl"]}</div>' if len(m)>3 else ''
            bub=f'<div style="background:{col};border-radius:{"22px 4px 22px 22px" if side=="out" else "4px 22px 22px 22px"};padding:14px 20px 10px;font-size:36px;line-height:1.3;max-width:800px;box-shadow:0 2px 2px rgba(0,0,0,.12)">{card}{text}<span style="font-size:21px;color:#667781;margin-left:18px">{tm}{tick}</span></div>'
        rows+=f'<div style="display:flex;justify-content:{"flex-end" if side=="out" else "flex-start"};margin:0 0 {s.get("gap",22)}px">{bub}</div>'
    return f"""<body style="background:#ECE5DD">
<div style="position:absolute;top:0;left:0;right:0;height:130px;background:#075E54;color:#fff;display:flex;align-items:center;padding:0 60px;gap:24px">
 <span style="font-size:44px">←</span><div style="width:84px;height:84px;border-radius:50%;background:#cfd8dc;display:flex;align-items:center;justify-content:center;font-size:46px">🙂</div>
 <div><div style="font-size:36px;font-weight:700">{s.get('contact','Customer')}</div><div style="font-size:24px;opacity:.85">online</div></div></div>
<div style="position:absolute;top:156px;left:60px;right:60px">{rows}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:{s.get('ph',400)}px;background:{CREAM};box-shadow:0 -10px 30px rgba(0,0,0,.12)">
 <div style="position:absolute;left:72px;right:72px;top:{s.get('tt',44)}px"><div class="serif" style="font-size:{s.get('tsize',104)}px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div></div>
 {foot(s)}</div></body>"""

def t_bio(s):  # generic social profile with the website link in the bio, tapped
    tiles="".join(f'<img src="img/na{i}.jpg" style="width:100%;aspect-ratio:1;object-fit:cover;object-position:top;display:block">' for i in (1,2,3))
    return f"""<div class="top">{brand()}<span class="pill">{s.get('tag','')}</span></div>
<div style="position:absolute;left:72px;right:72px;top:180px"><div class="serif" style="font-size:100px">{s['title']} <i style="color:{GREEN}">{s.get('accent','')}</i></div></div>
<div style="position:absolute;left:110px;right:110px;top:{s.get('ct',440)}px;background:#fff;border-radius:40px;box-shadow:0 30px 60px rgba(16,35,31,.16);padding:40px 44px 0;overflow:hidden;height:660px">
 <div style="display:flex;align-items:center;gap:36px"><div style="width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,#f6c66a,#d9567b);padding:6px;flex:none"><img src="img/na1.jpg" style="width:100%;height:100%;border-radius:50%;object-fit:cover;object-position:top;border:5px solid #fff"></div>
  <div style="display:flex;gap:44px;font-size:26px;text-align:center;color:#444"><div><b style="font-size:36px;color:#111;display:block">248</b>posts</div><div><b style="font-size:36px;color:#111;display:block">5.2K</b>followers</div><div><b style="font-size:36px;color:#111;display:block">310</b>following</div></div></div>
 <div style="font-size:31px;font-weight:700;margin-top:20px">{s['name']}</div>
 <div style="font-size:26px;color:#737373">{s.get('cat','Clothing (Brand)')}</div>
 <div style="font-size:28px;color:#111;line-height:1.35">{s['bio']}</div>
 <div style="display:flex;align-items:center;gap:10px;margin-top:4px;font-size:29px;font-weight:600;color:#00376b"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#00376b" stroke-width="2.4" stroke-linecap="round"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1.5 1.5"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1.5-1.5"/></svg>{s['link']}<span style="font-size:48px;margin-left:14px">👈</span></div>
 <div style="display:flex;gap:12px;margin-top:18px;font-size:27px;font-weight:700;text-align:center"><div style="flex:1;background:#0095F6;color:#fff;border-radius:14px;padding:14px 0">Follow</div><div style="flex:1;background:#EFEFEF;border-radius:14px;padding:14px 0">Message</div><div style="flex:1;background:#EFEFEF;border-radius:14px;padding:14px 0">Contact</div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:22px -44px 0">{tiles}</div></div>
{foot(s)}"""
T['bio']=t_bio
T['wa']=t_wa

def t_team(s):  # feed-native: "meet the team" where every role is the owner
    cards="".join(f'<div style="background:#fff;border-radius:28px;padding:26px 10px 24px;text-align:center;box-shadow:0 8px 0 rgba(16,35,31,.12)"><div style="width:120px;height:120px;border-radius:50%;background:#FFE9A8;margin:0 auto;font-size:76px;line-height:120px">{f}</div><div style="font-size:30px;font-weight:800;margin-top:16px">{r}</div><div style="font-size:27px;color:#5c6b66;margin-top:4px">{s.get("name","You")}</div></div>' for f,r in s['roles'])
    return f"""<body style="background:{s.get('bg','#FFD84D')}">
<div style="position:absolute;left:72px;right:72px;top:90px">
 <div style="font-size:36px;font-weight:700;opacity:.75">{s.get('kicker','')}</div>
 <div style="font-size:112px;font-weight:800;letter-spacing:-2px;line-height:1.05;margin-top:8px">{s['title']}</div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:44px">{cards}</div>
 <div style="font-size:{s.get('psize',60)}px;font-weight:800;line-height:1.2;margin-top:50px">{s['punch']}</div></div>
<div class="foot"><span style="background:{INK};color:#fff;font-weight:700;padding:18px 28px;border-radius:16px">{s.get('hook','')}</span>{sig(s)}</div></body>"""
T['team']=t_team

def render(slide, path_jpg):
    inner = T[slide['t']](slide)
    body = inner if inner.lstrip().startswith("<body") else f"<body>{inner}</body>"
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head>{body}</html>"
    hp = os.path.join(ROOT, "_render.html")
    open(hp, "w").write(html)
    png = os.path.join(BUILD, "tmp.png")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1080,1350", "--virtual-time-budget=3000",
                    f"--screenshot={png}", "file://" + hp], check=True, capture_output=True)
    Image.open(png).convert("RGB").crop((0, 0, 1080, 1350)).save(path_jpg, "JPEG", quality=92)

if __name__ == "__main__":
    posts = json.load(open(sys.argv[1]))
    only = set(sys.argv[2:])
    for p in posts:
        if only and p['id'] not in only: continue
        p['images'] = []
        for i, s in enumerate(p['slides']):
            fn = f"{p['id']}-{i+1}.jpg"
            render(s, os.path.join(OUT, fn)); p['images'].append(fn)
        print("rendered", p['id'], len(p['slides']))
    if not only:
        json.dump(posts, open(os.path.join(OUT, "queue.json"), "w"), indent=1, ensure_ascii=False)
