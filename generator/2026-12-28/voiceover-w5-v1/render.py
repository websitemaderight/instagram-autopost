# Renders Reel 7, "See your website before you pay": Google voiceover (Laomedeia), a free Unsplash room photo, recordings of websites we built.
import cv2, numpy as np, sys, os, math
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
from tm import V, DUR
W,H,FPS=1080,1920,30; C=W//2
YEL=(255,214,40); WHITE=(255,255,255); INK=(16,35,31); GREEN=(0,107,84); RED=(206,52,40); CREAM=(249,248,243); MINT=(159,235,208)
cl=lambda x:min(1,max(0,x)); ease=lambda x:1-(1-cl(x))**3; P=lambda t,s,d=.2:cl((t-s)/d); smooth=lambda x:cl(x)**2*(3-2*cl(x))
back=lambda x:1+2.7*(cl(x)-1)**3+1.7*(cl(x)-1)**2
font=lambda f,s:ImageFont.truetype(f'fonts/{f}.ttf',s)
def pil(w,h): return Image.new('RGBA',(w*2,h*2),(0,0,0,0))
def fin(im,sh=0,pad=0):                       # -> premultiplied BGR float + alpha, with a soft shadow baked in
    if pad: g=Image.new('RGBA',(im.width+4*pad,im.height+4*pad),(0,0,0,0)); g.paste(im,(2*pad,2*pad)); im=g
    a=np.asarray(im.resize((im.width//2,im.height//2),Image.LANCZOS)).astype(np.float32); al=a[...,3:]/255; c=a[...,2::-1]*al
    if sh:
        s=cv2.GaussianBlur(al[...,0],(0,0),sh)[...,None]*.75; al=al+s*(1-al)
    return c,al
def put(f,L,cx,cy,a=1,z=1,rot=0):              # centre-placed, optional scale and turn
    if a<=0 or z<=.02: return
    c,al=L
    if z!=1 or rot:
        h,w=al.shape[:2]; r=math.radians(rot); s=int(math.ceil(max(w,h)*z*(1 if not rot else 1.25))); M=cv2.getRotationMatrix2D((w/2,h/2),rot,z); M[:,2]+=[s/2-w/2,s/2-h/2]
        c=cv2.warpAffine(c,M,(s,s)); al=cv2.warpAffine(al,M,(s,s))[...,None]
    h,w=al.shape[:2]; x,y=int(round(cx-w/2)),int(round(cy-h/2)); X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    s=np.s_[Y0-y:Y1-y,X0-x:X1-x]; f[Y0:Y1,X0:X1]=(f[Y0:Y1,X0:X1]*(1-al[s]*a)+c[s]*a+.5).clip(0,255).astype(np.uint8)
def text(t,f,s,c,sh=10):
    ft=font(f,s*2); b=ft.getbbox(t,anchor='ls'); w=(b[2]-b[0])//2+4; asc,desc=ft.getmetrics(); im=pil(w,(asc+desc)//2); ImageDraw.Draw(im).text((4-b[0],asc),t,c+(255,),ft,anchor='ls'); return fin(im,sh,24 if sh else 0),w
def card(w,h,r,c,draw=None,sh=14):
    im=pil(w,h); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=c+(255,)); draw and draw(d,im); return fin(im,sh,40)
def ctr(d,x,y,t,f,s,c): d.text((x*2,y*2),t,c+(255,),font(f,s*2),anchor='mm')
# ---- captions: words pop one after another, as in the sample
class Cap:
    def __init__(s,a,b,rows,size=84,y=1440,gap=.13):
        s.a,s.b,s.w=a,b,[]; k=0
        for r,(tx,col) in enumerate(rows):
            sz=size; ws=tx.split()
            while True:
                sp=font('ar',sz*2).getlength(' ')/2; L=[text(w,'ar',sz,col) for w in ws]; tot=sum(l[1] for l in L)+sp*(len(ws)-1)
                if tot<=800: break
                sz-=3
            x=C-tot/2
            for (l,w) in L: s.w.append((a+k*gap,l,x+w/2,y+r*int(size*1.13))); x+=w+sp; k+=1
    def draw(s,f,t):
        if s.a<=t<s.b:
            for a,l,x,y in s.w: q=(t-a)/.16; put(f,l,x,y+14*(1-ease(q)),cl(q*2),.8+.2*ease(q))
CAPS=[Cap(-2,V(3.93),[('Pay first,',WHITE),('see it later?',YEL)],104,1420,.11),Cap(V(3.93),V(4.72),[('Seriously?',WHITE)],112),
 Cap(V(4.78),V(8.7),[('What if you',WHITE),('see it first?',YEL)],100,1425,.28),
 Cap(V(9.9),V(13.4),[('Your homepage',WHITE),('preview',YEL)],92,1430,.4),Cap(V(13.48),V(14.66),[('Send your details',WHITE)],84),Cap(V(14.72),V(17.0),[('See it in 2–3',WHITE),('working days',YEL)],96,1425,.2),
 Cap(V(17.3),V(18.3)+.3,[('Clothing',YEL)],108),Cap(V(18.3)+.3,V(19.1)+.3,[('Jewellery',YEL)],108),Cap(V(19.1)+.3,V(19.9)+.2,[('Sweets',YEL)],108),Cap(V(19.9)+.2,V(21.5),[('Salon',YEL)],108),
 Cap(V(21.6),V(23.35),[('Don’t like it?',WHITE)],96),Cap(V(23.4),V(25.6),[('Then it’s',WHITE),('not cheap.',YEL)],100,1425,.25),
 Cap(V(25.75),V(27.38),[('Promises',WHITE)],108),Cap(V(27.43),V(29.1),[('A preview.',YEL)],108,gap=.3),
 Cap(V(29.2),V(31.6),[('Don’t like it?',WHITE)],96),Cap(V(31.7),V(33.3),[('Pay ₹0.',YEL)],120,gap=.3),Cap(V(33.41),V(34.3),[('Like it?',YEL)],112),
 Cap(V(37.9),V(39.0),[('So why wait?',WHITE)],100)]
# ---- room
R=cv2.imread('ROOM.jpg'); RH,RW=R.shape[:2]
def room(t):
    z=H/RH*(1.02+.05*smooth(t/DUR)); cx=RW*.615; M=np.float32([[z,0,C-cx*z],[0,z,H/2-RH/2*z]]); return cv2.warpAffine(RM,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def grade():
    im=cv2.GaussianBlur(R,(0,0),2.2).astype(np.float32); im*=np.float32([.60,.76,.95]); y,x=np.mgrid[0:RH,0:RW].astype(np.float32); lx,ly=RW*.79,RH*.44
    g=np.exp(-(((x-lx)/(RH*.42))**2+((y-ly)/(RH*.42))**2))[...,None]; im=im*(.80+.22*g)+g*np.float32([14,34,52]); return np.clip(im,0,255).astype(np.uint8)
RM=grade()
# ---- phone
SW,SH=510,1104; BZ=14; PX,PY=C-SW//2,240; PCX,PCY=C,PY+SH/2
def body():
    im=pil(SW+2*BZ,SH+2*BZ); d=ImageDraw.Draw(im); w,h=im.size; d.rounded_rectangle((0,0,w-1,h-1),140,fill=(58,60,62,255)); d.rounded_rectangle((5,5,w-6,h-6),136,fill=(12,13,14,255)); return fin(im,24,60)
BODY=body()
def smask():
    im=Image.new('L',(SW*2,SH*2),0); ImageDraw.Draw(im).rounded_rectangle((0,0,SW*2-1,SH*2-1),112,fill=255); return (np.asarray(im.resize((SW,SH),Image.LANCZOS)).astype(np.float32)/255)[...,None]
SM=smask()
def fit(im): h=int(round(im.shape[0]*SW/im.shape[1])); return cv2.resize(im,(SW,h),interpolation=cv2.INTER_AREA)
TM=font('dmb',52)
def bar_top(s,h=52):                           # the phone's own status bar, in the page's colour
    c=tuple(int(v) for v in np.median(s[2,40:-40],axis=0)) if s[2].std()<12 else (250,250,250)
    im=Image.new('RGB',(SW*2,h*2),c[::-1]); d=ImageDraw.Draw(im); d.text((88,60),'9:41',(20,24,26),TM,anchor='lm'); d.rounded_rectangle((SW*2-150,42,SW*2-84,76),10,outline=(20,24,26),width=5); d.rectangle((SW*2-140,52,SW*2-106,66),fill=(20,24,26)); d.rectangle((SW*2-82,53,SW*2-76,65),fill=(20,24,26))
    return np.vstack([cv2.cvtColor(np.asarray(im.resize((SW,h),Image.LANCZOS)),cv2.COLOR_RGB2BGR),s])[:SH]
def drape(u): return bar_top(fit(cv2.imread(f'rec/drape/{min(389,max(0,int(round(u*FPS)))):03d}.jpg'))[:SH])
TALL={n:fit(cv2.imread(f'rec/{n}-phone.jpg'))[k:] for n,k in(('aurelle',168),('food',43),('salon',60))}   # start at each page's header
WIDE={n:cv2.imread(f'rec/{n}-wide.jpg') for n in('drape','aurelle','food','salon')}
def crop(im,y,h): # smooth sub-pixel scroll
    y=min(max(0,y),im.shape[0]-h-2); i=int(y); return cv2.warpAffine(im[i:i+h+2],np.float32([[1,0,0],[0,1,-(y-i)]]),(im.shape[1],h)) if y!=i else im[i:i+h].copy()
def blur(im,s):
    if s<.6: return im
    q=cv2.resize(im,(im.shape[1]//6,im.shape[0]//6),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),max(.3,s/6)),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
def bad():                                     # a deliberately poor page, drawn by us, no real business
    im=Image.new('RGB',(SW*2,SH*2),(255,255,120)); d=ImageDraw.Draw(im); F=lambda s:font('dmb',s*2)
    d.rectangle((0,0,1020,210),fill=(30,60,255)); d.text((30,70),'WELCOME TO OUR',(255,40,40),F(44)); d.text((180,160),'WEBSITE!!!',(60,255,60),F(50))
    for k,c in enumerate([(255,0,200),(0,200,60),(255,120,0),(120,0,220)]): d.rectangle((14+k*250,300+k*9,250+k*250,372+k*9),fill=c); d.text((30+k*250,312+k*9),['Home','Abuot','Home2','Click'][k],(255,255,0),F(20))
    d.rectangle((60,470,610,980),fill=(205,205,205),outline=(255,0,0),width=10); d.line((60,470,610,980),fill=(150,150,150),width=6); d.line((610,470,60,980),fill=(150,150,150),width=6); d.text((110,690),'image not found',(90,90,90),F(27))
    d.text((640,500),'Best\nquality\nbest price\nbest best',(0,120,255),F(31)); d.rectangle((700,860,1100,1000),fill=(255,0,0)); d.text((720,890),'CLICK HERE',(0,255,255),F(30))
    d.text((40,1040),'Our product is very good product please\nsee our product below thank you.',(200,0,160),F(23))
    for k in range(3): x,y,w,h=[(30,1230,300,240),(400,1290,250,380),(720,1210,330,170)][k]; d.rectangle((x,y,x+w,y+h),fill=[(0,160,160),(255,150,200),(150,90,20)][k]); d.text((x+20,y+30),['Item','New','Item 1'][k],(255,255,255),F(28))
    d.rectangle((0,1740,1020,1880),fill=(0,0,0)); d.text((60,1770),'*** UNDER CONSTRUCTION ***',(255,255,0),F(32)); d.text((40,1960),'Visitors: 000012',(0,90,0),F(34))
    return cv2.cvtColor(np.asarray(im.resize((SW,SH),Image.LANCZOS)),cv2.COLOR_RGB2BGR)
BAD=bad()
def phone(f,s,dy=0,dx=0):
    put(f,BODY,PCX+dx,PCY+dy); x,y=int(PX+dx),int(PY+dy); Y0,Y1,X0,X1=max(0,y),min(H,y+SH),max(0,x),min(W,x+SW)
    if Y1>Y0 and X1>X0: m=SM[Y0-y:Y1-y,X0-x:X1-x]; f[Y0:Y1,X0:X1]=(f[Y0:Y1,X0:X1]*(1-m)+s[Y0-y:Y1-y,X0-x:X1-x]*m+.5).astype(np.uint8)
# ---- stickers and cards
def lock(d,im): d.rounded_rectangle((60,96,140,160),12,fill=(255,255,255,255)); d.arc((74,52,126,132),180,360,fill=(255,255,255,255),width=12); d.line((79,92,79,100),fill=(255,255,255,255),width=12); d.line((120,92,120,100),fill=(255,255,255,255),width=12); ctr(d,282,54,'Pay first','ar',68,WHITE)
TAG=card(480,108,30,RED,lock)
def lg(p,w): g=Image.open(p).convert('RGBA'); return g.resize((w*2,g.height*w*2//g.width),Image.LANCZOS)
LG=lg('logo_light.png',500); LOGO=card(600,140,40,CREAM,lambda d,im:im.alpha_composite(LG,(100,140-LG.height//2)))
def burst(t1,t2,s1,s2,R=165):
    im=pil(2*R,2*R); d=ImageDraw.Draw(im); n=18; pts=[(2*R+2*R*(.985 if k%2==0 else .86)*math.cos(math.pi*k/n),2*R+2*R*(.985 if k%2==0 else .86)*math.sin(math.pi*k/n)) for k in range(2*n)]; d.polygon(pts,fill=GREEN+(255,)); d.ellipse((R*.42,R*.42,R*3.58,R*3.58),outline=MINT+(255,),width=5)
    if t2: ctr(d,R,R-28,t1,'ar',s1,YEL); ctr(d,R,R+42,t2,'ar',s2,WHITE)
    else: ctr(d,R,R,t1,'ar',s1,YEL)
    return fin(im,14,40)
FREE=burst('FREE','preview',82,46); ZERO=burst('₹0','',130,0)
WB=card(400,72,36,INK,lambda d,im:ctr(d,200,36,'Websites we built','dmb',38,WHITE))
SX=text('✕','dmb',10,RED,0)
def bar(f,t):
    a=V(34.41); q=(t-a)/.3
    if q<=0: return
    put(f,BARC,C,800+60*(1-ease(q)),cl(q*1.6)); x0,y0=170,725
    for k,(s,c) in enumerate([(a+.35,(84,107,0)),(V(36.2),(84,107,0))]):
        w=int(364*smooth((t-s)/.8)); x=x0+k*376
        if w>4: cv2.rectangle(f,(x,y0),(x+w,y0+84),c,-1)
        if t>s+.35: put(f,HALF,x+182,y0+42,P(t,s+.35,.15))
        if t>s+.1: put(f,HL[k],x+182,y0+148,P(t,s+.1,.2))
def bc(d,im): ctr(d,430,70,'You pay','dmb',50,INK); [d.rectangle((120+k*752,280,120+k*752+728,448),fill=(225,232,226,255)) for k in(0,1)]
BARC=card(860,430,44,CREAM,bc,18); HALF=text('50%','ar',62,WHITE,0)[0]; HL=[text('to start','dmb',42,INK,0)[0],text('after you approve','dmb',40,INK,0)[0]]
BTN=card(700,150,75,YEL,lambda d,im:ctr(d,350,75,'Comment PREVIEW','ar',62,INK))
yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j]; DARKG=np.uint8(np.clip(np.float32([31,35,16])*(1.35-.5*(xx**2+yy**2)/2)[...,None],0,255))
LW=lg('logo.png',760); g=Image.new('RGBA',(LW.width,LW.height),(0,0,0,0)); g.alpha_composite(LW); ENDL=fin(g)
E1=text('We build websites','ar',68,WHITE,0)[0]; E2=text('for small businesses.','ar',68,WHITE,0)[0]; E3=text('@websitemaderight','dmb',38,MINT,0)[0]
SITES=[('drape',V(17.07)-.1,V(18.3)+.3),('aurelle',V(18.3)+.3,V(19.1)+.3),('food',V(19.1)+.3,V(19.9)+.2),('salon',V(19.9)+.2,V(21.5))]
OPEN=V(4.78); FL=[OPEN,V(21.5),V(33.41)]
def aur(t): u=t-V(27.43)-1.6; return bar_top(crop(TALL['aurelle'],0 if u<0 else (120*u*u/2 if u<1 else 120*(u-.5)),SH))
def frame(i):
    t=i/FPS; END=V(40.37)-.15
    if t>=END:
        f=DARKG.copy(); u=t-END; put(f,ENDL,C,700,P(u,.05)); put(f,E1,C,870+20*(1-ease((u-1.1)/.3)),P(u,1.1)); put(f,E2,C,952+20*(1-ease((u-1.25)/.3)),P(u,1.25)); q=(u-.5)/.35; put(f,BTN,C,1130,cl(q*2),.8+.2*back(q)); put(f,E3,C,1265,P(u,1.6))
    elif SITES[0][1]<=t<SITES[-1][2]:
        for k,(n,a,b) in enumerate(SITES):
            if a<=t<b:
                y=70*max(0,t-a-.35); y0={'food':36,'salon':0,'aurelle':118,'drape':0}[n]; f=(crop(WIDE[n],y0+y,H)*.72).astype(np.uint8); s=drape(0.2+t-a) if n=='drape' else bar_top(crop(TALL[n],y*.6,SH))
                e=ease((t-a)/.28)
                if e<1:
                    x=int(W*(1-e)); p=room(t) if k==0 else (crop(WIDE[SITES[k-1][0]],{'food':36,'aurelle':118}.get(SITES[k-1][0],0)+70*max(0,a-SITES[k-1][1]-.35),H)*.72).astype(np.uint8); p[:,x:]=f[:,:W-x]; f=p
                phone(f,s)
        put(f,WB,C,1545,P(t,SITES[0][1]+.1))
    else:
        f=room(t); dy=0
        if t<OPEN: s=blur(drape(0),34); 
        elif t<V(17.07): s=blur(drape(t-OPEN),34*(1-smooth((t-OPEN)/.7)))
        elif t<V(25.7): s=BAD; dy=900*(1-ease((t-V(21.5))/.4))
        elif t<V(27.43): s=blur(aur(0),34); 
        else: s=blur(aur(t),34*(1-smooth((t-V(27.43))/.6)))
        phone(f,s,dy)
        if t<OPEN+.9:
            q=max(0,t-OPEN); hit=.06*math.exp(-max(0,t-V(3.97))*9)*(t>V(3.97)); put(f,TAG,C+60*q,790+1500*q*q,1,(.7+.3*back(t/.3+.55))+hit,-6-70*q)
        q=(t-V(9.9))/.35
        if q>0 and t<V(17.07)-.1: put(f,LOGO,C,300,cl(q*2)*(1-P(t,V(13.3),.2)),.7+.3*back(q))
        q=(t-V(12.2))/.35
        if q>0 and t<V(17.07)-.1: put(f,FREE,800,1130,cl(q*2),.4+.6*back(q),8)
        q=(t-V(31.7))/.35
        if q>0 and t<V(33.35): put(f,ZERO,800,1080,cl(q*2),.4+.6*back(q),8)
        if V(34.41)<t<V(37.9): bar(f,t)
        if t>=V(39.0): q=(t-V(39.0))/.35; put(f,BTN,C,1450,cl(q*2),(.7+.3*back(q))*(1-.07*math.exp(-((t-V(39.85))/.07)**2)))
    for c in CAPS: c.draw(f,t)
    a=V(26.35)
    if a<t<V(27.38): e=smooth((t-a)/.25); cv2.line(f,(265,1452),(int(265+550*e),int(1452-22*e)),RED[::-1],16,cv2.LINE_AA)
    for s in FL:                               # warm flash, as in the sample
        q=1-abs(t-s)/.12 if t<s else 1-(t-s)/.35
        if q>0: f=np.uint8(np.clip(f*(1-.7*q)+np.float32([150,222,255])*.7*q,0,255))
    return f
def job(i): cv2.imwrite(f'fr/{i:04d}.jpg',frame(i),[cv2.IMWRITE_JPEG_QUALITY,95])
def cover():                                   # title sits inside the profile grid's middle 3:4 crop
    f=room(6); phone(f,drape(0)); put(f,FREE,790,880,1,1,8); k=Cap(-9,9,[('See your website',WHITE),('before you pay',YEL)],96,1425); k.draw(f,0); return f
if __name__=='__main__':
    if sys.argv[1:]==['cover']: cv2.imwrite('cover.jpg',cover(),[cv2.IMWRITE_JPEG_QUALITY,93]); sys.exit()
    cv2.setNumThreads(1); os.makedirs('fr',exist_ok=True); ids=[int(round(float(x)*FPS)) for x in sys.argv[1:]] or range(int(DUR*FPS))
    with Pool(4) as p: list(p.imap_unordered(job,ids,chunksize=8 if len(ids)>50 else 1))
