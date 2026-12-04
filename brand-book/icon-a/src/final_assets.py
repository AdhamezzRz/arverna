# Final icon exports: PNG files, profile pictures, lockups with the real wordmark, packaging mockups.
# Usage: python3 final_assets.py <pngdir with av.png a.png (white on transparent)> <icon-a dir> <word-oat.png>
import sys, os, numpy as np
from PIL import Image, ImageFilter
PNG,I,WORD=sys.argv[1:4]; F=f'{I}/final'
CH=(0x2A,0x2A,0x28); LG=(0xDD,0xDD,0xDA); IV=(0xF5,0xF2,0xEC); GR=(0xC6,0xC6,0xC2)
def tint(A,c): im=Image.new('RGBA',A.size,c+(0,)); im.putalpha(A); return im
ALPHA={}
for k in ('av','a'):
    A=Image.open(f'{PNG}/{k}.png').convert('RGBA').getchannel('A'); A=A.crop(A.getbbox()); ALPHA[k]=A
    for cn,c in (('charcoal',CH),('ivory',IV),('grey',GR)):
        t=tint(A,c); t.thumbnail((2400,2400),Image.LANCZOS); t.save(f'{F}/png/ARVERNA-{k}-{cn}.png',optimize=True)
    # profile pictures and app icons, 1080 square
    for nm,bg,fg in (('light',LG,CH),('ivory',IV,CH),('dark',CH,IV)):
        s=Image.new('RGB',(1080,1080),bg); w=int(1080*(.62 if k=='av' else .44)); a=A.resize((w,int(A.size[1]*w/A.size[0])),Image.LANCZOS)
        s.paste(Image.new('RGB',a.size,fg),((1080-a.size[0])//2,(1080-a.size[1])//2),a); s.save(f'{F}/png/ARVERNA-{k}-profile-{nm}.png',optimize=True)
    # stacked lockup with the wordmark
    wd=Image.open(WORD).convert('RGBA'); ww=1600; wd=wd.resize((ww,int(wd.size[1]*ww/wd.size[0])),Image.LANCZOS); wa=wd.getchannel('A')
    mw=820 if k=='av' else 520; m=A.resize((mw,int(A.size[1]*mw/A.size[0])),Image.LANCZOS)
    L=Image.new('L',(ww,m.size[1]+150+wa.size[1]),0); L.paste(m,((ww-mw)//2,0)); L.paste(wa,(0,m.size[1]+150)); ALPHA[k+'-lock']=L
    for cn,c in (('charcoal',CH),('ivory',IV)): tint(L,c).save(f'{F}/png/ARVERNA-{k}-lockup-{cn}.png',optimize=True)
fav=ALPHA['a'].copy(); s=Image.new('RGB',(512,512),CH); a=fav.resize((300,int(fav.size[1]*300/fav.size[0])),Image.LANCZOS); s.paste(Image.new('RGB',a.size,IV),((512-300)//2,(512-a.size[1])//2),a)
s.save(f'{F}/png/ARVERNA-a-favicon-512.png'); s.resize((64,64),Image.LANCZOS).save(f'{F}/png/ARVERNA-a-favicon-64.png')
def retint(n,bb,sb,tg,thr):
    a=np.asarray(Image.open(f'{I}/bases/m-{n}.jpg').convert('RGB')).astype(float)
    ref=np.median(a[sb[1]:sb[3],sb[0]:sb[2]].reshape(-1,3),axis=0); ch=a/(a.sum(2,keepdims=True)+1e-3); rc=ref/ref.sum()
    d=np.linalg.norm(ch-rc,axis=2); lumr=a.mean(2)/ref.mean(); lo,hi=(.62,1.22) if n=='box' else (.35,1.5)
    m=((d<thr)&(lumr>lo)&(lumr<hi)).astype(float); box=np.zeros_like(m); box[bb[1]:bb[3],bb[0]:bb[2]]=1; m*=box
    Mi=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7))
    if n=='box': Mi=Mi.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21)); Mi=Image.fromarray((np.asarray(Mi)*(lumr<1.22)*box).astype(np.uint8))
    m=(np.asarray(Mi.filter(ImageFilter.GaussianBlur(2.5)))/255.)[:,:,None]; shade=a.mean(2,keepdims=True)/ref.mean()
    return Image.fromarray(np.clip(a*(1-m)+np.array(tg)[None,None,:]*np.clip(shade,0,1.12)**.75*m,0,255).astype(np.uint8))
B={'bag':retint('bag',(380,640,1420,1930),(600,1000,1200,1700),LG,.035),
   'bagstreet':retint('bagstreet',(560,600,1230,1340),(700,750,1100,1200),IV,.035),
   'box':retint('box',(236,478,1522,1690),(800,700,1400,1500),LG,.02),
   'tag':Image.open(f'{I}/bases/m-tag.jpg').convert('RGB')}
def place(base,a,cx,cy,mw,mh,ink,op=.93):
    b=np.asarray(base).astype(float); s=min(mw/a.size[0],mh/a.size[1]); a=a.resize((max(1,int(a.size[0]*s)),max(1,int(a.size[1]*s))),Image.LANCZOS)
    x0,y0=int(cx-a.size[0]/2),int(cy-a.size[1]/2); al=np.zeros(b.shape[:2]); al[y0:y0+a.size[1],x0:x0+a.size[0]]=np.asarray(a)/255.
    g=b.mean(2); L=np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(float)+1e-3
    tex=np.clip(g/L,.75,1.25); shade=np.clip(L/np.median(L[al>.5]),.6,1.35)
    inkl=np.clip(np.array(ink)[None,None,:]*(tex*shade**.8)[:,:,None],0,255); al=(al*op)[:,:,None]
    return Image.fromarray((b*(1-al)+inkl*al).astype(np.uint8))
for k in ('av','a'):
    big=(400,300) if k=='av' else (260,260)
    out={'bagstreet':place(B['bagstreet'],ALPHA[k],896,985,*big,CH),'bag':place(B['bag'],ALPHA[k+'-lock'],892,1330,560,560,CH),
         'tag':place(B['tag'],ALPHA[k+'-lock'],909,1330,400,560,CH,.92),'box':place(B['box'],ALPHA[k],1095,1080,560 if k=='av' else 360,460,CH)}
    for bn,o in out.items(): o.thumbnail((1400,1400),Image.LANCZOS); o.save(f'{F}/mock/{k}-{bn}.jpg',quality=90)
print('ok')
