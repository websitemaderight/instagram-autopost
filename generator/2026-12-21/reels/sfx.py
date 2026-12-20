import json, numpy as np, wave
SR=44100
def tone(f,d,a=.3,dec=30):
    t=np.arange(int(SR*d))/SR; return a*np.sin(2*np.pi*f*t)*np.exp(-dec*t)
def mix(*s):
    n=max(len(x) for x in s); o=np.zeros(n)
    for x in s: o[:len(x)]+=x
    return o
def whoosh(d=.5,a=.12):
    n=int(SR*d); x=np.random.randn(n); env=np.sin(np.linspace(0,np.pi,n))**2
    return a*np.convolve(x,np.ones(40)/40,'same')*env
cfgs={c['id']:c for c in json.load(open('reels.json'))}
for m in json.load(open('meta.json')):
    out=np.zeros(int(SR*(m['dur']+0.5)))
    def add(sig,t):
        i=int(t*SR); k=min(len(sig),len(out)-i); out[i:i+k]+=sig[:k]
    for msg in [x for x in m['msgs'] if x[1]!='draft']:
        o=(m['mode']=='chat' and msg[1]=='out')
        add(mix(tone(1320 if o else 880,.18),tone(1760 if o else 1175,.12,.15)),msg[0])
    tl=cfgs[m['id']].get('typ_lead',0)
    if tl>1:
        for msg in m['msgs']:
            for k in np.arange(msg[0]-tl+0.1,msg[0]-0.15,0.13): add(tone(2200+300*np.random.rand(),.03,.05,120),k+0.03*np.random.rand())
    if cfgs[m['id']].get('kind')!='funny': add(whoosh(),cfgs[m['id']]['hook_end']-0.2)
    t4=m['dur']-3.6; add(whoosh(.6,.1),t4-0.4); add(mix(tone(660,.5,.25,8),tone(990,.5,.15,8)),t4)
    out=np.clip(out,-1,1); w=wave.open(f"{m['id']}.wav",'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print(m['id'])
