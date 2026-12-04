# white-on-transparent renders -> alpha marks, lockups with the real wordmark, and packaging mockups
import sys, os, numpy as np
from PIL import Image, ImageFilter
PNG,I,WORD=sys.argv[1:4]
ORDER=['block','cut','dot','split','varsity','bolt','pixel','slice','echo','tape','lower','arv']
for k in ORDER:
    im=Image.open(f'{PNG}/{k}.png').convert('RGBA'); A=im.getchannel('A'); bb=A.getbbox(); A=A.crop(bb)
    m=Image.new('RGBA',A.size,(0xEF,0xE6,0xD8,0)); m.putalpha(A); m.save(f'{I}/marks/gz-{k}-oat.png')
    wd=Image.open(WORD); ww=1600; wd=wd.resize((ww,int(wd.size[1]*ww/wd.size[0])),Image.LANCZOS)
    mh=620; m2=m.resize((max(1,int(m.size[0]*mh/m.size[1])),mh),Image.LANCZOS)
    if m2.size[0]>ww: m2=m.resize((ww,int(m.size[1]*ww/m.size[0])),Image.LANCZOS)
    L=Image.new('RGBA',(ww,m2.size[1]+110+wd.size[1]),(0,0,0,0)); L.alpha_composite(m2,((ww-m2.size[0])//2,0)); L.alpha_composite(wd,(0,m2.size[1]+110)); L.save(f'{I}/lockups/gz-{k}-oat.png')
INK=(0x1E,0x1F,0x1A); IVORY=(0xF6,0xF1,0xE9); BEIGE=(0xE3,0xD5,0xBF)
def retint(n,bb,sb,tg,thr,dark):
    a=np.asarray(Image.open(f'{I}/bases/m-{n}.jpg').convert('RGB')).astype(float)
    ref=np.median(a[sb[1]:sb[3],sb[0]:sb[2]].reshape(-1,3),axis=0); ch=a/(a.sum(2,keepdims=True)+1e-3); rc=ref/ref.sum()
    d=np.linalg.norm(ch-rc,axis=2); lumr=a.mean(2)/ref.mean(); lo,hi=(.62,1.22) if n=='box' else (.35,1.5)
    m=((d<thr)&(lumr>lo)&(lumr<hi)).astype(float); box=np.zeros_like(m); box[bb[1]:bb[3],bb[0]:bb[2]]=1; m*=box
    Mi=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7))
    if n=='box': Mi=Mi.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21)); Mi=Image.fromarray((np.asarray(Mi)*(lumr<1.22)*box).astype(np.uint8))
    m=(np.asarray(Mi.filter(ImageFilter.GaussianBlur(2.5)))/255.)[:,:,None]; shade=a.mean(2,keepdims=True)/ref.mean()
    out=np.array(tg)[None,None,:]*(np.clip(shade,0,2.2)**1.1*1.08 if dark else np.clip(shade,0,1.12)**.75)
    return Image.fromarray(np.clip(a*(1-m)+out*m,0,255).astype(np.uint8))
B={'bag':retint('bag',(380,640,1420,1930),(600,1000,1200,1700),BEIGE,.035,False),
   'bagstreet':retint('bagstreet',(560,600,1230,1340),(700,750,1100,1200),INK,.035,True),
   'box':retint('box',(236,478,1522,1690),(800,700,1400,1500),INK,.02,True),
   'tag':Image.open(f'{I}/bases/m-tag.jpg').convert('RGB')}
SPEC={'bag':(892,1330,560,640,INK,'lockups',.93),'bagstreet':(896,985,340,340,IVORY,'marks',.95),'tag':(909,1330,430,620,INK,'lockups',.92),'box':(1095,1080,520,520,IVORY,'marks',.95)}
def place(base,art,cx,cy,mw,mh,ink,op):
    b=np.asarray(base).astype(float); a=art.getchannel('A'); s=min(mw/a.size[0],mh/a.size[1]); a=a.resize((max(1,int(a.size[0]*s)),max(1,int(a.size[1]*s))),Image.LANCZOS)
    x0,y0=int(cx-a.size[0]/2),int(cy-a.size[1]/2); al=np.zeros(b.shape[:2]); al[y0:y0+a.size[1],x0:x0+a.size[0]]=np.asarray(a)/255.
    g=b.mean(2); L=np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(float)+1e-3
    tex=np.clip(g/L,.75,1.25); shade=np.clip(L/np.median(L[al>.5]),.6,1.35)
    inkl=np.clip(np.array(ink)[None,None,:]*(tex*shade**.8)[:,:,None],0,255); al=(al*op)[:,:,None]
    return Image.fromarray((b*(1-al)+inkl*al).astype(np.uint8))
PRE='gz'
if os.environ.get('THEME')=='minimal':   # ivory, light grey and charcoal only
    CH=(0x2A,0x2A,0x28); LG=(0xDD,0xDD,0xDA); IV=(0xF5,0xF2,0xEC); PRE='gm'
    B={'bag':retint('bag',(380,640,1420,1930),(600,1000,1200,1700),LG,.035,False),
       'bagstreet':retint('bagstreet',(560,600,1230,1340),(700,750,1100,1200),IV,.035,False),
       'box':retint('box',(236,478,1522,1690),(800,700,1400,1500),LG,.02,False),'tag':B['tag']}
    SPEC={'bag':(892,1330,560,640,CH,'lockups',.93),'bagstreet':(896,985,340,340,CH,'marks',.93),'tag':(909,1330,430,620,CH,'lockups',.92),'box':(1095,1080,520,520,CH,'marks',.93)}
for k in sys.argv[4:]:
    for bn,(cx,cy,mw,mh,ink,kind,op) in SPEC.items():
        o=place(B[bn],Image.open(f'{I}/{kind}/gz-{k}-oat.png'),cx,cy,mw,mh,ink,op); o.thumbnail((1400,1400),Image.LANCZOS); o.save(f'{I}/mock/{PRE}-{k}-{bn}.jpg',quality=90)
print('ok')
