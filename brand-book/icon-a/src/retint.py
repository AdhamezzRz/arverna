# recolour the brown paper in the blank mockups to palette colours (keeps texture and shading)
import sys, numpy as np
from PIL import Image, ImageFilter
I=sys.argv[1]
T={'beige':(0xE3,0xD5,0xBF),'espresso':(0x2B,0x1D,0x17)}
# name: (bbox x0,y0,x1,y1, sample box for reference colour, target, chroma threshold)
JOBS={'bag':((380,640,1420,1930),(600,1000,1200,1700),'beige',.035),
      'bagstreet':((560,600,1230,1340),(700,750,1100,1200),'espresso',.035),
      'box':((236,478,1522,1690),(800,700,1400,1500),'espresso',.02)}
for n,(bb,sb,tg,thr) in JOBS.items():
    im=Image.open(f'{I}/bases/m-{n}.jpg').convert('RGB'); a=np.asarray(im).astype(float)
    ref=np.median(a[sb[1]:sb[3],sb[0]:sb[2]].reshape(-1,3),axis=0)
    ch=a/(a.sum(2,keepdims=True)+1e-3); rc=ref/ref.sum()
    d=np.linalg.norm(ch-rc,axis=2); lumr=a.mean(2)/ref.mean()
    m=((d<thr)&(lumr>(.62 if n=='box' else .35))&(lumr<(1.22 if n=='box' else 1.5))).astype(float)
    box=np.zeros_like(m); box[bb[1]:bb[3],bb[0]:bb[2]]=1; m*=box
    M=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7))
    if n=='box': M=M.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.MinFilter(21)); M=Image.fromarray((np.asarray(M)*(lumr<1.22)*box).astype(np.uint8))
    M=M.filter(ImageFilter.GaussianBlur(2.5))
    m=(np.asarray(M)/255.)[:,:,None]
    gain=np.array(T[tg])/ref
    shade=(a.mean(2,keepdims=True)/ref.mean())
    if tg=='espresso': out=np.array(T[tg])[None,None,:]*np.clip(shade,0,2.2)**1.1*1.02
    else: out=np.array(T[tg])[None,None,:]*np.clip(shade,0,1.12)**.75
    res=np.clip(a*(1-m)+out*m,0,255).astype(np.uint8)
    Image.fromarray(res).save(f'{I}/bases/t-{n}.jpg',quality=93); print(n,ref.round(),round(float(m.mean()),3))
