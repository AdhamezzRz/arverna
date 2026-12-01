import sys, io, base64, os
from PIL import Image
OUT=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(OUT))
_c={}
def uri(rel,mx=640):
    if rel not in _c:
        im=Image.open(os.path.join(HERE,rel)); im.thumbnail((mx,mx),Image.LANCZOS); b=io.BytesIO(); im.save(b,'PNG',optimize=True); _c[rel]='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    return _c[rel]
CHROME='linear-gradient(125deg,#F4F4F5 0%,#B4B8BD 32%,#EEEFF0 50%,#989CA2 74%,#DCDDDF 100%)'
# name, mood, colours [(name,hex,role)], dark hex, light hex, metal?, mesh css
PAL=[
('OLIVE STONE','The one you liked, unchanged, as the starting point.',
 [('Ivory','#F6F1E9','Space'),('Stone','#D9D3C5','Calm'),('Olive','#666846','The signature'),('Ink','#1E1F1A','Text and icon')],
 'radial-gradient(at 14% 10%,#FFFDF7 0,transparent 42%),radial-gradient(at 86% 18%,#D9D3C5 0,transparent 55%),radial-gradient(at 20% 82%,#A9AB8A 0,transparent 52%),radial-gradient(at 94% 100%,#666846 0,transparent 52%),#F6F1E9'),
('OLIVE CHROME','Olive Stone with the silver you asked for earlier. The olive goes deeper and becomes the dark.',
 [('Ivory','#F6F1E9','Space'),('Stone','#D9D3C5','Calm'),('Chrome','#C2C5C9','The shine'),('Deep olive','#3D4028','The signature, text and icon')],
 'radial-gradient(at 14% 10%,#FFFFFF 0,transparent 42%),radial-gradient(at 86% 16%,#D9D3C5 0,transparent 55%),radial-gradient(at 18% 80%,#C2C5C9 0,transparent 52%),radial-gradient(at 96% 100%,#3D4028 0,transparent 50%),#F6F1E9'),
('SAGE MIST','The lightest version. Olive turned down to sage, like morning light on the hills.',
 [('Ivory','#F7F3EA','Space'),('Mist','#DCDDCD','Calm'),('Sage','#A8AD8C','The signature'),('Moss','#333726','Text and icon')],
 'radial-gradient(at 14% 10%,#FFFFFF 0,transparent 42%),radial-gradient(at 86% 18%,#DCDDCD 0,transparent 55%),radial-gradient(at 20% 82%,#C4C8AE 0,transparent 52%),radial-gradient(at 94% 100%,#A8AD8C 0,transparent 55%),#F7F3EA'),
('OLIVE BUTTER','Olive with a golden glow, the colour of fresh olive oil. The warmest and most distinctive.',
 [('Ivory','#F7F2E8','Space'),('Butter','#EEDFA4','The glow'),('Olive','#6A6B44','The signature'),('Ink','#1E1F1A','Text and icon')],
 'radial-gradient(at 14% 10%,#FFFDF6 0,transparent 42%),radial-gradient(at 84% 20%,#EEDFA4 0,transparent 58%),radial-gradient(at 20% 82%,#B9B88A 0,transparent 52%),radial-gradient(at 94% 100%,#6A6B44 0,transparent 52%),#F7F2E8'),
('OLIVE CLAY','Olive next to warm clay. Earthy, and it keeps a link to the brown of your wordmark.',
 [('Ivory','#F6F1E9','Space'),('Clay','#D8C2A8','Warmth'),('Olive','#62633E','The signature'),('Dark chocolate','#2C1B15','Text and icon')],
 'radial-gradient(at 14% 10%,#FFFAF2 0,transparent 42%),radial-gradient(at 86% 18%,#D8C2A8 0,transparent 56%),radial-gradient(at 20% 82%,#B3AE86 0,transparent 52%),radial-gradient(at 94% 100%,#62633E 0,transparent 52%),#F6F1E9'),
('PISTACHIO','Olive made fresher and younger with a soft pistachio green.',
 [('Ivory','#F7F4EA','Space'),('Pistachio','#CDD5A8','Freshness'),('Olive','#5D693B','The signature'),('Ink','#1C1F18','Text and icon')],
 'radial-gradient(at 14% 10%,#FFFFFF 0,transparent 42%),radial-gradient(at 86% 18%,#CDD5A8 0,transparent 56%),radial-gradient(at 20% 82%,#B5C08F 0,transparent 52%),radial-gradient(at 94% 100%,#5D693B 0,transparent 52%),#F7F4EA'),
]
def _lum(h):
    f=lambda v:(v/12.92) if v<=.03928 else ((v+.055)/1.055)**2.4
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return .2126*f(r)+.7152*f(g)+.0722*f(b)
def on(hx,dark,light): return dark if _lum(hx)>.3 else light
css='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#111;font-family:Archivo,sans-serif;color:#221A15}
.page{width:1600px;height:1000px;position:relative;overflow:hidden;background:#F6F1E9;page-break-after:always}
.mono{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
h1{font-stretch:125%;font-weight:800;line-height:.95;letter-spacing:-.01em}
.foot{position:absolute;left:70px;right:70px;bottom:32px;display:flex;justify-content:space-between;opacity:.55}
.m{-webkit-mask:var(--u) center/contain no-repeat;mask:var(--u) center/contain no-repeat}
.card{border-radius:22px;position:relative;overflow:hidden;display:grid;place-items:center}
.lab{position:absolute;left:14px;bottom:12px;font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;opacity:.6}
'''
import numpy as np, hashlib
_STOPS=[(0,(0xF4,0xF4,0xF5)),(.32,(0xB4,0xB8,0xBD)),(.5,(0xEE,0xEF,0xF0)),(.74,(0x98,0x9C,0xA2)),(1,(0xDC,0xDD,0xDF))]
def art(rel,fill,mx):
    name=hashlib.md5((rel+fill+str(mx)).encode()).hexdigest()[:12]+'.png'; out=os.path.join(HERE,'pal',name)
    if not os.path.exists(out):
        A=Image.open(os.path.join(HERE,rel)).getchannel('A'); A.thumbnail((mx,mx),Image.LANCZOS); w,h=A.size
        if fill.startswith('#'):
            rgb=np.zeros((h,w,3),np.uint8); rgb[:]=[int(fill[i:i+2],16) for i in (1,3,5)]
        else:
            yy,xx=np.mgrid[0:h,0:w]; t=(xx*.82+yy*.57); t=(t-t.min())/(t.max()-t.min()); rgb=np.zeros((h,w,3))
            for c in range(3): rgb[:,:,c]=np.interp(t,[s[0] for s in _STOPS],[s[1][c] for s in _STOPS])
            rgb=rgb.astype(np.uint8)
        im=Image.fromarray(rgb).convert('RGBA'); im.putalpha(A); im.save(out,optimize=True)
    return 'pal/'+name
def mark(k,fill,w,h): return f'<img src="{art(f"marks/{k}-oat.png",fill,700)}" style="width:{w}px;height:{h}px;object-fit:contain;display:block" alt="">'
def lock(k,fill,w): return f'<img src="{art(f"lockups/{k}-oat.png",fill,900)}" style="width:{w}px;height:{int(w*.62)}px;object-fit:contain;display:block" alt="">'
def foot(n,t): return f'<div class="foot mono"><span>ARVERNA · olive colour options</span><span>{t}</span><span>{n:02d}</span></div>'
P=[]
tiles=''
for i,(nm,mood,cols,mesh) in enumerate(PAL):
    dark=cols[3][1]
    tiles+=f'<div style="display:grid;gap:14px"><div class="card" style="width:228px;height:420px;background:{mesh};border-radius:26px">{mark("a-line",dark,124,124)}</div><div><span class="mono" style="opacity:.55">Option {i+1}</span><b style="display:block;font-stretch:125%;font-weight:800;font-size:18px;margin-top:4px">{nm}</b></div></div>'
P.append(f'''<section class="page"><div class="mono" style="position:absolute;left:70px;top:60px;opacity:.55">Colour · the olive family</div>
<h1 style="position:absolute;left:70px;top:104px;font-size:74px">Olive, six ways.</h1>
<p style="position:absolute;left:70px;top:206px;width:980px;font-size:20px;line-height:1.5;opacity:.8">You liked Olive Stone, so here it is with five relatives. All six keep ivory as the base, olive as the character, and only four colours each.</p>
<div style="position:absolute;left:70px;top:340px;display:flex;gap:18px">{tiles}</div>{foot(1,"")}</section>''')
for i,(nm,mood,cols,mesh) in enumerate(PAL):
    dark=cols[3][1]; light=cols[0][1]; sig=cols[2][1]
    metal=CHROME if 'Chrome' in cols[2][0] else light
    sws=''.join(f'<div style="flex:1;background:{hx};color:{on(hx,dark,light)};padding:18px 18px 16px;display:flex;flex-direction:column;justify-content:flex-end;gap:4px"><b style="font-stretch:125%;font-weight:800;font-size:19px">{n}</b><span class="mono" style="font-size:11.5px">{hx}</span><span style="font-size:13.5px;opacity:.85">{r}</span></div>' for j,(n,hx,r) in enumerate(cols))
    hl=''.join(f'<div style="width:46px;height:46px;border-radius:50%;background:{b};display:grid;place-items:center;border:1px solid rgba(0,0,0,.08)">{mark("a-line",f,20,20)}</div>' for b,f in [(cols[1][1],dark),(mesh,dark),(dark,metal),(sig,on(sig,dark,light))])
    P.append(f'''<section class="page" style="background:{light}"><div class="card" style="position:absolute;left:70px;top:66px;width:600px;height:840px;background:{mesh};border-radius:34px">{mark("a-line",dark,330,330)}
<div style="position:absolute;left:30px;bottom:26px;display:flex;gap:16px;align-items:center;color:{dark}">{mark("her",dark,54,54)}{mark("stride",dark,48,48)}<span class="mono" style="opacity:.6;font-size:11px">Your three icons on the blend</span></div></div>
<div style="position:absolute;left:730px;top:64px;right:70px;color:{dark}"><div class="mono" style="opacity:.55">Option {i+1} of 6</div><h1 style="font-size:60px;margin:8px 0 14px;white-space:nowrap">{nm}</h1><p style="font-size:21px;line-height:1.45;max-width:740px">{mood}</p></div>
<div style="position:absolute;left:730px;top:300px;width:800px;height:170px;display:flex;border-radius:22px;overflow:hidden;border:1px solid rgba(0,0,0,.1)">{sws}</div>
<div style="position:absolute;left:730px;top:500px;width:800px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;height:240px">
<div class="card" style="background:{dark}">{lock("a-line",metal,170)}<span class="lab" style="color:{light}">Box, bag, dark posts</span></div>
<div class="card" style="background:{cols[1][1]}">{lock("a-line",dark,170)}<span class="lab" style="color:{dark}">Tags, tissue</span></div>
<div class="card" style="background:{mesh}">{lock("a-line",dark,170)}<span class="lab" style="color:{dark}">Posts, website banner</span></div></div>
<div style="position:absolute;left:730px;top:770px;width:800px;height:136px;border-radius:22px;background:#fffdfa;border:1px solid rgba(0,0,0,.1);display:flex;align-items:center;gap:22px;padding:0 26px;color:#221A15;font-family:-apple-system,Helvetica,Arial,sans-serif">
<div style="width:84px;height:84px;border-radius:50%;background:{dark};display:grid;place-items:center;flex:none">{mark("a-line",metal,46,46)}</div>
<div style="flex:1"><b style="font-size:18px">arvernacom</b><div style="font-size:13.5px;margin-top:4px;opacity:.8">Women's fashion from Hebron</div></div><div style="display:flex;gap:12px">{hl}</div></div>{foot(i+2,nm)}</section>''')
P.append(f'''<section class="page" style="background:#1E1F1A;color:#F6F1E9"><h1 style="position:absolute;left:70px;top:70px;font-size:64px">How to choose</h1>
<div style="position:absolute;left:70px;top:220px;width:820px;display:grid;gap:22px;font-size:20px;line-height:1.45">
<div><b style="color:#C4C8AE">My pick: Olive Chrome.</b> It joins the two things you have asked for, the silver and the olive, and the deep olive replaces black for text.</div>
<div><b>Softest and most feminine:</b> Sage Mist.</div>
<div><b>Most distinctive in a feed:</b> Olive Butter.</div>
<div><b>Best with your brown wordmark:</b> Olive Clay. <b>Youngest:</b> Pistachio.</div>
<div style="opacity:.7">Tell me the number, or mix them, for example "Olive Chrome with the sage". Then I apply it to the icon files, the mockups and the brand book.</div>
<div style="opacity:.7">The blends are for screens and printed cards. Bags, tags and embroidery still use one flat colour each.</div></div>
<div style="position:absolute;right:70px;top:90px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px">{''.join(f'<div class="card" style="width:190px;height:230px;background:{p[3]}">{mark("a-line",p[2][3][1],96,96)}</div>' for p in PAL)}</div>{foot(8,"Next")}</section>''')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ARVERNA Olive Options</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>'+css+'</style></head><body>'+''.join(P)+'</body></html>'
open(OUT,'w').write(html); print('ok',len(P))
