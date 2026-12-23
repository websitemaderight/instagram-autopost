# Renders Reel 6: one dark laptop photo (Unsplash, free licence) with Aurelle, the jewellery website we built, on its screen.
import cv2, numpy as np, sys, os, math, json
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
W,H,FPS,DUR=1080,1920,30,38.5; K=4200/2400; S=.95; C=W//2; CY=880; PX,PY=1140,800     # photo scale (2400 px space) and the photo point that sits at the frame centre
Q0=np.float32([(653,374),(1526,252),(1571,806),(733,976)])                          # screen corners in the photo, 2400 px space
A_,B_,E_=19.0,24.3,33.1                                                             # home -> kundan set, enquiry form -> home, home -> end card
MINT=(159,235,208); WHITE=(255,255,255); INK=(16,35,31); CREAM=(249,248,243)
F=dict(ar='fonts/archivo.ttf',dm='fonts/dm.ttf',dmb='fonts/dmb.ttf',se='fonts/is0.ttf')
PR=json.load(open('rec/prod.json')); PCUT=A_+PR['cut']/30
OFF=np.float32([C-PX*S,CY-PY*S]); QD=Q0*S+OFF
def bg():
    im=cv2.imread('A.jpg'); M=np.float32([[S/K,0,OFF[0]],[0,S/K,OFF[1]]])
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    g=o.mean(2,keepdims=True); o=(o*.4+g*.6)*np.float32([.86,.93,1.0])               # mostly grey, slightly warm
    y=np.arange(H)[:,None]; x=np.arange(W)[None]; v=np.exp(-((x-C)/540.)**2-((y-(CY+110))/600.)**2)
    return np.clip(o*(1.25*v)[...,None],0,1)
BG=bg()
m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,(QD*16).round().astype(np.int32),255,cv2.LINE_AA,4); MASK=m.astype(np.float32)[...,None]/255
yy=np.arange(H,dtype=np.float32)[:,None,None]; BAND=np.clip((yy-308)/64,0,1)*np.clip((1522-yy)/80,0,1)   # black above and below, where the words sit
def layer(items):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for it in items:
        if it[0]=='pill': _,a,b,c,e,col=it; d.rounded_rectangle((a,b,c,e),(e-b)//2,fill=col); continue
        s,f,sz,cy,col=it; ft=ImageFont.truetype(F[f],sz); w=d.textlength(s,ft); assert w<=W-2*70,(s,w); d.text((C,cy),s,col,ft,anchor='mm')
    a=np.asarray(im).astype(np.float32)/255; return a[...,2::-1]*a[...,3:],a[...,3:]
TOP=layer([('POV: your business finally gets its website','se',53,262,WHITE)])
SMALL=layer([('A website we built · @websitemaderight','dm',30,1550,(200,198,192))])
_bw=int(ImageFont.truetype(F['ar'],42).getlength('Comment JEWELLERY'))//2+52
BTN=layer([('pill',C-_bw,1322,C+_bw,1422,MINT),('Comment JEWELLERY','ar',42,1372,INK)])
def over(fr,l,a,dy=0):
    if a<=0: return fr
    c,al=l
    if dy: M=np.float32([[1,0,0],[0,1,dy]]); c=cv2.warpAffine(c,M,(W,H)); al=cv2.warpAffine(al,M,(W,H))[...,None]
    return fr*(1-al*a)+c*a
def endcard():
    im=Image.new('RGB',(1440,900),INK); L=Image.open('logo.png').convert('RGBA'); w=1100; L=L.resize((w,L.height*w//L.width),Image.LANCZOS)
    im.paste(L,((1440-w)//2,300),L); d=ImageDraw.Draw(im); d.text((720,590),'We build websites for small businesses.',CREAM,ImageFont.truetype(F['dm'],60),anchor='mm')
    return np.asarray(im)[...,::-1].copy()
END=endcard()
rd=lambda n,i,c: cv2.imread(f'rec/{n}/{min(max(i,0),c-1):03d}.jpg')
def screen(t):
    if t<A_-1e-6: return rd('home1',int(round(t*30)),570)
    if t<B_-1e-6: return rd('prod',int(round((t-A_)*30)),159)
    if t<E_-1e-6: return rd('home2',int(round((t-B_)*30)),264)
    k=min(1,(t-E_)/.4); return END if k>=1 else cv2.addWeighted(rd('home2',263,264),1-k,END,k,0)
P=lambda t,s,d=.3: float(np.clip((t-s)/d,0,1))
ez=lambda x: x*x*(3-2*x)
SRC=np.float32([(0,0),(1440,0),(1440,900),(0,900)]); X=cv2.getPerspectiveTransform(SRC,QD)
FS=cv2.perspectiveTransform(np.float32([[[PR['sel'][0]*1440/PR['vw'],PR['sel'][1]*900/PR['vh']]]]),X)[0,0]   # where the chosen piece sits in the frame
def frame(i):
    t=i/FPS; up=P(t,.05,.9); s=screen(t)
    s=cv2.warpPerspective(cv2.GaussianBlur(s,(0,0),.5),X,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    s*=.93; lit=s*MASK; g=cv2.resize(cv2.GaussianBlur(cv2.resize(lit,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),20),(W,H))
    lum=.7+1.0*float(lit.mean())
    fr=(BG*lum+g*.22)*(1-MASK)+lit
    # hand-held camera: slow drift, a push in to read the enquiry form, a gentle push on the end card
    k=ez(P(t,PCUT+.25,.9))*(1-ez(P(t,B_-.35,.6))); z=(1+.035*min(1,t/E_)+.05*ez(P(t,E_,DUR-E_)))*(1+.36*k)
    cx,cy=C+k*.7*(FS[0]-C),CY+k*.8*(FS[1]+30-CY)
    dx=3.2*math.sin(t*1.1)+1.3*math.sin(t*2.7+1); dy=3*math.cos(t*.9)+1.2*math.sin(t*2.3); r_=math.radians(.25*math.sin(t*.8))
    c,sn=z*math.cos(r_),z*math.sin(r_); M=np.float32([[c,-sn,C+dx-c*cx+sn*cy],[sn,c,CY+dy-sn*cx-c*cy]]); fr=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_LINEAR)
    fr=fr*BAND*up
    fr=over(fr,TOP,P(t,.3,.5)*(1-P(t,E_+.1,.4))); fr=over(fr,SMALL,P(t,.6,.5))
    b=P(t,29.45,.25); fr=over(fr,BTN,b,16*(1-b)**2)
    fo=1-P(t,DUR-.8,.7); fr=fr*fo; n=cv2.resize(np.random.default_rng(i).standard_normal((H//2,W//2),np.float32),(W,H)); fr+=(n*.008)[...,None]*up*fo
    return (np.clip(fr,0,1)*255+.5).astype(np.uint8)
def job(i): cv2.imwrite(f'fr/{i:04d}.jpg',frame(i),[cv2.IMWRITE_JPEG_QUALITY,95]); return i
if __name__=='__main__':
    cv2.setNumThreads(1); os.makedirs('fr',exist_ok=True)
    a=sys.argv[1:]; ids=range(int(a[1]),int(a[2])) if a and a[0]=='range' else [int(round(float(x)*FPS)) for x in a] or range(int(DUR*FPS))
    with Pool(4) as p: list(p.imap_unordered(job,ids,chunksize=8 if len(ids)>50 else 1))
