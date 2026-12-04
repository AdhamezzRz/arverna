# Full rebrand presentation. Usage: OPTION=1|2 python3 -I build_rebrand.py <icon-a/ARVERNA-Rebrand-Option-N.html>
# Option 1 uses av. as the main icon (a. as the short one). Option 2 uses a. alone.
import sys, os, hashlib, numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from final_mark import body, SIZE, G, DOT
OUT=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(OUT)); OPT=int(os.environ.get('OPTION','1'))
K='av' if OPT==1 else 'a'; KN=K+'.'
INK='#2A2A28'; IVORY='#F5F2EC'; SOFT='#FBFAF7'; LG='#DDDDDA'; GREY='#C6C6C2'; TONE='#9C9C98'
ACC,ACCN,ACCFG=('#666846','Olive',IVORY) if OPT==1 else ('#B9AC97','Sand',INK)
BORDER='border:1px solid rgba(42,42,40,.10);'
os.makedirs(os.path.join(HERE,'pal'),exist_ok=True); os.makedirs(os.path.join(HERE,'rebrand/ph'),exist_ok=True)
def art(rel,fill,mx):
    name=hashlib.md5((rel+fill+str(mx)).encode()).hexdigest()[:12]+'.png'; out=os.path.join(HERE,'pal',name)
    if not os.path.exists(out):
        A=Image.open(os.path.join(HERE,rel)).getchannel('A'); A.thumbnail((mx,mx),Image.LANCZOS); w,h=A.size
        rgb=np.zeros((h,w,3),np.uint8); rgb[:]=[int(fill[i:i+2],16) for i in (1,3,5)]
        im=Image.fromarray(rgb).convert('RGBA'); im.putalpha(A); im.save(out,optimize=True)
    return 'pal/'+name
def word(fill,w): return f'<img src="{art("../refresh/assets/word-oat.png",fill,1200)}" style="width:{w}px;height:{w*315/2691:.1f}px;display:block" alt="ARVERNA">'
def photo(n,box=None):
    """real product photo, resized once. box=(l,t,r,b) fractions to crop."""
    key=n+('' if not box else '-'+'-'.join(str(int(v*100)) for v in box)); out=os.path.join(HERE,'rebrand/ph',key+'.jpg')
    if not os.path.exists(out):
        src=os.path.join(HERE,'rebrand/mock',n+'.jpg')
        if not os.path.exists(src): src=os.path.join(HERE,'../refresh/assets/real',n+'.jpg')
        im=Image.open(src).convert('RGB'); w,h=im.size
        if box: im=im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
        im.thumbnail((1700,1300),Image.LANCZOS); im.save(out,quality=86,optimize=True)
    return 'rebrand/ph/'+key+'.jpg'
def img(n,pos='50% 50%',box=None,extra=''): return f'<img src="{photo(n,box)}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block;{extra}" alt="">'
# ---------- vector marks
VX=788; DX={'av':VX+650,'a':826}
def parts(k,which):
    s=''
    if 'a' in which: s+=f'<path transform="translate(-30 0)" d="{G["a"]["d"]}"/>'
    if 'v' in which and k=='av': s+=f'<path transform="translate({VX} 0)" d="{G["v"]["d"]}"/>'
    if 'd' in which: s+=f'<rect x="{DX[k]}" y="0" width="{DOT}" height="{DOT}"/>'
    return f'<g transform="translate(0 540) scale(1 -1)">{s}</g>'
SYM='<svg width="0" height="0" style="position:absolute"><defs>'
for k in ('av','a'):
    SYM+=f'<symbol id="s-{k}" viewBox="0 0 {SIZE[k]} 552">{body(k)[1]}</symbol>'
    for p in ('a','v','d'): SYM+=f'<symbol id="s-{k}-{p}" viewBox="0 0 {SIZE[k]} 552">{parts(k,p)}</symbol>'
SYM+='</defs></svg>'
def mk(k,fill,h,extra=''):
    return f'<svg viewBox="0 0 {SIZE[k]} 552" style="width:{h*SIZE[k]/552:.1f}px;height:{h}px;display:block;flex:none;{extra}" fill="{fill}"><use href="#s-{k}"/></svg>'
def M(fill,h,extra=''):  # main mark; a. is drawn a little taller so both options feel the same size
    return mk(K,fill,h if K=='av' else round(h*1.3,1),extra)
def hl(k,part,h):
    rest=''.join(f'<use href="#s-{k}-{p}" fill="{GREY}"/>' for p in 'avd' if p!=part)
    return f'<svg viewBox="0 0 {SIZE[k]} 552" style="width:{h*SIZE[k]/552:.1f}px;height:{h}px;display:block">{rest}<use href="#s-{k}-{part}" fill="{INK}"/></svg>'
def say(t,size,color='inherit',extra=''): return f'<div class="say" style="font-size:{size}px;color:{color};{extra}">{t}<span class="sq"></span></div>'
def ar(t,size,color='inherit',w=800,extra=''): return f'<div class="ar" dir="rtl" style="font-size:{size}px;color:{color};font-weight:{w};{extra}">{t}</div>'
def mono(t,size=11,op=.6,extra=''): return f'<span class="mono" style="font-size:{size}px;opacity:{op};{extra}">{t}</span>'
css=f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#111;font-family:Archivo,sans-serif;color:{INK};-webkit-font-smoothing:antialiased}}
.page{{width:1600px;height:1000px;position:relative;overflow:hidden;background:{IVORY};page-break-after:always}}
.mono{{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}}
h1{{font-stretch:125%;font-weight:900;line-height:.94;letter-spacing:-.015em;text-transform:lowercase}}
.foot{{position:absolute;left:70px;right:70px;bottom:30px;display:flex;justify-content:space-between;opacity:.55}}
.card{{border-radius:6px;position:relative;overflow:hidden;display:grid;place-items:center}}
.nm{{font-stretch:125%;font-weight:900;font-size:24px;text-transform:lowercase;letter-spacing:0}}
.ph{{border-radius:6px;overflow:hidden;position:relative}}
.tag{{position:absolute;left:12px;bottom:10px;font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:rgba(20,20,16,.62);padding:4px 8px;border-radius:3px}}
li{{list-style:none;padding-left:26px;position:relative;font-size:18px;line-height:1.42;margin-bottom:11px}}
li:before{{content:"";position:absolute;left:0;top:8px;width:11px;height:11px;background:currentColor}}
.say{{font-stretch:125%;font-weight:900;text-transform:lowercase;letter-spacing:-.02em;line-height:.98;white-space:nowrap}}
.sq{{display:inline-block;width:.206em;height:.206em;background:currentColor;margin-left:.05em}}
.ar{{font-family:Alexandria,sans-serif;line-height:1.25}}
p{{font-size:18px;line-height:1.5}}
.abs{{position:absolute}}
.sc{{transform-origin:0 0;position:absolute;left:0;top:0}}
.ig{{font-family:-apple-system,"Helvetica Neue",Archivo,sans-serif;color:#111;font-stretch:100%}}
.num{{font-family:"IBM Plex Mono",monospace;font-size:12px;width:26px;height:26px;border-radius:50%;background:{INK};color:{IVORY};display:inline-grid;place-items:center;flex:none}}
'''
def foot(n,t,c=INK): return f'<div class="foot mono" style="color:{c}"><span>ARVERNA · Rebrand · Option {OPT} · {KN}</span><span>{t}</span><span>{n:02d}</span></div>'
def head(lab,title,size=56,c='inherit'): return f'<div class="mono abs" style="left:70px;top:58px;opacity:.55;color:{c}">{lab}</div><h1 class="abs" style="left:70px;top:88px;font-size:{size}px;color:{c}">{title}<span class="sq"></span></h1>'
P=[]
def page(inner,bg=IVORY,fg=INK,note='',nofoot=False):
    P.append(f'<section class="page" style="background:{bg};color:{fg}">{inner}{"" if nofoot else foot(len(P)+1,note,fg)}</section>')

# ====================================================== POSTS (designed at 432 x 540, then scaled)
PW,PH=432,540
def scaled(inner,w,dw=PW,dh=PH,crop=None,radius=0,extra=''):
    """inner is designed at dw x dh. crop=(cw) shows only the centre cw of the design width (Instagram grid 3:4)."""
    s=w/(crop or dw); vis=crop or dw; off=(dw-vis)/2
    return f'<div style="width:{w:.1f}px;height:{dh*s:.1f}px;position:relative;overflow:hidden;flex:none;border-radius:{radius}px;{extra}"><div class="sc" style="width:{dw}px;height:{dh}px;transform:scale({s:.5f}) translateX({-off:.1f}px)">{inner}</div></div>'
def corner(fill,h=17): return f'<div class="abs" style="left:28px;bottom:26px">{M(fill,h)}</div>'
def toplab(a,b,c): return f'<div class="abs mono" style="left:28px;right:28px;top:26px;display:flex;justify-content:space-between;font-size:9.5px;color:{c}"><span>{a}</span><span>{b}</span></div>'
def p_photo(n,pos='50% 50%',lab=('new in','01'),shade=True,box=None):
    sh='<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(20,20,18,.34),rgba(20,20,18,0) 22%,rgba(20,20,18,0) 72%,rgba(20,20,18,.42))"></div>' if shade else ''
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{GREY}">{img(n,pos,box)}{sh}{toplab(lab[0],lab[1],"#fff")}{corner("#fff")}</div>'
def p_word(lines,bg=INK,fg=IVORY,size=78,sub='',arab='',lab=('arverna','')):
    t='<br>'.join(lines)
    a=ar(arab,21,fg,700,'opacity:.9;margin-top:14px;text-align:left') if arab else ''
    s=f'<div class="mono" style="font-size:9.5px;margin-top:16px;opacity:.7">{sub}</div>' if sub else ''
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{bg};color:{fg}">{toplab(lab[0],lab[1],fg)}<div class="abs" style="left:28px;top:150px">{say(t,size)}{a}{s}</div>{corner(fg)}</div>'
def p_mark(bg=LG,fg=INK,h=92):
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{bg};display:grid;place-items:center">{M(fg,h)}</div>'
def p_split(n,name,det,pos='50% 30%',bg=IVORY,fg=INK,box=None):
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{bg};color:{fg}"><div style="height:392px">{img(n,pos,box)}</div><div class="abs" style="left:28px;top:416px">{say(name,34)}</div><div class="abs mono" style="left:28px;top:466px;font-size:9.5px;opacity:.65;line-height:1.7">{det}</div><div class="abs" style="right:28px;bottom:26px">{M(fg,15)}</div></div>'
def p_frame(n,cap,pos='50% 30%',bg=LG,fg=INK,box=None):
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{bg};color:{fg}"><div class="abs" style="left:46px;top:46px;right:46px;bottom:96px">{img(n,pos,box)}</div><div class="abs mono" style="left:46px;right:46px;bottom:44px;font-size:9.5px;display:flex;justify-content:space-between;align-items:flex-end"><span>{cap}</span>{M(fg,14)}</div></div>'
def p_list(title,rows,bg=INK,fg=IVORY):
    r=''.join(f'<div style="display:flex;gap:16px;align-items:baseline;padding:13px 0;border-top:1px solid {fg}44"><span class="mono" style="font-size:10px;opacity:.7">0{i+1}</span><span style="font-size:17px;font-weight:600;font-stretch:112%">{t}</span></div>' for i,t in enumerate(rows))
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{bg};color:{fg}">{toplab("arverna","guide",fg)}<div class="abs" style="left:28px;top:96px">{say(title,44)}</div><div class="abs" style="left:28px;right:28px;top:240px">{r}</div>{corner(fg)}</div>'
def p_duo(a,b,lab,bg=IVORY,fg=INK,pa='50% 30%',pb='50% 30%'):
    return f'<div style="width:{PW}px;height:{PH}px;position:relative;background:{bg};color:{fg}"><div class="abs" style="left:28px;top:28px;width:185px;height:400px">{img(a,pa)}</div><div class="abs" style="left:219px;top:28px;width:185px;height:400px">{img(b,pb)}</div><div class="abs" style="left:28px;top:446px">{say(lab,34)}</div><div class="abs" style="right:28px;bottom:26px">{M(fg,15)}</div></div>'
# the nine posts of the sample grid, newest first
GRID=[p_photo('r15_2','50% 30%',('new in','trench')),
      p_word(['new','in'],INK,IVORY,96,'outerwear · this week','وصل حديثاً',('arverna','drop 01')),
      p_photo('r14_0','50% 40%',('new in','leather')),
      p_photo('r13_0','50% 60%',('denim','wide leg')),
      p_mark(LG,INK,92),
      p_photo('r52_0','50% 35%',('outerwear','cape')),
      p_word(['the','denim','edit'],ACC,ACCFG,72,'swipe for the full edit','',('arverna','edit 02')),
      p_photo('r27_0','50% 30%',('denim','set')),
      p_photo('r06_0','50% 30%',('tailoring','set'))]
def tile(i,w): return scaled(GRID[i],w,crop=405)      # Instagram shows 4:5 posts as 3:4 in the grid

# ====================================================== INSTAGRAM UI
IC={'heart':'<path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.9a4.3 4.3 0 0 1 7.5 2.4c0 5.600-7.5 10.200-7.5 10.200z"/>',
    'chat':'<path d="M20.500 12a8.500 8.500 0 0 1-12.600 7.400L3.500 20.500l1.100-4.400A8.500 8.500 0 1 1 20.500 12z"/>',
    'send':'<path d="M21 3 10.500 13.500M21 3l-6.500 18-4-7.500L3 9.500 21 3z"/>',
    'save':'<path d="M6 3.500h12v17l-6-4.500-6 4.500v-17z"/>',
    'plus':'<rect x="3.500" y="3.500" width="17" height="17" rx="4.500"/><path d="M12 8v8M8 12h8"/>',
    'menu':'<path d="M3.500 6h17M3.500 12h17M3.500 18h17"/>',
    'grid':'<rect x="3.500" y="3.500" width="17" height="17" rx="2"/><path d="M9.200 3.500v17M14.800 3.500v17M3.500 9.200h17M3.500 14.800h17"/>',
    'reel':'<rect x="3.500" y="3.500" width="17" height="17" rx="4.500"/><path d="M3.500 8.500h17M8 3.500l3 5M14 3.500l3 5M10.300 12v5l4.200-2.500-4.200-2.500z"/>',
    'tagp':'<path d="M12 3.500 15 6h4.500v13h-15V6H9l3-2.500z"/><circle cx="12" cy="11" r="2.200"/><path d="M8 17c.6-2 2.100-3 4-3s3.400 1 4 3"/>',
    'dots':'<circle cx="5" cy="12" r="1.200"/><circle cx="12" cy="12" r="1.200"/><circle cx="19" cy="12" r="1.200"/>',
    'chev':'<path d="m7 9.500 5 5 5-5"/>'}
def ic(n,s=24,c='#111',w=1.7): return f'<svg viewBox="0 0 24 24" style="width:{s}px;height:{s}px;display:block;flex:none" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</svg>'
def avatar(d,bg=LG,fg=INK,ring=False,k=None):
    k=k or K; h=d*(.215 if k=='av' else .36)
    r=f'box-shadow:0 0 0 2px #fff,0 0 0 3.5px {GREY};' if ring else ''
    return f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{bg};display:grid;place-items:center;flex:none;{r}">{mk(k,fg,round(h,1))}</div>'
def status(c='#111'): return f'<div style="height:46px;display:flex;justify-content:space-between;align-items:flex-end;padding:0 30px 8px;font-size:15px;font-weight:600;color:{c}"><span>9:41</span><span style="display:flex;gap:5px;align-items:center"><svg width="17" height="11" viewBox="0 0 17 11" fill="{c}"><rect x="0" y="7" width="3" height="4" rx=".7"/><rect x="4.600" y="4.800" width="3" height="6.200" rx=".7"/><rect x="9.200" y="2.500" width="3" height="8.500" rx=".7"/><rect x="13.800" y="0" width="3" height="11" rx=".7"/></svg><svg width="25" height="12" viewBox="0 0 25 12" fill="none"><rect x=".5" y=".5" width="21" height="11" rx="3" stroke="{c}" opacity=".5"/><rect x="2" y="2" width="18" height="8" rx="1.600" fill="{c}"/><rect x="23" y="4" width="1.500" height="4" rx=".7" fill="{c}" opacity=".5"/></svg></span></div>'
def phone(inner,w,bg='#fff'):
    s=w/410
    return f'<div style="width:{w}px;height:{864*s:.1f}px;position:relative;flex:none"><div class="sc" style="width:410px;height:864px;transform:scale({s:.5f});background:{INK};border-radius:58px;padding:10px;box-shadow:0 30px 60px -20px rgba(30,30,25,.35)"><div class="ig" style="width:390px;height:844px;border-radius:48px;overflow:hidden;background:{bg};position:relative">{inner}<div class="abs" style="left:50%;top:11px;width:108px;height:30px;margin-left:-54px;border-radius:16px;background:#0c0c0c"></div><div class="abs" style="left:50%;bottom:8px;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:#111;opacity:.85"></div></div></div></div>'
HL=[('new','n',LG,INK),('denim','d',SOFT,INK),('coats','c',INK,IVORY),('sets','s',ACC,ACCFG),('reviews','r',SOFT,INK),('delivery','d',LG,INK)]
def hcover(d,l,bg,fg,ring=True):
    bd=f'box-shadow:0 0 0 2.5px #fff,0 0 0 3.5px {GREY};' if ring else ''
    inner=mk('a',fg,round(d*.34,1)) if l=='n' else say(l,round(d*.42),fg)
    return f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{bg};display:grid;place-items:center;flex:none;{bd}{"border:1px solid rgba(42,42,40,.12);" if bg==SOFT else ""}">{inner}</div>'
def ig_profile():
    stats=''.join(f'<div style="text-align:center"><div style="font-size:17px;font-weight:700">{a}</div><div style="font-size:13px">{b}</div></div>' for a,b in (('312','posts'),('18.4k','followers'),('96','following')))
    hl_=''.join(f'<div style="display:grid;justify-items:center;gap:7px">{hcover(62,l,bg,fg)}<span style="font-size:11.5px">{n}</span></div>' for n,l,bg,fg in HL[:5])
    btn=lambda t,dark=False: f'<div style="flex:1;height:33px;border-radius:9px;background:{INK if dark else "#EFEFEF"};color:{"#fff" if dark else "#111"};display:grid;place-items:center;font-size:13.5px;font-weight:600">{t}</div>'
    grid=''.join(tile(i,129) for i in range(9))
    return f'''{status()}
<div style="height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 16px"><div style="display:flex;align-items:center;gap:5px;font-size:21px;font-weight:700">arvernacom{ic('chev',18)}</div><div style="display:flex;gap:20px">{ic('plus',25)}{ic('menu',25)}</div></div>
<div style="display:flex;align-items:center;gap:26px;padding:10px 16px 0">{avatar(84)}<div style="flex:1;display:flex;justify-content:space-around">{stats}</div></div>
<div style="padding:12px 16px 0;font-size:13.5px;line-height:1.38"><b>ARVERNA</b><div style="color:#737373">Clothing (Brand)</div><div>womenswear. worn your way.</div><div>Hebron · delivery across Palestine</div><div style="color:#00376B;font-weight:600">arvernaps.com</div></div>
<div style="display:flex;gap:6px;padding:13px 16px 0">{btn('Follow',True)}{btn('Message')}{btn('Contact')}</div>
<div style="display:flex;gap:15px;padding:16px 16px 12px">{hl_}</div>
<div style="display:flex;border-top:1px solid #DBDBDB;height:44px;align-items:center"><div style="flex:1;display:grid;place-items:center;height:44px;border-bottom:1.5px solid #111">{ic('grid',23)}</div><div style="flex:1;display:grid;place-items:center">{ic('reel',23,'#8E8E8E')}</div><div style="flex:1;display:grid;place-items:center">{ic('tagp',23,'#8E8E8E')}</div></div>
<div style="display:grid;grid-template-columns:repeat(3,129px);gap:1.5px">{grid}</div>'''
def ig_post(post,cap,likes='1,204',nxt=None):
    return f'''{status()}
<div style="height:44px;display:grid;place-items:center;font-size:16px;font-weight:700;border-bottom:1px solid #EFEFEF">Posts</div>
<div style="display:flex;align-items:center;gap:10px;padding:10px 14px">{avatar(34)}<div style="flex:1;line-height:1.2"><div style="font-size:13.5px;font-weight:700">arvernacom</div><div style="font-size:11.5px">Hebron</div></div>{ic('dots',20,'#111',2)}</div>
{scaled(post,390)}
<div style="display:flex;align-items:center;gap:16px;padding:11px 14px 0">{ic('heart',26)}{ic('chat',26)}{ic('send',26)}<div style="flex:1"></div>{ic('save',26)}</div>
<div style="padding:8px 14px 0;font-size:13.5px;line-height:1.4"><b>{likes} likes</b><div><b>arvernacom</b> {cap}</div><div style="color:#737373;margin-top:3px">View all comments</div></div>
<div style="display:flex;align-items:center;gap:10px;padding:16px 14px 10px">{avatar(34)}<div style="flex:1;line-height:1.2"><div style="font-size:13.5px;font-weight:700">arvernacom</div><div style="font-size:11.5px">Hebron</div></div>{ic('dots',20,'#111',2)}</div>
{scaled(nxt,390) if nxt else ''}'''

# ====================================================== STORIES (designed at 360 x 640)
SW_,SH_=360,640
def stbar(c='#fff'): return f'<div class="abs" style="left:12px;right:12px;top:14px;display:flex;gap:4px">{"".join(f"<div style=\'flex:1;height:2.5px;border-radius:2px;background:{c};opacity:{1 if i==0 else .4}\'></div>" for i in range(4))}</div><div class="abs ig" style="left:14px;top:28px;display:flex;gap:9px;align-items:center;color:{c};font-size:13px;font-weight:600">{avatar(30)}arvernacom <span style="opacity:.7;font-weight:400">2h</span></div>'
def story(inner,w,bg=INK): return scaled(f'<div style="width:{SW_}px;height:{SH_}px;position:relative;background:{bg};overflow:hidden">{inner}</div>',w,SW_,SH_,radius=14)
def stories(w):
    s1=f'{img("r14_1","50% 30%")}<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(20,20,18,.45),rgba(20,20,18,0) 26%,rgba(20,20,18,0) 55%,rgba(20,20,18,.6))"></div>{stbar()}<div class="abs" style="left:24px;bottom:96px;color:#fff">{say("new in",60)}</div><div class="abs mono" style="left:24px;bottom:66px;font-size:10px;color:#fff;opacity:.85">leather · this week</div><div class="abs" style="left:24px;bottom:28px">{M("#fff",17)}</div>'
    s2=f'{stbar(INK)}<div class="abs" style="left:24px;top:92px;color:{INK}">{say("which<br>one",60)}</div><div class="abs" style="left:24px;top:240px;width:152px;height:250px">{img("r13_0","50% 60%")}</div><div class="abs" style="left:184px;top:240px;width:152px;height:250px">{img("r19_1","50% 60%")}</div><div class="abs ig" style="left:24px;right:24px;top:510px;height:52px;border-radius:12px;background:#fff;display:flex;overflow:hidden;font-weight:700;font-size:15px;box-shadow:0 6px 18px -8px rgba(0,0,0,.3)"><div style="flex:1;display:grid;place-items:center;border-right:1px solid #ddd">barrel</div><div style="flex:1;display:grid;place-items:center">wide leg</div></div><div class="abs" style="left:24px;bottom:28px">{M(INK,17)}</div>'
    s3=f'{stbar(IVORY)}<div class="abs" style="left:24px;top:100px;color:{IVORY}">{say("how to<br>order",56)}</div><div class="abs" style="left:24px;right:24px;top:262px;color:{IVORY}">'+''.join(f'<div style="display:flex;gap:14px;align-items:baseline;padding:14px 0;border-top:1px solid {IVORY}44"><span class="mono" style="font-size:10px;opacity:.7">0{i+1}</span><span style="font-size:17px;font-weight:600;font-stretch:112%">{t}</span></div>' for i,t in enumerate(('Choose your piece','Send us a message','We deliver to your door')))+f'</div><div class="abs ig" style="left:50%;bottom:76px;transform:translateX(-50%);background:#fff;color:{INK};border-radius:10px;padding:10px 16px;font-weight:700;font-size:14px;white-space:nowrap">arvernaps.com &#8599;</div><div class="abs" style="left:24px;bottom:28px">{M(IVORY,17)}</div>'
    s4=f'{stbar(ACCFG)}<div class="abs" style="left:0;right:0;top:0;bottom:0;display:grid;place-items:center">{M(ACCFG,84)}</div><div class="abs" style="left:24px;right:24px;bottom:84px;color:{ACCFG};text-align:center">{ar("شكراً لثقتكم",24,ACCFG,700)}<div class="mono" style="font-size:10px;margin-top:8px;opacity:.8">thank you for your order</div></div>'
    return [story(s1,w,GREY),story(s2,w,LG),story(s3,w,INK),story(s4,w,ACC)]

# ============================================================================================ PAGES
# 1 cover
page(f'''<div class="abs" style="inset:0">{img(K+'-posters','50% 60%')}</div>
<div class="abs" style="left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,rgba(30,30,28,.55),rgba(30,30,28,0))"></div>
<div class="abs" style="left:70px;top:62px">{word('#FFFFFF',250)}</div>
<div class="abs mono" style="right:70px;top:68px;color:#fff">Rebrand proposal · Option {OPT} of 2</div>
<div class="abs" style="left:70px;top:132px;color:#fff">{say('the new look',74)}</div>
<div class="abs mono" style="left:70px;right:70px;bottom:34px;color:#fff;display:flex;justify-content:space-between"><span>Icon · colour · packaging · Instagram</span><span>{KN} is the icon in this option</span></div>''',bg=INK,nofoot=True)

# 2 summary
mini=f'<div style="display:grid;grid-template-columns:repeat(3,76px);gap:3px">{"".join(tile(i,76) for i in range(9))}</div>'
sw_=''.join(f'<div style="flex:{f};background:{c}"></div>' for c,f in ((IVORY,30),(SOFT,12),(LG,20),(GREY,9),(TONE,7),(INK,15),(ACC,7)))
cards=[('Stays','the name',f'{word(INK,236)}','The ARVERNA wordmark is not touched. Customers already know it.',SOFT,BORDER),
       ('New','the icon',M(INK,82),('A short, strong sign for small places: profile picture, labels, bags. av. is the main icon, and a. is its shorter form for tiny sizes.' if OPT==1 else 'One letter and a full stop. The simplest possible sign for ARVERNA, used everywhere from the shop sign to the smallest label.'),LG,''),
       ('New','the colours',f'<div style="width:250px;height:170px;display:flex;border-radius:4px;overflow:hidden;{BORDER}">{sw_}</div>',f'A quiet set of ivory and greys, one dark charcoal, and one touch of {ACCN.lower()}.',SOFT,BORDER),
       ('New','the instagram look',mini,'One style for every post and story, so the page looks like one brand from the first second.',LG,'')]
cc=''.join(f'<div style="width:347px"><div class="card" style="height:440px;background:{bg};{bd}">{g}<span class="tag" style="left:14px;top:14px;bottom:auto;background:{INK if t=="New" else TONE}">{t}</span></div><div class="nm" style="margin:24px 0 10px;font-size:28px">{n}</div><p style="opacity:.85;font-size:18px">{d}</p></div>' for t,n,g,d,bg,bd in cards)
page(head('In one page','What stays, what changes')+f'<div class="abs" style="left:70px;top:210px;display:flex;gap:24px">{cc}</div>',note='Summary')

# 3 the idea
if OPT==1:
    cols=[('av','a','a','The first letter of ARVERNA, in lowercase. Small letters feel close, relaxed and young. The wordmark says the name in capitals; the icon says it quietly.'),
          ('av','v','v','The letter that gives ARVERNA its sound. Together, av is the short name, the way fashion brands shorten theirs to two or three letters.'),
          ('av','d','the full stop','A square dot that ends the name with confidence: this is it. The square is also the unit every space in the icon is measured with.')]
else:
    cols=[('a','a','a','The first letter of ARVERNA, in lowercase. Small letters feel close, relaxed and young. The wordmark says the name in capitals; the icon says it quietly.'),
          ('a','d','the full stop','A square dot that ends the letter with confidence: this is it. It turns one letter into a statement, and no other fashion page nearby uses it.'),
          ('a','x','one sign','Because it is almost square, a. fits every place without changes: profile picture, neck label, shop sign, website tab.')]
def ideacard(k,p): return hl(k,p,118 if k=='av' else 160) if p!='x' else mk('a',INK,160)
c=''.join(f'<div style="width:466px"><div class="card" style="height:400px;background:{SOFT};{BORDER}">{ideacard(k,p)}</div><div class="nm" style="margin:24px 0 10px;font-size:32px">{n}</div><p style="opacity:.85;font-size:19px">{t}</p></div>' for k,p,n,t in cols)
page(head('The idea','Small letters, full stop' if OPT==1 else 'One letter, full stop',64)+f'<div class="abs" style="left:70px;top:240px;display:flex;gap:31px">{c}</div>',note='Why it looks like this')

# 4 construction
W=SIZE[K]; pad=DOT; vbw=W+2*pad+80; gw=820 if K=='av' else 620; sc=gw/vbw
guide=f'''<svg viewBox="{-pad-40} {-pad-40} {vbw} {552+2*pad+80}" style="width:{gw}px;height:{(552+2*pad+80)*sc:.0f}px;display:block">
<rect x="{-pad}" y="{-pad}" width="{W+2*pad}" height="{552+2*pad}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="14 12" opacity=".55"/>
<line x1="{-pad-40}" x2="{W+pad+40}" y1="540" y2="540" stroke="{INK}" stroke-width="2" opacity=".3"/><line x1="{-pad-40}" x2="{W+pad+40}" y1="12" y2="12" stroke="{INK}" stroke-width="2" opacity=".3"/>
<g fill="{GREY}"><rect x="{-pad}" y="334" width="{DOT}" height="{DOT}"/><rect x="{W}" y="334" width="{DOT}" height="{DOT}"/><rect x="{W-DOT}" y="{-pad}" width="{DOT}" height="{DOT}"/><rect x="{W-DOT}" y="540" width="{DOT}" height="{DOT}"/></g>
<g fill="{INK}"><use href="#s-{K}" width="{W}" height="552"/></g></svg>'''
szs=(('av',160),('av',80),('av',40),('a',64),('a',32),('a',16)) if OPT==1 else (('a',120),('a',64),('a',40),('a',24),('a',16))
sizes=''.join(f'<div style="display:grid;gap:8px;justify-items:start">{mk(k,INK,round(w*552/SIZE[k],1))}<span class="mono" style="font-size:10px;opacity:.55">{w} px</span></div>' for k,w in szs)
small=('av. down to 40 pixels or 12 mm wide. Below that, switch to a., which works down to 16 pixels or 5 mm.' if OPT==1 else 'a. stays clear down to 16 pixels or 5 mm wide. No second version is needed.')
page(head('How it is built','One square measures everything')+f'''
<div class="abs" style="left:70px;top:{200 if K=="av" else 190}px">{guide}</div>
<div class="abs" style="left:960px;top:210px;width:570px">
<div class="nm">the dot</div><p style="opacity:.85;margin:6px 0 22px">A perfect square, sitting on the same line as the {"letters" if OPT==1 else "letter"}. Its side is the unit for everything else.</p>
<div class="nm">clear space</div><p style="opacity:.85;margin:6px 0 22px">Keep one dot of empty space on every side, shown by the grey squares and the dashed line. Nothing else comes inside it.</p>
<div class="nm">smallest size</div><p style="opacity:.85;margin:6px 0 22px">{small}</p>
<div class="nm">the {"letters" if OPT==1 else "letter"}</div><p style="opacity:.85;margin:6px 0 0">Based on Archivo, a free open-licence typeface, at its heaviest and widest. The spacing and the square dot are custom.</p></div>
<div class="abs" style="left:70px;top:{740 if K=="av" else 760}px;display:flex;gap:46px;align-items:flex-end">{sizes}</div>''',note='Construction')

# 5 lockups
def stack(k,fill,ww): return f'<div style="display:grid;justify-items:center;gap:{ww*150/1600:.0f}px">{mk(k,fill,round(ww*(820 if k=="av" else 520)/1600*552/SIZE[k],1))}{word(fill,ww)}</div>'
side=f'<div style="display:flex;align-items:flex-end;gap:24px">{mk(K,INK,48)}<div style="width:1px;height:48px;background:{INK};opacity:.35"></div>{word(INK,280)}</div>'
third=(stack('a',IVORY,210),'short','a. with the name, for small labels.') if OPT==1 else (mk('a',IVORY,110),'alone','Once people know the brand, a. works without the name.')
page(head('With the name','The icon and the wordmark')+f'''
<div class="abs" style="left:70px;top:200px;width:560px"><div class="card" style="height:480px;background:{SOFT};{BORDER}">{stack(K,INK,380)}</div><div class="nm" style="margin:18px 0 6px">stacked</div><p style="opacity:.85">The standard pairing. Used on tags, paper bags and anywhere tall.</p></div>
<div class="abs" style="left:660px;top:200px;width:560px"><div class="card" style="height:480px;background:{LG}">{side}</div><div class="nm" style="margin:18px 0 6px">side by side</div><p style="opacity:.85">For wide, low spaces: website header, email footer, shop sign.</p></div>
<div class="abs" style="left:1250px;top:200px;width:280px"><div class="card" style="height:480px;background:{INK}">{third[0]}</div><div class="nm" style="margin:18px 0 6px">{third[1]}</div><p style="opacity:.85">{third[2]}</p></div>
<p class="abs" style="left:70px;top:852px;width:1000px;font-size:16.5px;opacity:.8">The wordmark itself is not changed. In the first months, keep the name close to the icon so customers connect the two.</p>''',note='Lockups')

# 6 palette
def rgb(h): return ' '.join(str(int(h[i:i+2],16)) for i in (1,3,5))
PAL=[('Ivory',IVORY,INK,30,'Main background'),('Soft white',SOFT,INK,12,'Cards, website'),('Light grey',LG,INK,20,'Second background'),('Grey',GREY,INK,9,'Lines, details'),
     ('Stone',TONE,INK,7,'Small text'),('Charcoal',INK,IVORY,15,'Icon and text'),(ACCN,ACC,ACCFG,7,'One accent')]
bars=''.join(f'<div style="flex:{f};background:{hx};color:{fg};padding:18px 16px;display:flex;flex-direction:column;justify-content:space-between;{"border-right:1px solid rgba(42,42,40,.08);" if hx in (IVORY,SOFT) else ""}"><span class="mono" style="font-size:11px;opacity:.7">0{i+1}</span><div><b style="font-stretch:125%;font-weight:800;font-size:17px;display:block;margin-bottom:8px">{n}</b><span class="mono" style="font-size:11px;display:block;letter-spacing:.06em">{hx}</span><span class="mono" style="font-size:10px;display:block;letter-spacing:.04em;opacity:.7;margin-top:3px">{rgb(hx)}</span></div></div>' for i,(n,hx,fg,f,r) in enumerate(PAL))
roles=[('60%','the base','Ivory and soft white. Most of every page, post and package is this calm, light base.'),
       ('30%','the structure','Light grey, grey and stone. Second backgrounds, lines and small text. They add depth without adding colour.'),
       ('10%','the ink','Charcoal for the icon, the name and all main text. Softer than pure black, and easier on the eye.'),
       ('one touch',ACCN.lower(),(f'{ACCN} appears once in a layout at most: one post in the grid, one sticker, one button. It keeps the page from feeling cold.'))]
rr=''.join(f'<div style="width:341px"><div style="display:flex;gap:12px;align-items:baseline"><span class="nm" style="font-size:30px">{a}</span><span class="mono" style="opacity:.6">{b}</span></div><p style="font-size:16.5px;opacity:.85;margin-top:8px">{c}</p></div>' for a,b,c in roles)
page(head('Colour','The complete palette')+f'''
<div class="abs" style="left:70px;top:200px;width:1460px;height:440px;display:flex;border-radius:6px;overflow:hidden;{BORDER}">{bars}</div>
<div class="abs" style="left:70px;top:690px;display:flex;gap:32px">{rr}</div>''',note='Hex and RGB values · bar widths show how much of each to use')

# 7 colour in use
combos=[(IVORY,INK,'Charcoal on ivory','Every day',BORDER),(LG,INK,'Charcoal on light grey','Every day',''),(INK,IVORY,'Ivory on charcoal','Strong moments',''),
        (ACC,ACCFG,f'{"Ivory" if OPT==1 else "Charcoal"} on {ACCN.lower()}','One touch',''),(SOFT,TONE,'Stone on white','Tone on tone',BORDER),(GREY,INK,'Charcoal on grey','Second choice','')]
cb=''.join(f'<div><div class="card" style="height:262px;background:{bg};color:{fg};{bd}">{M(fg,62)}<div class="abs mono" style="left:16px;bottom:14px;font-size:10px;opacity:.75">Aa · new in.</div></div><div style="margin-top:10px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-stretch:125%;font-weight:800;font-size:16px">{n}</b><span class="mono" style="font-size:11px;opacity:.55">{u}</span></div></div>' for bg,fg,n,u,bd in combos)
page(head('Colour in use','Six pairings, nothing else')+f'''
<div class="abs" style="left:70px;top:200px;width:1000px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 22px">{cb}</div>
<div class="abs" style="left:1120px;top:200px;width:410px"><div class="nm">the rules</div>
<ul style="margin-top:16px"><li>The icon is always one flat colour.</li><li>Text is charcoal on light colours and ivory on dark ones.</li><li>{ACCN} is a background or a single detail. It is never mixed with a second accent.</li><li>Photos bring the colour. Clothes look better next to quiet tones.</li><li>No gradients, shadows or outlines on the icon.</li></ul></div>''',note='Approved combinations')

# 8 typography and voice
page(head('Type and voice','Short words, full stop')+f'''
<div class="abs" style="left:70px;top:206px;display:grid;gap:14px">{say('new in',92)}{say('the denim edit',92)}{say('back soon',92,TONE)}</div>
<div class="abs" style="left:70px;top:560px;width:700px">{ar('وصل حديثاً<span class="sq" style="margin-right:.08em;margin-left:0"></span>',70,INK,800,'text-align:left')}</div>
<div class="abs" style="left:70px;top:724px;width:760px"><p style="opacity:.85;font-size:19px">Headlines are lowercase, heavy and wide, and always close with the square dot. It makes any line look like ARVERNA, in English or Arabic, even when the icon is not there.</p></div>
<div class="abs" style="left:1010px;top:206px;width:520px">
<div style="padding:0 0 22px;border-bottom:1px solid {INK}26"><div class="mono" style="opacity:.55;margin-bottom:10px">Headlines</div><div style="font-stretch:125%;font-weight:900;font-size:40px;line-height:1">Archivo Expanded</div><p style="font-size:15.5px;opacity:.75;margin-top:8px">Black weight, lowercase. Free, open licence.</p></div>
<div style="padding:22px 0;border-bottom:1px solid {INK}26"><div class="mono" style="opacity:.55;margin-bottom:10px">Text</div><div style="font-size:30px;font-weight:500;line-height:1.1">Archivo Regular</div><p style="font-size:15.5px;opacity:.75;margin-top:8px">For captions, product descriptions and the website.</p></div>
<div style="padding:22px 0;border-bottom:1px solid {INK}26"><div class="mono" style="opacity:.55;margin-bottom:10px">Labels</div><div class="mono" style="font-size:22px;letter-spacing:.1em">IBM Plex Mono</div><p style="font-size:15.5px;opacity:.75;margin-top:8px">Small capitals for prices, sizes and dates.</p></div>
<div style="padding:22px 0"><div class="mono" style="opacity:.55;margin-bottom:10px">Arabic</div>{ar('ألكسندريا',34,INK,800)}<p style="font-size:15.5px;opacity:.75;margin-top:6px">Alexandria, a free Arabic typeface with the same wide, heavy feel.</p></div></div>''',note='Four fonts, all free to use')

# 9 storefront
page(f'''<div class="abs" style="inset:0">{img(K+'-store','50% 50%',None if OPT==1 else (.045,.09,.978,.94))}</div>
<div class="abs" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(0deg,rgba(30,30,28,.6),rgba(30,30,28,0))"></div>
<div class="abs" style="left:70px;bottom:70px;color:#fff">{mono('In real life · the shop',12,.85)}<div style="margin-top:12px">{say('a sign you can read from across the street',40)}</div></div>
<div class="abs mono" style="right:70px;bottom:34px;color:#fff;opacity:.8">Concept image · {len(P)+1:02d}</div>''',bg=INK,nofoot=True)

# 10 packaging
POS={'bagstreet':'50% 38%','bag':'50% 70%','tag':'50% 66%','box':'62% 44%'}
LAB={'bagstreet':('Shopping bag','Ivory paper, charcoal icon'),'bag':('Paper bag','Icon with the name'),'tag':('Swing tag','On every piece'),'box':('Gift box','For special orders')}
pk=''.join(f'<div style="width:350px"><div class="ph" style="height:548px"><img src="final/mock/{K}-{b}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{POS[b]};display:block" alt=""></div><div class="nm" style="margin:16px 0 4px;font-size:21px">{LAB[b][0]}</div><p style="font-size:15.5px;opacity:.75">{LAB[b][1]}</p></div>' for b in ('bagstreet','bag','tag','box'))
page(head('Packaging','What the customer takes home')+f'<div class="abs" style="left:70px;top:200px;display:flex;gap:20px">{pk}</div><p class="abs" style="left:70px;top:874px;width:1000px;font-size:16.5px;opacity:.8">One colour print on plain paper. It costs little to produce and looks expensive because nothing is wasted.</p>',note='Packaging')

# 11 wear
wr=[(K+'-label',(0,.13,1,1) if OPT==1 else None,'Neck label','Woven, charcoal with an ivory icon'),(K+'-tote',None,'Tote bag','A free gift that advertises the brand'),(K+'-cap2',None,'Cap','Embroidered, for the team and for sale')]
wc=''.join(f'<div style="width:473px"><div class="ph" style="height:560px">{img(n,"50% 50%",bx)}</div><div class="nm" style="margin:16px 0 4px;font-size:21px">{t}</div><p style="font-size:15.5px;opacity:.75">{d}</p></div>' for n,bx,t,d in wr)
page(head('On the product','Labels and extras')+f'<div class="abs" style="left:70px;top:200px;display:flex;gap:20px">{wc}</div>',note='Concept images')

# 12 small sizes
S='a'
tab=f'''<div class="ig" style="width:400px;border-radius:10px;overflow:hidden;background:#DEE1E6;{BORDER}"><div style="display:flex;align-items:flex-end;height:42px;padding:0 10px;gap:8px"><div style="display:flex;gap:6px;padding-bottom:13px"><i style="width:10px;height:10px;border-radius:50%;background:#B9B9B5;display:block"></i><i style="width:10px;height:10px;border-radius:50%;background:#B9B9B5;display:block"></i><i style="width:10px;height:10px;border-radius:50%;background:#B9B9B5;display:block"></i></div><div style="background:#fff;border-radius:9px 9px 0 0;height:34px;display:flex;align-items:center;gap:9px;padding:0 14px;font-size:12.5px;width:210px"><div style="width:16px;height:16px;border-radius:3px;background:{INK};display:grid;place-items:center">{mk(S,IVORY,6.4)}</div>ARVERNA</div></div><div style="background:#fff;height:40px;display:flex;align-items:center;padding:0 12px"><div style="flex:1;height:26px;border-radius:13px;background:#F1F3F4;font-size:12px;display:flex;align-items:center;padding:0 14px;color:#444">arvernaps.com</div></div></div>'''
chat=f'''<div class="ig" style="width:400px;background:#fff;border-radius:10px;{BORDER}"><div style="display:flex;gap:13px;align-items:center;padding:13px 16px">{avatar(50)}<div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:15.5px;font-weight:600"><span>ARVERNA</span><span style="font-size:12px;color:#888;font-weight:400">09:41</span></div><div style="font-size:13.5px;color:#666;margin-top:2px">Your order is on its way.</div></div></div></div>'''
appi=f'''<div style="display:flex;gap:26px">{''.join(f'<div style="display:grid;justify-items:center;gap:8px"><div style="width:112px;height:112px;border-radius:27px;background:{bg};display:grid;place-items:center;{bd}">{mk(S,fg,41)}</div></div>' for bg,fg,bd in ((INK,IVORY,''),(LG,INK,''),(SOFT,INK,BORDER),(ACC,ACCFG,'')))}</div>'''
avs=f'''<div style="display:flex;gap:30px;align-items:flex-end">{''.join(f'<div style="display:grid;justify-items:center;gap:10px">{avatar(d)}<span class="mono" style="font-size:10px;opacity:.55">{d} px</span></div>' for d in (170,100,62,36))}</div>'''
hls=f'''<div style="display:flex;gap:22px">{''.join(f'<div style="display:grid;justify-items:center;gap:9px">{hcover(78,l,bg,fg,False)}<span class="mono" style="font-size:10px;opacity:.6">{n}</span></div>' for n,l,bg,fg in HL)}</div>'''
seal=f'''<div style="display:flex;gap:26px;align-items:center"><div style="width:120px;height:120px;border-radius:50%;background:{INK};display:grid;place-items:center">{mk(S,IVORY,44)}</div><div style="width:120px;height:120px;border-radius:50%;background:{SOFT};{BORDER}display:grid;place-items:center">{mk(S,INK,44)}</div><div style="width:150px;height:84px;border-radius:4px;background:{LG};display:grid;place-items:center">{M(INK,30)}</div></div>'''
def blk(x,y,lab,inner,w=660): return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px"><div class="mono" style="opacity:.55;margin-bottom:18px">{lab}</div>{inner}</div>'
page(head('The small places','The icon on a screen')+
 blk(70,210,'Instagram profile picture · every size',avs)+blk(70,500,'Story highlight covers',hls)+blk(70,700,'Stickers and seals',seal)+
 blk(880,210,'Website tab',f'<div style="zoom:1.45">{tab}</div>')+blk(880,400,'WhatsApp and messages',f'<div style="zoom:1.45">{chat}</div>')+blk(880,572,'App icon and shortcuts',appi)+
 f'<p class="abs" style="left:880px;top:770px;width:580px;font-size:17.500px;opacity:.85">{"av. is the profile picture. Where there is very little room, such as the website tab or an app icon, the short form a. takes over." if OPT==1 else "The same a. is used at every size. Nothing has to be redrawn or shortened, which keeps the brand easy to manage."}</p>',note='Profile picture, highlights, website tab')

# 13 instagram profile
notes=[('Profile picture',f'{KN} in charcoal on light grey. Clear even at the smallest size in comments and stories.'),
       ('Bio','Three short lines: what, where, and the link. Lowercase, the same voice as the posts.'),
       ('Highlights','One letter and the square dot for each cover. Tidy, and quick to make for any new topic.'),
       ('Grid','Photos first, with a type post or the icon between them, so the page has a rhythm.')]
nn=''.join(f'<div style="display:flex;gap:16px;margin-bottom:26px"><span class="num">{i+1}</span><div><div class="nm" style="font-size:22px">{a}</div><p style="font-size:16.5px;opacity:.85;margin-top:4px">{b}</p></div></div>' for i,(a,b) in enumerate(notes))
page(head('Instagram','The profile')+f'''
<div class="abs" style="left:70px;top:230px;width:480px">{nn}</div>
<div class="abs" style="left:640px;top:70px">{phone(ig_profile(),408)}</div>
<div class="abs" style="left:1110px;top:70px">{phone(ig_post(GRID[0],'new in. the short trench, belted. sizes S to L. <span style="color:#00376B">#arverna</span>',nxt=GRID[1]),408)}</div>''',bg=LG,note='Mockup with sample numbers and captions')

# 14 post system
TPL=[('photo','New pieces',GRID[0]),('word','Opens a drop',GRID[1]),('split','Name and sizes',p_split('r36_1','the field jacket','sizes s · m · l<br>order by message','50% 30%')),
     ('frame','A calmer feel',p_frame('r29_0','leather · new in','50% 20%')),('guide','Order, sizes, care',p_list('how to order',('Choose your piece','Send us a message','We deliver to your door'))),('icon','A pause in the grid',GRID[4])]
tp=''.join(f'<div style="width:262px">{scaled(pst,262,radius=4)}<div style="display:flex;gap:10px;align-items:baseline;margin-top:13px"><span class="nm" style="font-size:19px">{n}</span><span style="font-size:14px;opacity:.7">{d}</span></div></div>' for n,d,pst in TPL)
rules=''.join(f'<div style="display:flex;gap:14px;align-items:center;padding:13px 0;border-top:1px solid {INK}26"><span class="num">{i+1}</span><span style="font-size:17px">{t}</span></div>' for i,t in enumerate(('Size 1080 x 1350 pixels','Icon in the bottom left corner','Label on top, in small capitals','Headline ends with the square dot','One idea per post')))
page(head('Instagram','Six post<br>layouts')+f'''<div class="abs" style="left:680px;top:120px;width:850px;display:grid;grid-template-columns:repeat(3,262px);gap:26px 32px">{tp}</div>
<p class="abs" style="left:70px;top:270px;width:520px;font-size:20px;opacity:.88">Every post is one of these six. Anyone on the team can make a post that looks right, because the parts never move.</p>
<div class="abs" style="left:70px;top:470px;width:520px">{rules}</div>''',note='Templates')

# 15 carousel
car=[GRID[6],p_photo('r13_0','50% 60%',('the denim edit','01 / 04')),p_split('r27_0','the denim set','sizes s · m · l<br>order by message','50% 25%')]
cr=''.join(f'<div style="width:384px">{scaled(pst,384,radius=4)}<div style="display:flex;gap:12px;align-items:baseline;margin-top:16px"><span class="mono" style="opacity:.55">Slide {i+1}</span><span class="nm" style="font-size:20px">{n}</span></div><p style="font-size:15.5px;opacity:.8;margin-top:4px">{d}</p></div>' for i,(pst,(n,d)) in enumerate(zip(car,(('the cover','A word post stops the scroll and names the edit.'),('the look','Full photo. The label counts the slides.'),('the detail','Name, sizes and how to order, on the last slide.')))))
page(head('Instagram','One carousel, start to finish')+f'<div class="abs" style="left:70px;top:205px;display:flex;gap:30px">{cr}</div><div class="abs" style="left:1316px;top:205px;width:214px"><div class="nm" style="font-size:20px">caption</div><p style="font-size:16px;opacity:.8;margin-top:8px;line-height:1.5">the denim edit. four pieces, one mood. sizes S to L. message us to order.</p><div class="mono" style="font-size:10px;opacity:.55;margin-top:16px;line-height:1.7">Short. Lowercase.<br>Ends with what to do.</div></div>',note='Sample copy')

# 16 grid
g9=''.join(tile(i,214) for i in range(9))
rh=''.join(f'<div style="width:58px;height:77px;background:{c};{BORDER if c==SOFT else ""}"></div>' for c in (TONE,INK,TONE,TONE,LG,TONE,ACC,TONE,TONE))
page(head('Instagram','The grid')+f'''
<div class="abs" style="left:70px;top:250px;width:700px"><p style="font-size:22px;opacity:.9">Nine posts seen together. The photos carry the colour; the type posts and the icon give the eye a place to rest.</p>
<div style="display:flex;gap:44px;margin-top:70px;align-items:flex-start"><div style="display:grid;grid-template-columns:repeat(3,58px);gap:4px">{rh}</div>
<div style="flex:1"><div class="nm">the rhythm</div><ul style="margin-top:12px"><li style="font-size:18px">Two photos, then one type post or the icon.</li><li style="font-size:18px">Never two type posts side by side.</li><li style="font-size:18px">{ACCN} once in every nine posts.</li><li style="font-size:18px">Similar light in neighbouring photos.</li></ul></div></div></div>
<div class="abs" style="left:870px;top:48px;display:grid;grid-template-columns:repeat(3,214px);gap:4px">{g9}</div>''',note='Photos are real ARVERNA product photos')

# 17 stories
st=stories(322)
sn=('new drop','Photo, one word, the icon.'),('ask','A poll with two pieces side by side.'),('guide','How to order, in three steps.'),('thank you','A closing frame for reposts and orders.')
sc_=''.join(f'<div style="width:322px">{s}<div class="nm" style="margin:16px 0 4px;font-size:20px">{n}</div><p style="font-size:15px;opacity:.8">{d}</p></div>' for s,(n,d) in zip(st,sn))
page(head('Instagram','Stories')+f'''<p class="abs" style="left:800px;top:84px;width:730px;font-size:18px;opacity:.85">Stories use the same parts as posts: the heavy word, the square dot, the icon in the corner. They take minutes to make and always look planned.</p>
<div class="abs" style="left:70px;top:205px;display:flex;gap:57.300px">{sc_}</div>''',note='Size 1080 x 1920')

# 18 website
hero=f'''<div class="ig" style="width:1000px;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 30px 60px -24px rgba(30,30,25,.35)">
<div style="background:#E4E4E1;height:40px;display:flex;align-items:center;padding:0 14px;gap:14px"><div style="display:flex;gap:6px"><i style="width:10px;height:10px;border-radius:50%;background:#BDBDB9;display:block"></i><i style="width:10px;height:10px;border-radius:50%;background:#BDBDB9;display:block"></i><i style="width:10px;height:10px;border-radius:50%;background:#BDBDB9;display:block"></i></div><div style="flex:1;max-width:520px;margin:0 auto;height:24px;border-radius:12px;background:#F4F4F2;font-size:11.5px;display:flex;align-items:center;gap:8px;padding:0 12px;color:#444"><div style="width:14px;height:14px;border-radius:3px;background:{INK};display:grid;place-items:center">{mk(S,IVORY,5.6)}</div>arvernaps.com</div><div style="width:44px"></div></div>
<div style="background:{INK};color:{IVORY};height:28px;display:grid;place-items:center" class="mono"><span style="font-size:9.5px">Delivery across Palestine</span></div>
<div style="height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 30px;background:{IVORY};font-family:Archivo,sans-serif;color:{INK}"><div style="display:flex;gap:24px;font-size:13px;font-weight:600;width:300px"><span>New in</span><span>Outerwear</span><span>Denim</span><span>Sets</span></div>{word(INK,150)}<div style="display:flex;gap:22px;font-size:13px;font-weight:600;width:300px;justify-content:flex-end"><span>Search</span><span>Bag (0)</span></div></div>
<div style="height:468px;display:flex;background:{LG};font-family:Archivo,sans-serif;color:{INK}"><div style="width:440px;padding:70px 0 0 44px;position:relative">{mono('Drop 01 · outerwear',10,.6)}<div style="margin-top:16px">{say('new<br>in',104)}</div><div style="margin-top:30px;display:inline-block;background:{INK};color:{IVORY};padding:14px 26px;font-weight:700;font-size:13px;font-stretch:112%">Shop the drop</div><div class="abs" style="left:44px;bottom:30px">{M(INK,20)}</div></div><div style="flex:1;display:flex;gap:4px"><div style="flex:1">{img('r15_0','50% 30%')}</div><div style="flex:1">{img('r14_0','50% 35%')}</div></div></div></div>'''
mob=f'''{status()}<div style="background:{INK};color:{IVORY};height:26px;display:grid;place-items:center" class="mono"><span style="font-size:8.5px">Delivery across Palestine</span></div>
<div style="height:56px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;background:{IVORY}">{ic('menu',24,INK)}{word(INK,128)}<div style="width:24px;display:grid;place-items:center">{mk(S,INK,13)}</div></div>
<div style="height:470px;position:relative">{img('r15_2','50% 25%')}<div class="abs" style="inset:0;background:linear-gradient(0deg,rgba(20,20,18,.5),rgba(20,20,18,0) 50%)"></div><div class="abs" style="left:20px;bottom:24px;color:#fff;font-family:Archivo,sans-serif">{say('new in',58)}</div></div>
<div style="display:flex;gap:4px;padding-top:4px;height:230px"><div style="flex:1">{img('r13_0','50% 55%')}</div><div style="flex:1">{img('r52_0','50% 30%')}</div></div>'''
page(head('Website','The same look online')+f'''<div class="abs" style="left:70px;top:210px">{hero}</div><div class="abs" style="left:1160px;top:120px">{phone(mob,380)}</div>
<p class="abs" style="left:70px;top:870px;width:900px;font-size:16.500px;opacity:.8">The wordmark stays in the header. The icon appears in the browser tab, the footer and the loading screen.</p>''',note='Design direction, not the live site')

# 19 why + next
why=[('it is easy to read',f'{KN} is clear at 16 pixels and from across the street. Many fashion icons are not.'),
     ('it fits the customer','Lowercase, heavy and simple is the language of the brands young shoppers already follow.'),
     ('it is cheap to produce','One colour, no effects. It prints, stamps, embroiders and cuts without extra cost.'),
     ('it is a system','Icon, colours, type and post layouts work together, so every new post looks right without a designer.')]
wy=''.join(f'<div style="display:flex;gap:22px;padding:28px 0;border-top:1px solid {INK}26"><span class="mono" style="opacity:.55;padding-top:6px">0{i+1}</span><div><div class="nm" style="font-size:28px">{a}</div><p style="font-size:18.500px;opacity:.85;margin-top:6px">{b}</p></div></div>' for i,(a,b) in enumerate(why))
nx=['Choose Option 1 or Option 2.','We finish the brand book with the chosen icon and colours.','You receive the icon files, the Instagram templates and the packaging artwork.','Launch: new profile picture, highlights and the first nine posts on the same day.']
nxl=''.join(f'<div style="display:flex;gap:14px;margin-bottom:16px"><span class="num" style="background:{IVORY};color:{INK}">{i+1}</span><p style="font-size:17px">{t}</p></div>' for i,t in enumerate(nx))
page(head('Why this option','Four reasons')+f'''<div class="abs" style="left:70px;top:210px;width:820px">{wy}</div>
<div class="abs" style="left:980px;top:0;width:620px;height:1000px;background:{INK};color:{IVORY};padding:210px 70px 0 60px"><div class="mono" style="opacity:.6;margin-bottom:22px">Next steps</div>{nxl}<div class="abs" style="left:60px;bottom:84px">{M(IVORY,54)}</div></div>''',note='')

# 20 close
page(f'''<div class="abs" style="left:800px;top:0;width:800px;height:1000px">{img(K+'-tote','50% 50%')}</div>
<div class="abs" style="left:70px;top:62px">{word(INK,230)}</div>
<div class="abs" style="left:70px;top:330px">{M(INK,150)}</div>
<div class="abs" style="left:70px;top:{560 if K=="av" else 600}px">{say('thank you',64)}</div>
<p class="abs" style="left:70px;top:{660 if K=="av" else 700}px;width:560px;font-size:19px;opacity:.85">This is Option {OPT} of 2. Option {3-OPT} shows the same system with {"a." if OPT==1 else "av."} as the icon{" and a sand accent" if OPT==1 else " and an olive accent"}.</p>
<div class="abs mono" style="left:70px;bottom:34px;opacity:.55">ARVERNA · Rebrand · Option {OPT} · {KN}</div>''',nofoot=True)

html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ARVERNA Rebrand Option '+str(OPT)+'</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&family=Alexandria:wght@400;700;800;900&display=swap"><style>'+css+'</style></head><body>'+SYM+''.join(P)+'</body></html>'
open(OUT,'w').write(html); print('ok',len(P))
