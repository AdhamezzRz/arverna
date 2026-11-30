import sys, numpy as np
from PIL import Image, ImageFilter
I=sys.argv[1]
COL={'espresso':(0x2B,0x1D,0x17),'oat':(0xEF,0xE6,0xD8),'mocha':(0x93,0x75,0x5B),'silver':(0xD2,0xD4,0xD7)}
# base: (centre x, centre y, max w, max h, ink, art kind, opacity)
SPEC={'bag':(892,1330,560,640,'espresso','lockup',.93),'bagstreet':(896,985,330,330,'silver','mark',.95),
      'tag':(909,1330,430,620,'espresso','lockup',.92),'box':(1095,1080,520,560,'silver','mark',.95),'seal':(1024,1011,150,150,'espresso','mark',.92)}
def place(base,art,cx,cy,mw,mh,ink,op):
    b=np.asarray(base.convert('RGB')).astype(float)
    a=art.getchannel('A'); s=min(mw/a.size[0],mh/a.size[1]); a=a.resize((max(1,int(a.size[0]*s)),max(1,int(a.size[1]*s))),Image.LANCZOS)
    x0,y0=int(cx-a.size[0]/2),int(cy-a.size[1]/2); al=np.zeros(b.shape[:2]); al[y0:y0+a.size[1],x0:x0+a.size[0]]=np.asarray(a)/255.
    g=b.mean(2); L=np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(float)+1e-3
    tex=np.clip(g/L,.75,1.25); m=al>0.5; shade=np.clip(L/np.median(L[m]),.6,1.35)
    foil=1.0
    if ink=='silver':
        yy,xx=np.mgrid[0:b.shape[0],0:b.shape[1]]; ph=((xx-x0)+(yy-y0))/(a.size[0]+a.size[1]); foil=.86+.24*np.exp(-((ph-.42)/.16)**2)+.08*np.exp(-((ph-.8)/.1)**2)
    inkl=np.clip(np.array(COL[ink])[None,None,:]*(tex*shade**.8*foil)[:,:,None],0,255)
    al=(al*op)[:,:,None]; return Image.fromarray((b*(1-al)+inkl*al).astype(np.uint8))
for icon in ['her','a-line','stride']:
    for bn,(cx,cy,mw,mh,ink,kind,op) in SPEC.items():
        import os
        base=Image.open(f'{I}/bases/t-{bn}.jpg' if os.path.exists(f'{I}/bases/t-{bn}.jpg') else f'{I}/bases/m-{bn}.jpg')
        art=Image.open(f'{I}/lockups/{icon}-oat.png') if kind=='lockup' else Image.open(f'{I}/marks/{icon}-oat.png')
        out=place(base,art,cx,cy,mw,mh,ink,op)
        w,h=out.size
        if bn=='seal': out=out.crop((300,330,1748,1778))   # zoom on the sticker
        out.thumbnail((1400,1400),Image.LANCZOS); out.save(f'{I}/mock/{icon}-{bn}.jpg',quality=90)
print('ok')
