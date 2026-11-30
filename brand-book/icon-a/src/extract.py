import sys, numpy as np
from PIL import Image
I=sys.argv[1]; W=sys.argv[2]
PICK={'her':'18','a-line':'17','together':'06','alef':'15','stride':'14','arch':'05','drape':'04','wink':'10','heart':'16','sparkle':'12','hanger':'03','needle':'09'}
COL={'espresso':(0x2B,0x1D,0x17),'oat':(0xEF,0xE6,0xD8),'mocha':(0x93,0x75,0x5B),'gloss':(0xF2,0xA2,0xBE),'denim':(0x84,0xA3,0xC8)}
for name,n in PICK.items():
    im=Image.open(f'{I}/raw/{n}.png').convert('RGB'); a=np.asarray(im).astype(float)
    im.resize((1200,1200),Image.LANCZOS).save(f'{I}/tiles/{name}.jpg',quality=92)
    h,w,_=a.shape; c=40
    bg=np.median(np.concatenate([a[:c,:c].reshape(-1,3),a[:c,-c:].reshape(-1,3),a[-c:,:c].reshape(-1,3),a[-c:,-c:].reshape(-1,3)]),axis=0)
    d=np.linalg.norm(a-bg,axis=2); fg=np.median(a[d>0.8*d.max()],axis=0)
    v=fg-bg; al=np.clip(((a-bg)@v)/(v@v),0,1); al=np.clip((al-0.12)/0.76,0,1)
    ys,xs=np.where(al>0.5); pad=20; y0,y1,x0,x1=max(ys.min()-pad,0),min(ys.max()+pad,h),max(xs.min()-pad,0),min(xs.max()+pad,w)
    al=al[y0:y1,x0:x1]; A=Image.fromarray((al*255).astype(np.uint8))
    for cn,cv in COL.items():
        m=Image.new('RGBA',A.size,cv+(0,)); m.putalpha(A); m.save(f'{I}/marks/{name}-{cn}.png')
    print(name,A.size,bg.round(),fg.round())
# lockups: mark above wordmark
for name in PICK:
    for cn in ['espresso','oat','mocha']:
        m=Image.open(f'{I}/marks/{name}-{cn}.png'); wd=Image.open(f'{W}/word-{cn}.png')
        ww=1600; wd=wd.resize((ww,int(wd.size[1]*ww/wd.size[0])),Image.LANCZOS)
        mh=620; m=m.resize((int(m.size[0]*mh/m.size[1]),mh),Image.LANCZOS)
        L=Image.new('RGBA',(ww,mh+110+wd.size[1]),(0,0,0,0)); L.alpha_composite(m,((ww-m.size[0])//2,0)); L.alpha_composite(wd,(0,mh+110)); L.save(f'{I}/lockups/{name}-{cn}.png')
