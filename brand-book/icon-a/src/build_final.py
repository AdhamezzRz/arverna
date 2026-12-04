# Guide for the final lowercase icons "av." and "a.". Usage: python3 build_final.py <icon-a/ARVERNA-Icon-Final.html>
import sys, os, json, hashlib, numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from final_mark import body, SIZE, G, DOT
OUT=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(OUT))
INK='#2A2A28'; IVORY='#F5F2EC'; LG='#DDDDDA'; GREY='#C6C6C2'; SOFT='#FBFAF7'; TONE='#9C9C98'
BORDER='border:1px solid rgba(42,42,40,.10);'
def art(rel,fill,mx):
    name=hashlib.md5((rel+fill+str(mx)).encode()).hexdigest()[:12]+'.png'; out=os.path.join(HERE,'pal',name)
    if not os.path.exists(out):
        A=Image.open(os.path.join(HERE,rel)).getchannel('A'); A.thumbnail((mx,mx),Image.LANCZOS); w,h=A.size
        rgb=np.zeros((h,w,3),np.uint8); rgb[:]=[int(fill[i:i+2],16) for i in (1,3,5)]
        im=Image.fromarray(rgb).convert('RGBA'); im.putalpha(A); im.save(out,optimize=True)
    return 'pal/'+name
def word(fill,w): return f'<img src="{art("../refresh/assets/word-oat.png",fill,1200)}" style="width:{w}px;height:{w*315/2691:.1f}px;display:block" alt="ARVERNA">'
# vector symbols, reused everywhere with <use>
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
SYM+=f'<symbol id="s-avr" viewBox="0 0 {SIZE["av"]} 552">{body("av",True)[1]}</symbol></defs></svg>'
def mk(k,fill,h,sym=None,extra='',attr=''):
    w=h*SIZE['av' if k=='avr' else k]/552
    return f'<svg viewBox="0 0 {SIZE["av" if k=="avr" else k]} 552" style="width:{w:.1f}px;height:{h}px;display:block;{extra}" fill="{fill}" {attr}><use href="#{sym or "s-"+k}"/></svg>'
def hl(k,part,h):   # one part in ink, the rest in grey
    w=h*SIZE[k]/552; rest=''.join(f'<use href="#s-{k}-{p}" fill="{GREY}"/>' for p in 'avd' if p!=part)
    return f'<svg viewBox="0 0 {SIZE[k]} 552" style="width:{w:.1f}px;height:{h}px;display:block">{rest}<use href="#s-{k}-{part}" fill="{INK}"/></svg>'
def foot(n,t,c=INK): return f'<div class="foot mono" style="color:{c}"><span>ARVERNA · final icon · av. and a.</span><span>{t}</span><span>{n:02d}</span></div>'
css=f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#111;font-family:Archivo,sans-serif;color:{INK}}}
.page{{width:1600px;height:1000px;position:relative;overflow:hidden;background:{IVORY};page-break-after:always}}
.mono{{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}}
h1{{font-stretch:125%;font-weight:900;line-height:.94;letter-spacing:-.015em;text-transform:lowercase}}
.foot{{position:absolute;left:70px;right:70px;bottom:30px;display:flex;justify-content:space-between;opacity:.55}}
.card{{border-radius:6px;position:relative;overflow:hidden;display:grid;place-items:center}}
.nm{{font-stretch:125%;font-weight:900;font-size:24px;text-transform:lowercase;letter-spacing:0}}
.ph{{border-radius:6px;overflow:hidden;position:relative}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.ph span,.tag{{position:absolute;left:12px;bottom:10px;font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:rgba(20,20,16,.62);padding:4px 8px;border-radius:3px}}
li{{list-style:none;padding-left:26px;position:relative;font-size:18px;line-height:1.42;margin-bottom:11px}}
li:before{{content:"";position:absolute;left:0;top:8px;width:11px;height:11px;background:{INK}}}
.say{{font-stretch:125%;font-weight:900;text-transform:lowercase;letter-spacing:-.02em;line-height:1;white-space:nowrap}}
.sq{{display:inline-block;width:.206em;height:.206em;background:currentColor;margin-left:.05em}}
p{{font-size:18px;line-height:1.5}}
'''
def say(t,size,color=INK): return f'<div class="say" style="font-size:{size}px;color:{color}">{t}<span class="sq"></span></div>'
def head(lab,title,size=50): return f'<div class="mono" style="position:absolute;left:70px;top:58px;opacity:.55">{lab}</div><h1 style="position:absolute;left:70px;top:88px;font-size:{size}px">{title}<span class="sq"></span></h1>'
P=[]
def page(inner,bg=IVORY,fg=INK,note=''):
    P.append(f'<section class="page" style="background:{bg};color:{fg}">{inner}{foot(len(P)+1,note,fg)}</section>')
# 1 cover
page(f'''<div style="position:absolute;left:70px;top:60px">{word(INK,230)}</div>
<div class="mono" style="position:absolute;right:70px;top:66px;opacity:.6">The final icon</div>
<div style="position:absolute;left:70px;top:300px;display:flex;align-items:flex-end;gap:90px">{mk('av',INK,250)}<div style="width:1px;height:250px;background:{INK};opacity:.25"></div>{mk('a',INK,250)}</div>
<div style="position:absolute;left:70px;top:590px;display:flex;gap:90px"><div style="width:745px"><div class="mono" style="opacity:.6">Main icon</div></div><div style="width:1px"></div><div><div class="mono" style="opacity:.6">Short icon</div></div></div>
<p style="position:absolute;left:70px;top:690px;width:760px;font-size:22px;opacity:.85">One idea in two sizes. Lowercase, heavy, and closed with a square full stop: av. for almost everything, a. where there is very little room.</p>''',bg=LG,note='Icon guide')
# 2 idea
cols=[('a','a','The first letter of ARVERNA, in lowercase. Small letters feel close, relaxed and young. The wordmark says the name loudly in capitals; the icon says it quietly.'),
      ('v','v','The letter that gives ARVERNA its sound. Together, av is the short name, the way Bershka becomes BSK.'),
      ('d','the full stop','A square dot that ends the name with confidence: this is it. The square is also the unit every space in the icon is measured with.')]
c=''.join(f'<div style="width:466px"><div class="card" style="height:270px;background:{SOFT};{BORDER}">{hl("av",p,112)}</div><div class="nm" style="margin:20px 0 10px;font-size:30px">{n}</div><p style="opacity:.85">{t}</p></div>' for p,n,t in cols)
page(head('The idea','Small letters, full stop',64)+f'<div style="position:absolute;left:70px;top:230px;display:flex;gap:31px">{c}</div>',note='Why it looks like this')
# 3 the pair
def uses(items): return '<ul style="margin-top:18px">'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
page(head('Two sizes','One icon, two lengths')+f'''
<div style="position:absolute;left:70px;top:190px;width:860px"><div class="card" style="height:330px;background:{LG}">{mk('av',INK,150)}</div>
<div style="display:flex;gap:14px;align-items:baseline;margin-top:22px"><span class="nm" style="font-size:30px">av.</span><span class="mono" style="opacity:.6">Main icon · use it by default</span></div>
{uses(['Shopping bags, boxes and tissue paper','Swing tags and stickers','Instagram profile picture, posts and stories','Shop sign and window'])}</div>
<div style="position:absolute;left:970px;top:190px;width:560px"><div class="card" style="height:330px;background:{SOFT};{BORDER}">{mk('a',INK,150)}</div>
<div style="display:flex;gap:14px;align-items:baseline;margin-top:22px"><span class="nm" style="font-size:30px">a.</span><span class="mono" style="opacity:.6">Short icon · for small things</span></div>
{uses(['Website tab icon and app icon','Buttons, rivets and zip pulls','Neck label and care label','Anything narrower than 40 pixels'])}</div>''',note='Use one or the other, never both together')
# 4 construction
W=SIZE['av']; pad=DOT; vb=f'{-pad-40} {-pad-40} {W+2*pad+80} {552+2*pad+80}'; sc=820/(W+2*pad+80)
guide=f'''<svg viewBox="{vb}" style="width:820px;height:{(552+2*pad+80)*sc:.0f}px;display:block">
<rect x="{-pad}" y="{-pad}" width="{W+2*pad}" height="{552+2*pad}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="14 12" opacity=".55"/>
<line x1="{-pad-40}" x2="{W+pad+40}" y1="540" y2="540" stroke="{INK}" stroke-width="2" opacity=".3"/><line x1="{-pad-40}" x2="{W+pad+40}" y1="12" y2="12" stroke="{INK}" stroke-width="2" opacity=".3"/>
<g fill="{GREY}"><rect x="{-pad}" y="334" width="{DOT}" height="{DOT}"/><rect x="{W}" y="334" width="{DOT}" height="{DOT}"/><rect x="{W-DOT}" y="{-pad}" width="{DOT}" height="{DOT}"/><rect x="{W-DOT}" y="552" width="{DOT}" height="{DOT}" transform="translate(0 -12)"/></g>
<g fill="{INK}"><use href="#s-av" width="{W}" height="552"/></g></svg>'''
sizes=''.join(f'<div style="display:grid;gap:8px;justify-items:start">{mk(k,INK,round(w*552/SIZE[k],1))}<span class="mono" style="font-size:10px;opacity:.55">{w} px</span></div>' for k,w in (('av',160),('av',80),('av',40),('a',64),('a',32),('a',16)))
page(head('How it is built','One square measures everything')+f'''
<div style="position:absolute;left:70px;top:200px">{guide}</div>
<div style="position:absolute;left:960px;top:210px;width:570px">
<div class="nm">the dot</div><p style="opacity:.85;margin:6px 0 22px">A perfect square, sitting on the same line as the letters. Its side is the unit for everything else.</p>
<div class="nm">clear space</div><p style="opacity:.85;margin:6px 0 22px">Keep one dot of empty space on every side, shown by the grey squares and the dashed line. Nothing else comes inside it.</p>
<div class="nm">smallest size</div><p style="opacity:.85;margin:6px 0 22px">av. down to 40 pixels or 12 mm wide. Below that, switch to a., which works down to 16 pixels or 5 mm.</p>
<div class="nm">the letters</div><p style="opacity:.85;margin:6px 0 0">Based on Archivo, a free open-licence typeface, at its heaviest and widest. The spacing and the square dot are custom.</p></div>
<div style="position:absolute;left:70px;top:740px;display:flex;gap:46px;align-items:flex-end">{sizes}</div>''',note='Construction')
# 5 colours
sw=[('Ivory',IVORY,'The base',INK),('Light grey',LG,'Second surface',INK),('Grey',GREY,'Small details',INK),('Charcoal',INK,'The icon and text',IVORY)]
swc=''.join(f'<div style="height:150px;background:{hx};color:{fg};padding:18px 18px;display:flex;flex-direction:column;justify-content:space-between;{BORDER if hx==IVORY else ""}"><div style="display:flex;justify-content:space-between"><b style="font-stretch:125%;font-weight:800;font-size:17px">{n}</b><span class="mono" style="font-size:12px">{hx}</span></div><span style="font-size:15px;opacity:.85">{r}</span></div>' for n,hx,r,fg in sw)
ver=[(IVORY,INK,'Charcoal on ivory','Every day',BORDER),(LG,INK,'Charcoal on light grey','Every day',''),(INK,IVORY,'Ivory on charcoal','When a dark version is needed',''),(SOFT,GREY,'Grey on white','Tone on tone, for embossing',BORDER)]
vc=''.join(f'<div><div class="card" style="height:286px;background:{bg};{bd}"><div style="display:flex;gap:50px;align-items:flex-end">{mk("av",fg,74)}{mk("a",fg,74)}</div></div><div style="margin-top:10px;display:flex;justify-content:space-between;align-items:baseline"><b style="font-stretch:125%;font-weight:800;font-size:16px">{n}</b><span class="mono" style="font-size:11px;opacity:.55">{u}</span></div></div>' for bg,fg,n,u,bd in ver)
page(head('Colour','Three quiet tones and one dark')+f'''
<div style="position:absolute;left:70px;top:200px;width:400px;border-radius:6px;overflow:hidden">{swc}</div>
<p style="position:absolute;left:70px;top:824px;width:400px;font-size:16px;opacity:.8">This is palette A from the last file. If you choose B, C or D instead, only these four values change. Everything else in this guide stays the same.</p>
<div style="position:absolute;left:520px;top:200px;width:1010px;display:grid;grid-template-columns:1fr 1fr;gap:26px 24px">{vc}</div>''',note='The icon is always one flat colour')
# 6 with the wordmark
def stack(k,fill,ww): return f'<div style="display:grid;justify-items:center;gap:{ww*150/1600:.0f}px">{mk(k,fill,round(ww*(820 if k=="av" else 520)/1600*552/SIZE[k],1))}{word(fill,ww)}</div>'
side=f'<div style="display:flex;align-items:flex-end;gap:24px">{mk("av",INK,48)}<div style="width:1px;height:48px;background:{INK};opacity:.35"></div>{word(INK,280)}</div>'
page(head('With the name','The icon and the wordmark')+f'''
<div style="position:absolute;left:70px;top:200px;width:560px"><div class="card" style="height:480px;background:{SOFT};{BORDER}">{stack('av',INK,380)}</div><div class="nm" style="margin:18px 0 6px">stacked</div><p style="opacity:.85">The standard pairing. Used on tags, paper bags and anywhere tall.</p></div>
<div style="position:absolute;left:660px;top:200px;width:560px"><div class="card" style="height:480px;background:{LG}">{side}</div><div class="nm" style="margin:18px 0 6px">side by side</div><p style="opacity:.85">For wide, low spaces: website header, email footer, shop sign.</p></div>
<div style="position:absolute;left:1250px;top:200px;width:280px"><div class="card" style="height:480px;background:{INK}">{stack('a',IVORY,210)}</div><div class="nm" style="margin:18px 0 6px">short</div><p style="opacity:.85">a. with the name, for small labels.</p></div>
<p style="position:absolute;left:70px;top:852px;width:1000px;font-size:16.5px;opacity:.8">The wordmark itself is not changed. The icon can always appear alone once people know the brand; in the first months, keep the name close to it.</p>''',note='Lockups')
# 7-8 mockups
POS={'bagstreet':'50% 38%','bag':'50% 70%','tag':'50% 66%','box':'62% 44%'}
LAB={'bagstreet':'Shopping bag','bag':'Paper bag with the name','tag':'Swing tag','box':'Gift box'}
for k,title,txt,rules in (('av','av. in use','The main icon on the things a customer takes home.',['One colour only: charcoal on ivory or light grey.','Alone on the front of bags and boxes. With the name on tags and paper bags.','Never wider than half of the surface it sits on.']),
                          ('a','a. in use','The short icon is for small things, but it can also sit alone on packaging as a quieter option.',['Same rules, same colours as av.','Choose one icon for each item. They do not appear together.','Best on anything round or tiny: stickers, seals, buttons.'])):
    ph=''.join(f'<div class="ph" style="width:437px;height:414px"><img src="final/mock/{k}-{b}.jpg" style="object-position:{POS[b]}" alt=""><span>{LAB[b]}</span></div>' for b in ('bagstreet','bag','tag','box'))
    tiles=''.join(f'<div class="card" style="width:122px;height:122px;background:{bg};{bd}">{mk(k,fg,30 if k=="av" else 38)}</div>' for bg,fg,bd in ((LG,INK,''),(SOFT,INK,BORDER),(SOFT,TONE,BORDER),(INK,IVORY,'')))
    page(f'''<div class="mono" style="position:absolute;left:70px;top:62px;opacity:.55">Mockups</div>
<h1 style="position:absolute;left:70px;top:94px;font-size:84px">{title}</h1>
<p style="position:absolute;left:70px;top:206px;width:520px;font-size:21px">{txt}</p>
<ul style="position:absolute;left:70px;top:340px;width:520px">{''.join(f'<li>{r}</li>' for r in rules)}</ul>
<div style="position:absolute;left:70px;top:640px;display:flex;gap:14px">{tiles}</div>
<div style="position:absolute;left:640px;top:62px;display:grid;grid-template-columns:437px 437px;gap:16px">{ph}</div>''',note='Photos are the earlier blank mockups with the final icon placed on them')
# 9 the dot as a language
posts=f'''<div style="display:flex;gap:16px">
<div style="width:204px;height:256px;background:{SOFT};{BORDER}position:relative;padding:22px">{say('new in',36)}<div style="position:absolute;left:22px;bottom:22px">{mk('av',INK,20)}</div></div>
<div style="width:204px;height:256px;background:{INK};position:relative;padding:22px">{say('denim',36,IVORY)}<div style="position:absolute;left:22px;bottom:22px">{mk('av',IVORY,20)}</div></div>
<div style="width:204px;height:256px;background:{LG};position:relative;display:grid;place-items:center">{mk('a',INK,80)}</div></div>'''
hlts=''.join(f'<div style="display:grid;justify-items:center;gap:8px"><div style="width:86px;height:86px;border-radius:50%;background:{bg};display:grid;place-items:center;{bd}">{inner}</div><span class="mono" style="font-size:10.5px;opacity:.6">{n}</span></div>' for n,bg,bd,inner in (
  ('new',LG,'',mk('a',INK,26)),('denim',SOFT,BORDER,say('d',34)),('tops',LG,'',say('t',34)),('sale',INK,'',say('s',34,IVORY)),('reviews',SOFT,BORDER,say('r',34))))
page(head('Beyond the icon','The dot can end any line')+f'''
<p style="position:absolute;left:70px;top:176px;width:640px;font-size:20px;opacity:.85">Short words, lowercase, heavy, closed with the square dot. It makes every headline look like ARVERNA without showing the logo.</p>
<div style="position:absolute;left:70px;top:300px;display:grid;gap:18px">{say('new in',104)}{say('denim',104)}{say('back soon',104)}{say('hebron',104,TONE)}</div>
<div style="position:absolute;left:870px;top:190px">{posts}</div>
<div style="position:absolute;left:870px;top:490px"><div class="mono" style="opacity:.55;margin-bottom:16px">Instagram posts above · story highlight covers below</div><div style="display:flex;gap:26px">{hlts}</div></div>
<div style="position:absolute;left:870px;top:690px;display:flex;gap:22px;align-items:center"><div style="width:120px;height:120px;border-radius:50%;background:{LG};display:grid;place-items:center">{mk('av',INK,26)}</div><div><div class="nm">profile picture</div><p style="opacity:.85;width:420px;font-size:16.5px;margin-top:4px">av. in charcoal on light grey. The file is in the folder, ready to upload.</p></div></div>''',note='A system, not only a logo')
# 10 don'ts
no=[('Do not stretch or squeeze it.',f'<svg viewBox="0 0 {W} 552" preserveAspectRatio="none" style="width:330px;height:62px" fill="{INK}"><use href="#s-av"/></svg>'),
    ('Do not use capital letters.',f'<div class="say" style="font-size:86px;text-transform:uppercase">AV<span class="sq"></span></div>'),
    ('Do not make the dot round.',mk('avr',INK,80)),
    ('Do not outline it.',mk('av',INK,80,attr=f'fill-opacity="0" stroke="{INK}" stroke-width="16"')),
    ('Do not tilt or rotate it.',mk('av',INK,80,extra='transform:rotate(-12deg)')),
    ('Do not add other colours.',f'<svg viewBox="0 0 {W} 552" style="width:{80*W/552:.0f}px;height:80px"><use href="#s-av-a" fill="#D9483B"/><use href="#s-av-v" fill="#3E6FD8"/><use href="#s-av-d" fill="#E8B923"/></svg>')]
nc=''.join(f'<div><div class="card" style="height:250px;background:{SOFT};{BORDER}">{g}<span class="tag" style="left:14px;top:14px;bottom:auto;background:{INK}">No</span></div><p style="margin-top:12px;font-size:17px">{t}</p></div>' for t,g in no)
page(head('Keep it clean','Six things not to do')+f'<div style="position:absolute;left:70px;top:190px;width:1460px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 22px">{nc}</div>',note='Use the files as they are')
# 11 files and next
files=[('final/svg','Vector files of av. and a. in charcoal, ivory and grey. For print, signs, embroidery and any size.'),
       ('final/png','The same as transparent PNG, plus lockups with the wordmark.'),
       ('final/png · profile','Square profile pictures in three versions, and the website tab icon in two sizes.'),
       ('final/mock','The eight mockup photos from this guide.')]
fl=''.join(f'<div style="display:flex;gap:26px;padding:16px 0;border-top:1px solid {INK}33"><span class="mono" style="width:230px;flex:none;padding-top:3px">{a}</span><p style="font-size:17.5px">{b}</p></div>' for a,b in files)
page(f'''<div class="mono" style="position:absolute;left:70px;top:64px;opacity:.65">Files and next step</div>
<div style="position:absolute;left:70px;top:110px">{mk('av',INK,150)}</div>
<div style="position:absolute;left:70px;top:330px;width:860px">{fl}</div>
<div style="position:absolute;left:1010px;top:110px;width:520px"><div class="nm" style="font-size:30px">one thing left</div><p style="margin:12px 0 26px;font-size:19px">Send me the palette letter: A, B, C or D. This guide uses A.</p>
<div class="nm" style="font-size:30px">then</div><p style="margin:12px 0 0;font-size:19px">I update the full brand book and the Instagram templates so everything uses av., a. and the final colours.</p></div>''',bg=LG,note='Thank you')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ARVERNA Final Icon</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>'+css+'</style></head><body>'+SYM+''.join(P)+'</body></html>'
open(OUT,'w').write(html); print('ok',len(P))
