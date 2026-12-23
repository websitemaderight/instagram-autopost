# Our own quiet bed for Reel 6: slow warm pads and a few soft keys under the voice. Every sound is synthesised here.
import numpy as np, wave
SR=44100; DUR=38.5; N=int(SR*DUR); rng=np.random.default_rng(6); wet=np.zeros((N,2)); keys=np.zeros((N,2))
def add(b,s,t,g=1,pan=0):
    i=int(t*SR); s=s[:max(0,N-i)]; b[i:i+len(s),0]+=s*g*(1-max(0,pan)); b[i:i+len(s),1]+=s*g*(1+min(0,pan))
def flt(x,lo=None,hi=None):
    f=np.fft.rfft(x); w=np.fft.rfftfreq(len(x),1/SR)
    if hi: f=f/(1+(w/hi)**4)**.5
    if lo: f=f*(1-1/(1+(w/lo)**4)**.5)
    return np.fft.irfft(f,len(x))
T=lambda d: np.arange(int(SR*d))/SR
m=lambda n:440*2**((n-69)/12)
def pad(ns,d,a,r,fc):
    t=T(d); x=sum(2*((t*m(n+q)+rng.random())%1)-1 for n in ns for q in(-.07,0,.06)); return flt(x/len(ns)/3,hi=fc)*np.clip(t/a,0,1)**1.4*np.clip((d-t)/r,0,1)**1.4
def key(n,d=2.4,b=1.):
    t=T(d); f=m(n); return np.sin(2*np.pi*f*t+1.2*b*np.exp(-t*5)*np.sin(2*np.pi*f*t)+.2*np.exp(-t*18)*np.sin(2*np.pi*7*f*t))*np.exp(-t*1.9)*np.clip(t/.006,0,1)*np.clip((d-t)/.1,0,1)
def bass(n,d): t=T(d); f=m(n); return np.sin(2*np.pi*f*t)*np.clip(t/.25,0,1)*np.clip((d-t)/.6,0,1)
CH=[(38,[57,62,66,69]),(35,[54,59,62,66]),(31,[55,59,62,66]),(33,[57,61,64,67])]   # D  Bm  Gmaj7  A7, four seconds each
BAR=4.0
for b in range(10):
    t=.2+BAR*b; r,c=CH[b%4] if b<9 else CH[0]; last=b==9
    add(wet,pad(c,BAR+1.4 if not last else 3.0,1.3,1.6,900),t,.5)
    add(keys,bass(r,BAR if not last else 2.6),t,.22)
    if not last:
        for dt,j,g in((.0,0,1),(1.0,2,.8),(2.0,1,.7),(2.5,3,.75),(3.25,2,.6)): add(keys,key(c[j]+12*(j<2),b=.7),t+dt,.07*g,(-.3,.3,-.15,.2)[j])
    else:
        for j,q in enumerate(c): add(keys,key(q+12*(j<2),3.0,.7),t+.05*j,.07,(-.3,.3,-.15,.2)[j])
L=int(SR*1.8); ir=np.stack([flt(rng.standard_normal(L)*np.exp(-np.arange(L)/SR*3.6),200,4200) for _ in'LR'],1); ir/=np.sqrt((ir**2).sum(0)); Z=1<<21
rev=np.fft.irfft(np.fft.rfft(wet*.6+keys,Z,axis=0)*np.fft.rfft(ir,Z,axis=0),Z,axis=0)[:N]
o=wet+keys+.5*rev; o=np.tanh(o/np.abs(o).max()*1.3)*.8; k=int(SR*1.6); o[-k:]*=np.linspace(1,0,k)[:,None]**1.4; k=int(SR*.5); o[:k]*=np.linspace(0,1,k)[:,None]
w=wave.open('music.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
