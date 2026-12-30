# All sound is made here: shutter, street night, phone buzzes and a small tune of our own.
import numpy as np,wave
SR=44100;DUR=8.9;N=int(SR*DUR);r=np.random.default_rng(7);o=np.zeros((N,2));T=lambda d:np.arange(int(SR*d))/SR;hz=lambda n:440*2**((n-69)/12)
def add(s,t,g=1,pan=0):
    i=int(t*SR);s=s[:max(0,N-i)];o[i:i+len(s),0]+=s*g*(1-max(0,pan));o[i:i+len(s),1]+=s*g*(1+min(0,pan))
def flt(x,lo=None,hi=None):
    f=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/SR)
    if hi:f=f/(1+(w/hi)**4)**.5
    if lo:f=f*(1-1/(1+(w/lo)**4)**.5)
    return np.fft.irfft(f,len(x))
# shutter: slats rattling faster as it falls, then the slam
t=0.0
while t<.98:
    d=T(.05);add(flt(r.standard_normal(len(d))*np.exp(-d*90),700,5200),t,.32+.3*t,r.uniform(-.4,.4));add(np.sin(2*np.pi*r.uniform(300,520)*d)*np.exp(-d*80),t,.12);t+=.055-.028*t
d=T(1.0);add(flt(r.standard_normal(len(d)),200,2600)*np.minimum(1,d*2),0,.12)
d=T(.9);add(np.sin(2*np.pi*np.cumsum(46+90*np.exp(-d*35))/SR)*np.exp(-d*9),1,.85);add(flt(r.standard_normal(len(d))*np.exp(-d*16),250,4200),1,.6)
for f in(212,347,531,818):add(np.sin(2*np.pi*f*d)*np.exp(-d*8),1,.07)
# quiet night: faint air and crickets
d=T(DUR);add(flt(r.standard_normal(N),60,500)*np.clip((d-1.1)*2,0,1)*np.clip((6.7-d)*2,0,1),0,.035)
for k in np.arange(1.35,6.2,.62):
    c=T(.22);add(np.sin(2*np.pi*4300*c)*(np.sin(2*np.pi*27*c)>0)*np.sin(np.pi*c/.22),k,.016,.6)
def buzz():
    d=T(.34);return flt(np.sign(np.sin(2*np.pi*158*d)),90,900)*np.clip(d/.01,0,1)*np.clip((.34-d)/.03,0,1)
def ting(n):
    d=T(.9);return sum(a*np.sin(2*np.pi*hz(n)*k*d)*np.exp(-d*e) for k,a,e in((1,1,6),(2.01,.4,9),(4.1,.12,18)))*np.clip(d/.003,0,1)
for t,n in((2.0,79),(3.5,79),(4.6,79)):add(buzz(),t,.17);add(ting(n),t+.02,.17);add(ting(n+5),t+.12,.15)
# tune: soft plucked notes that start with the phone and settle on the end card
def pl(n,l=1.6):
    d=T(l);f=hz(n);return (np.sin(2*np.pi*f*d+1.1*np.exp(-d*6)*np.sin(4*np.pi*f*d)))*np.exp(-d*2.6)*np.clip(d/.004,0,1)*np.clip((l-d)/.1,0,1)
for i,(t,n) in enumerate([(2.4,57),(2.4,64),(2.8,69),(3.2,72),(3.6,71),(4.0,53),(4.0,60),(4.4,69),(4.8,72),(5.2,76),(5.6,55),(5.6,62),(6.0,71),(6.3,74)]):add(pl(n),t,.15,(-.25,.25)[i%2])
for i,n in enumerate((36,48,55,64,67,72,76)):add(pl(n,2.3),6.6+i*.06,.19,(-.3,.3)[i%2])
dd=np.arange(N)/SR;o*=np.clip((DUR-dd)/.35,0,1)[:,None]
o=np.tanh(o*1.25);o*=.86/np.abs(o).max()
w=wave.open('s.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
