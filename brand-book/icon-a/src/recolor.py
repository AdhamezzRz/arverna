import sys, numpy as np
from PIL import Image
I=sys.argv[1]
COL={'silver':(0xC5,0xC7,0xCA),'beige':(0xE3,0xD5,0xBF),'ivory':(0xF6,0xF1,0xE9),'espresso':(0x2B,0x1D,0x17),'mocha':(0x93,0x75,0x5B)}
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
    return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
def cr(a,b):
    la,lb=sorted([lum(COL[a]),lum(COL[b])],reverse=True); return round((la+.05)/(lb+.05),1)
for a,b in [('silver','beige'),('silver','mocha'),('silver','espresso'),('espresso','beige'),('espresso','ivory'),('beige','mocha'),('beige','espresso'),('ivory','mocha')]: print(a,'on',b,cr(a,b))
TILE={'her':('beige','espresso'),'a-line':('espresso','silver'),'stride':('silver','espresso')}
for k,(bg,fg) in TILE.items():
    for d in ('marks','lockups'):
        src=Image.open(f'{I}/{d}/{k}-oat.png'); A=src.getchannel('A')
        for cn in ('silver','beige','ivory'):
            m=Image.new('RGBA',A.size,COL[cn]+(0,)); m.putalpha(A); m.save(f'{I}/{d}/{k}-{cn}.png')
    m=Image.open(f'{I}/marks/{k}-{fg}.png'); t=Image.new('RGBA',(1200,1200),COL[bg]+(255,))
    m.thumbnail((700,700),Image.LANCZOS); t.alpha_composite(m,((1200-m.size[0])//2,(1200-m.size[1])//2)); t.convert('RGB').save(f'{I}/tiles2/{k}.jpg',quality=93)
