# Sound for each short: effects and small tunes, all made here.
import numpy as np,wave,sys
SR=44100;ID=sys.argv[1];DUR,END={'s31':(11.6,9.2),'sun':(10.8,8.4),'car':(11.6,9.2),'call':(9.9,7.5),'face':(15.4,13),'boss':(9.9,7.5),'disc':(12.7,10.3),'hard':(8.8,6.4),'pile':(12.8,10.4),'dance':(10,7.6),'team':(9.8,7.4),'emoji':(9.2,6.8)}[ID];CARD=END;END+=1.2 # the music carries on under the end card
N=int(SR*DUR);r=np.random.default_rng(3);o=np.zeros((N,2));T=lambda d:np.arange(int(SR*d))/SR;hz=lambda n:440*2**((n-69)/12)
def add(s,t,g=1,pan=0):
    i=int(t*SR);s=s[:max(0,N-i)];o[i:i+len(s),0]+=s*g*(1-max(0,pan));o[i:i+len(s),1]+=s*g*(1+min(0,pan))
def flt(x,lo=None,hi=None):
    f=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/SR)
    if hi:f=f/(1+(w/hi)**4)**.5
    if lo:f=f*(1-1/(1+(w/lo)**4)**.5)
    return np.fft.irfft(f,len(x))
noi=lambda d:r.standard_normal(len(d))
def ting(n,k=5):
    d=T(1.3);return sum(a*np.sin(2*np.pi*hz(n)*m*d)*np.exp(-d*e*k/6) for m,a,e in((1,1,6),(2.01,.4,9),(4.1,.12,18)))*np.clip(d/.003,0,1)
def pl(n,l=1.4,b=2.8):
    d=T(l);f=hz(n);return np.sin(2*np.pi*f*d+1.2*np.exp(-d*7)*np.sin(4*np.pi*f*d))*np.exp(-d*b)*np.clip(d/.004,0,1)*np.clip((l-d)/.1,0,1)
def bass(n,l=.45):
    d=T(l);f=hz(n);return (np.sin(2*np.pi*f*d)+.35*np.sin(4*np.pi*f*d))*np.exp(-d*5)*np.clip(d/.005,0,1)*np.clip((l-d)/.05,0,1)
def kick():
    d=T(.3);return np.sin(2*np.pi*np.cumsum(50+95*np.exp(-d*38))/SR)*np.exp(-d*13)
def shk():
    d=T(.07);return flt(noi(d),5000,12000)*np.exp(-d*55)
def clap():
    d=T(.18);return flt(noi(d),900,4200)*np.exp(-d*28)
def pop(n=74):
    d=T(.12);return np.sin(2*np.pi*np.cumsum(hz(n)*(1+.7*np.exp(-d*45)))/SR)*np.exp(-d*32)
def jing(t,g=.12):
    for i in range(7):add(ting(97+r.integers(0,14),16),t+i*.045+r.uniform(0,.02),g*r.uniform(.4,1),r.uniform(-.5,.5))
def groove(bpm,ch,a,b,ar=(0,1,2,1),g=.13,drum=1,oct=12):
    q=60/bpm;t=a;i=0
    while t<b-.05:
        c=ch[(i//8)%len(ch)]
        if drum:
            if i%4==0:add(kick(),t,.5*drum)
            if i%8==4:add(clap(),t,.2*drum)
            add(shk(),t,.07*drum*(1 if i%2 else .6),.3)
        if i%4 in(0,3):add(bass(c[0]-12),t,.32)
        add(pl(c[ar[i%len(ar)]]+oct),t,g,(-.3,.3)[i%2]);t+=q/2;i+=1
def end(c,t):
    for i,n in enumerate(c):add(pl(n,2.3,2),t+i*.06,.18,(-.3,.3)[i%2])
if ID=='s31':
    groove(100,[(57,60,64),(53,57,60),(48,52,55),(55,59,62)],0,5.5,g=.12,drum=.6)
    add(pop(72),0,.4);add(pop(76),.6,.35)
    for a,b,n in((1.7,2.1,76),(2.75,3.15,77),(3.8,4.2,79)):add(pop(67),a,.3);add(ting(n),b,.22)
    add(pop(67),4.85,.35);d=T(.7);add(flt(noi(d),300,4000)*(d/.7)**2,5,.16)
    add(kick(),5.7,1.1);[add(ting(n,3),5.7+i*.02,.22) for i,n in enumerate((72,79,84))]
    d=T(.6);add(flt(noi(d),900,7000)*np.sin(np.pi*d/.6)**2*(.7+.3*np.sin(2*np.pi*23*d)),6.72,.4)
    add(ting(88,3),7.32,.4);add(ting(100,5),7.32,.15);add(pop(79),7.95,.45)
    groove(100,[(48,52,55),(53,57,60),(55,59,62)],7.35,END,g=.14);end((48,55,60,64,67,72),END)
if ID=='car':
    # grumpy march, a pause on the driver's line, then the happy tune
    for i in range(6):add(bass((33,33,36,35,33,32)[i],.4),i*.45,.7);add(pl((57,57,60,59,57,56)[i],.5,6),i*.45,.16);i%2 or add(kick(),i*.45,.6)
    add(pop(70),2.9,.5);add(ting(88,8),2.98,.12)
    for i in range(3):add(shk(),3.9+i*.5,.12)
    add(ting(93,3),5.5,.22);add(pop(80),5.5,.5);jing(5.5,.16)
    groove(118,[(60,64,67),(65,69,72),(67,71,74),(60,64,67)],5.5,END,g=.15,drum=.8);add(pop(84),6.7,.4);end((48,60,64,67,72,76),END)
if ID=='sun':
    groove(84,[(55,59,62),(52,55,59),(48,52,55),(50,54,57)],0,4.9,ar=(0,2,1,2),g=.15,drum=.35)
    add(ting(100,14),.05,.15,.3);add(ting(95,12),.12,.12,.3);jing(2.1,.2);jing(2.45,.13)
    # the tune falls back to single notes for the last line
    for i,(t,n) in enumerate(((5.25,67),(5.95,71),(6.65,74),(7.35,72),(8.05,71),(8.75,67))):add(pl(n,2.4,1.5),t,.22,(-.2,.2)[i%2]);i%2 or add(bass(n-24,1),t,.25)
    end((43,55,59,62,67,71),END)
if ID=='call':
    for i,n in enumerate((60,64,67,71,67,64,57,60)):add(pl(n,1.8,1.8),i*.25,.17,(-.3,.3)[i%2])
    for t in(.5,1.4):
        d=T(.3);add(flt(np.sign(np.sin(2*np.pi*150*d)),90,800)*np.clip(d/.01,0,1)*np.clip((.3-d)/.03,0,1),t,.1)
    add(pop(66),1.8,.4)
    for k in range(5):
        t=2.2+k*1.1
        for i,n in enumerate((76,79,83,88,83,79)):add(ting(n,9),t+i*.1,.2 if k!=3 else .1)
        d=T(.6);add(flt(np.sign(np.sin(2*np.pi*150*d)),90,800)*np.clip(d/.01,0,1)*np.clip((.6-d)/.03,0,1),t,.1)
    for i in range(9):add(pop(74+i),3.1+.2*i,.28)
    add(kick(),5.3,1.1);[add(ting(n,3),5.3+i*.02,.25) for i,n in enumerate((71,76,83))]
    groove(109.09,[(52,55,59),(48,52,55)],2.2,END,g=.07,drum=.9);end((40,52,55,59,64,67),END)
if ID=='face':
    # sweet tune for the sweet one, low sulky tune for the grumpy one; the parts swap on day two
    def sweet(a,b):
        groove(126,[(60,64,67),(65,69,72),(67,71,74),(60,64,67)],a,b,ar=(0,2,1,2),g=.12,drum=.7,oct=12)
        for k,n in enumerate((84,88,91,88)):add(ting(n,8),a+k*.476,.1)
    def sulk(a,b):
        t=a;i=0
        while t<b-.1:
            n=(38,37,36,35)[i%4];add(bass(n,.6),t,.7);add(kick(),t,.5);d=T(.4);add(flt(np.sign(np.sin(2*np.pi*hz(n+12)*d)),80,900)*np.exp(-d*6)*np.clip(d/.01,0,1),t,.13);t+=.6;i+=1
    def cut(t):d=T(.22);add(flt(noi(d),500,5000)*np.sin(np.pi*d/.22)**2,t-.11,.25)
    def talk(t,n,base,g=.17,up=1):
        for k in range(n):d=T(.085);f=hz(base+[0,3,1,4,2,5][k%6]*up);add(flt(np.sign(np.sin(2*np.pi*f*d))*.6+np.sin(2*np.pi*f*d),200,2200)*np.sin(np.pi*d/.085),t+k*.115,g)
    add(pop(67),0,.4);add(pop(74),.1,.3);sweet(0,3.4);cut(1.35);talk(1.6,8,69);cut(3.5);sulk(3.55,6.4);talk(3.78,4,45,.24,-1);talk(5.08,6,47,.3,-1);add(kick(),5.05,.9)
    cut(6.5);[add(ting(n,4),6.55+k*.11,.2) for k,n in enumerate((72,76,79,84))];add(pop(70),7.05,.45);add(kick(),7.05,.6);cut(8.4)
    sweet(8.55,10.6);talk(8.85,9,72);cut(10.7)
    add(kick(),10.75,1.3);add(bass(31,1),10.75,.8);sulk(11.2,CARD-.1);talk(11.55,8,43,.26,-1)
    sweet(CARD,END);end((48,55,60,64,67,72),END)
if ID=='boss':
    groove(120,[(50,53,57),(46,50,53),(53,57,60),(48,52,55)],0,3.95,g=.09,drum=.9)
    for i in range(10):add(pop(67+[0,2,4,7,9,12,14,16,19,21][i]),.6+i*.28,.4,(-.3,.3)[i%2])
    d=T(.45);add(flt(noi(d),300,2500)*np.exp(-d*7),3.95,.5);add(pop(72),4.35,.45);add(pop(76),4.5,.3)
    d=T(.65);add(flt(noi(d),400,2500)*np.sin(np.pi*d/.65)**2,5.05,.3)
    for t in(5.7,5.88):add(ting(88,4),t,.3)
    add(kick(),5.7,.8);groove(120,[(46,50,53),(53,57,60)],6.2,END,g=.11,drum=.7);end((41,53,57,60,65,69),END)
def sq(n,l=.09):
    d=T(l);return flt(np.sign(np.sin(2*np.pi*hz(n)*d)),100,6000)*np.exp(-d*14)*np.clip((l-d)/.01,0,1)
def swish(l=.16):
    d=T(l);return flt(noi(d),700,5000)*np.sin(np.pi*d/l)**2
def thud(g=1,t=0):add(kick(),t,g);d=T(.1);add(flt(noi(d),300,2500)*np.exp(-d*40),t,.45*g)
def scr(t,l=.26):
    d=T(l);add(flt(noi(d),1800,6500)*(.6+.4*np.sin(2*np.pi*19*d))*np.sin(np.pi*d/l),t,.16)
if ID=='disc':
    groove(100,[(53,57,60),(50,53,57)],0,2.55,g=.13,drum=.6);add(pop(72),0,.4);add(pop(79),.72,.45);[add(ting(n,4),.8+i*.05,.18) for i,n in enumerate((77,81,84))]
    groove(100,[(53,57,60),(46,50,53)],CARD,END,g=.12,drum=.5);end((41,53,57,60,65,69),END)
if ID=='hard':
    q=.15;m=[69,72,76,81,76,72,67,71,74,79,74,71,65,69,72,77,72,69,67,71,74,79,83,86]
    for i in range(16):add(sq(m[i%24]),i*q,.09,(-.3,.3)[i%2]);i%4 or add(bass((45,43,41,43)[(i//6)%4],.3),i*q,.4);i%4==0 and add(kick(),i*q,.4)
    for t in(.9,1.7):add(sq(88,.06),t,.22)
    [add(sq(n,.16),2.45+i*.07,.2) for i,n in enumerate((57,64,69,76,81))];thud(1.2,2.45)
    i=0
    while 3+i*.15<END:add(sq((45,57,48,57,43,55)[i%6]+12),3+i*.15,.1);i%2 or add(kick(),3+i*.15,.5);i+=1
    add(pop(76),3.5,.5);[add(sq(n,.14),3.55+i*.08,.14) for i,n in enumerate((69,73,76))]
    end((45,52,57,60,64,69),END)
if ID=='pile':
    for t in(.12,.3):add(ting(91,4),t,.2,.3)
    groove(96,[(53,57,60),(50,53,57)],0,3.35,ar=(0,2,1,2),g=.13,drum=.3)
    groove(96,[(53,57,60),(48,52,55)],CARD,END,ar=(0,2,1,2),g=.12,drum=.4);end((41,53,57,60,65,69),END)
if ID=='dance':
    groove(118,[(50,54,57),(55,59,62),(52,55,59),(57,61,64)],0,2.25,g=.13,drum=.9)
    for i,t in enumerate((.25,.85,1.45)):scr(t);add(ting(79+i*2,7),t+.26,.2)
    add(pop(62),2.2,.45)
    for i in range(9):add(pop(60 if i%2 else 65),2.9+i*.22,.22)
    d=T(.3);add(flt(noi(d),700,5000)*np.sin(np.pi*d/.3)**2,4.8,.3);[add(bass(n,.5),5+i*.2,.5) for i,n in enumerate((45,44,43))]
    groove(118,[(50,54,57),(55,59,62)],5.6,END,g=.13,drum=.9);end((38,50,54,57,62,66),END)
if ID=='team':
    groove(104,[(52,56,59),(49,52,56),(45,49,52),(47,51,54)],0,END,ar=(0,2,1,2),g=.11,drum=.7)
    for i,t in enumerate((.05,.8,1.42,2.05)):add(pop(71+i*2),t,.4);add(ting(83+i*2,9),t+.1,.1)
    d=T(.4);add(flt(noi(d),800,5000)*np.sin(np.pi*d/.4)**2,3.88,.4)
    for t,g in((4.25,1),(4.33,.8)):d=T(.05);add(flt(noi(d),2000,9000)*np.exp(-d*60),t,g)
    add(ting(83),4.3,.4);add(pop(59),4.3,.5);end((40,52,56,59,64,68),END)
if ID=='emoji':
    groove(96,[(48,52,55),(53,57,60),(45,48,52),(55,59,62)],0,END,ar=(0,2,1,2),g=.15,drum=.4)
    for i in range(4):add(pop(72+[0,4,7,12][i]),.15+i*.17,.35,(i-1.5)/3)
    jing(.05,.14)
    for t in(2.6,3.6,4.6):d=T(.04);add(flt(noi(d),1200,6000)*np.exp(-d*110),t,.9);add(kick(),t,.35)
    end((48,55,60,64,67,72),END)
dd=np.arange(N)/SR;o*=np.clip((DUR-dd)/.35,0,1)[:,None];o=np.tanh(o*1.2);o*=.86/np.abs(o).max()
w=wave.open(ID+'.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
