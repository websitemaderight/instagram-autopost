# Quiet track for Reel 7 (soft pad, keys, light beat at 100 bpm, written in code) with small effects, mixed under the voice. It resolves on the end card.
import numpy as np, wave, subprocess
from tm import V, DUR, GAPS, CUT
SR=44100; N=int(SR*DUR); rng=np.random.default_rng(7); mus=np.zeros((N,2)); fx=np.zeros((N,2))
def add(b,s,t,g=1,pan=0):
    i=int(t*SR); s=s[:max(0,N-i)]; b[i:i+len(s),0]+=s*g*(1-max(0,pan)); b[i:i+len(s),1]+=s*g*(1+min(0,pan))
def flt(x,lo=None,hi=None):
    f=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR)
    if hi: f=f/(1+(w/hi)**4)**.5
    if lo: f=f*(1-1/(1+(w/lo)**4)**.5)
    return np.fft.irfft(f,len(x))
T=lambda d:np.arange(int(SR*d))/SR; m=lambda n:440*2**((n-69)/12)
def pad(ns,d): t=T(d); x=sum(2*((t*m(n+q)+rng.random())%1)-1 for n in ns for q in(-.06,.06)); return flt(x/len(ns)/2,hi=750)*np.clip(t/.2,0,1)*np.clip((d-t)/.4,0,1)
def key(n,d=1.4): t=T(d); f=m(n); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)*np.exp(-t*8))*np.exp(-t*3.4)*np.clip(t/.005,0,1)*np.clip((d-t)/.08,0,1)
def kick(): t=T(.32); return np.sin(2*np.pi*np.cumsum(50*(1+2*np.exp(-t*42)))/SR)*np.exp(-t*11)
def shk(): t=T(.07); return flt(rng.standard_normal(len(t))*np.exp(-t*70),5500)
def pop(f=520): t=T(.12); return np.sin(2*np.pi*np.cumsum(f*(1+.8*np.clip(t/.05,0,1)))/SR)*np.exp(-t*38)*np.clip(t/.002,0,1)
def whoosh(d=.45): n=int(SR*d); e=np.linspace(0,1,n); return flt(rng.standard_normal(n)*np.sin(np.pi*e**1.6)**2,500,4500)
END=V(40.37)-.15; OPEN=V(4.78); B=.6; BAR=4*B
MIN=[(45,[57,60,64]),(41,[57,60,65])]; MAJ=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
def bar(t,r,c,beat,L=BAR):
    add(mus,pad(c,L+.3),t,.32); b=T(L*.95); add(mus,np.sin(2*np.pi*m(r-12)*b)*np.clip(b/.02,0,1)*np.exp(-b*.5),t,.22)
    j=0
    while j*B/2<L-.05:
        add(mus,key(c[[0,1,2,1,0,2,1,2][j%8]]+12),t+j*B/2,.09,(-.3,.3)[j%2])
        if beat and j%2==0: add(mus,kick(),t+j*B/2,.3 if j%4==0 else .18); add(mus,shk(),t+j*B/2+B/2,.06,.2)
        j+=1
bar(0,*MIN[0],False,OPEN/2); bar(OPEN/2,*MIN[1],False,OPEN/2)
nb=round((END-OPEN)/BAR); BAR2=(END-OPEN)/nb; B=BAR2/4                       # whole bars, so the last chord lands on the end card
for k in range(nb): bar(OPEN+k*BAR2,*(MAJ[k%4] if k<nb-2 else MAJ[(3,1)[k-nb+2]]),True,BAR2)
rest=DUR-END; add(mus,pad([60,64,67,72],rest),END,.5); b=T(rest); add(mus,np.sin(2*np.pi*m(36)*b)*np.exp(-b*.7)*np.clip(b/.02,0,1),END,.3)
for i,n in enumerate([72,76,79,84]): add(mus,key(n,2.5),END+i*.11,.16)
for t in(OPEN,V(17.07)-.1,V(18.3)+.3,V(19.1)+.3,V(19.9)+.2,V(21.5)): add(fx,whoosh(),t-.2,.5)
for t,f in((V(9.9),520),(V(12.2),620),(V(31.7),620),(V(34.41),480),(V(36.2),560),(V(39.0),620)): add(fx,pop(f),t,.5)
raw=subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-af','highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(float); p=[int(CUT*SR)]; parts=[]
for g,l in GAPS: parts+= [v[p[-1]:int(g*SR)],np.zeros(int(l*SR))]; p.append(int(g*SR))
v=np.concatenate(parts+[v[p[-1]:]]); vo=np.zeros(N); vo[:min(N,len(v))]=v[:N]; vo/=np.abs(vo).max()
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same'); duck=1-.45*np.clip(np.convolve(np.clip(e/.05,0,1),np.ones(8820)/8820,'same'),0,1)
mus/=np.abs(mus).max(); fx/=np.abs(fx).max(); o=np.tanh(vo*1.5)[:,None]*.8+mus*.24*duck[:,None]+fx*.13
o/=np.abs(o).max()/.84; f=int(SR*.8); o[-f:]*=np.linspace(1,0,f)[:,None]
w=wave.open('mix.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
