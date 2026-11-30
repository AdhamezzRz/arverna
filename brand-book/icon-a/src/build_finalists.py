import sys
OUT=sys.argv[1]
HEX={'espresso':'#2B1D17','oat':'#EFE6D8','mocha':'#93755B','gloss':'#F2A2BE','denim':'#84A3C8','silver':'#C5C7CA','beige':'#E3D5BF','ivory':'#F6F1E9'}
IC={
'her':dict(n='HER',line='She is the first letter.',bg='#E3D5BF',fg='espresso',
 idea='Every brand says the customer comes first. Here she literally does: she is the first letter of the name. It is the moment in front of the mirror, when the outfit works and she turns to see it move.',
 read=['Her head is the peak of the A.','Her arm, lifting the skirt, draws the crossbar.','The dress falling to the floor makes the two legs.'],
 good='The most elegant and the most emotional of the three. Beautiful when it is large.',
 watch='Her face and thin arm fade at small sizes, and a gown reads as evening wear while you sell denim and everyday pieces.',
 use='Bags, boxes, tags, the website banner.'),
'a-line':dict(n='A-LINE',line='The cut that shares our initial.',bg='#2B1D17',fg='silver',
 idea='Fashion already has a letter A. The A-line, fitted at the waist and flaring to the hem, has carried that name since Dior\'s 1955 collection. ARVERNA starts with the same letter, so the icon is both at once: our initial and a dress.',
 read=['The rounded top is the bodice.','The pinch below it is the waist.','The hem swings to one side, because she is moving.'],
 good='The simplest and boldest. It still reads on a button, a zip pull or a 16-pixel browser tab.',
 watch='A few people may see a flask or a bell first. The final drawing should sharpen the waist and hem to prevent that.',
 use='Everything, from the profile picture to embroidery.'),
'stride':dict(n='STRIDE',line='Always walking somewhere.',bg='#C5C7CA',fg='espresso',
 idea='Wide-leg jeans caught mid-step. The flat top is the waistband, the gap is the space between two legs, and the front leg kicks out. It is the ARVERNA girl seen from the street: on her way, not posing.',
 read=['The flat top is the waistband.','The tall gap is the space between her legs.','The right leg flares forward: one step.'],
 good='It reads as an A before anything else, and its weight sits closest to the bold wordmark.',
 watch='The jeans idea is the quietest of the three. Without the story, some will only see a stylish letter A.',
 use='Denim: leather patches, rivets, woven labels, tags.')}
css='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#1a1310;font-family:Archivo,sans-serif;color:#2B1D17}
.page{width:1600px;height:1000px;position:relative;overflow:hidden;background:#F6F1E9;page-break-after:always}
.dark{background:#2B1D17;color:#F6F1E9}
.mono{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
h1{font-stretch:125%;font-weight:800;line-height:.95;letter-spacing:-.01em}
.foot{position:absolute;left:70px;right:70px;bottom:34px;display:flex;justify-content:space-between;opacity:.55}
.av{border-radius:50%;display:grid;place-items:center;flex:none}
.av img{width:58%;height:58%;object-fit:contain}
.box{border-radius:22px;display:grid;place-items:center}
.box img{max-width:72%;max-height:74%}
.lab{font-family:"IBM Plex Mono",monospace;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6;margin-bottom:8px}
.ph{border-radius:20px;overflow:hidden;position:relative}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph span{position:absolute;left:14px;bottom:12px;background:rgba(43,29,23,.72);color:#F6F1E9;border-radius:99px;padding:5px 12px;font-family:"IBM Plex Mono",monospace;font-size:11px;letter-spacing:.12em;text-transform:uppercase}
ol{list-style:none;display:grid;gap:10px;counter-reset:n}
ol li{counter-increment:n;display:grid;grid-template-columns:30px 1fr;font-size:18px;line-height:1.4}
ol li:before{content:counter(n);width:22px;height:22px;border-radius:50%;background:#2B1D17;color:#F6F1E9;font-size:12px;font-weight:700;display:grid;place-items:center;margin-top:2px}
td,th{padding:13px 16px;text-align:left;font-size:17px;border-bottom:1px solid rgba(43,29,23,.14)}
th{font-family:"IBM Plex Mono",monospace;font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:500;opacity:.65}
.s{display:inline-block;border-radius:99px;padding:3px 12px;font-size:14px;font-weight:600}
.s3{background:#2B1D17;color:#F6F1E9}.s2{background:#93755B;color:#F6F1E9}.s1{border:1px solid rgba(43,29,23,.4)}
'''
def foot(n,t): return f'<div class="foot mono"><span>ARVERNA · the A icon · finalists</span><span>{t}</span><span>{n:02d}</span></div>'
def avs(k,sizes=(120,64,36,20)):
    d=IC[k]; return ''.join(f'<div class="av" style="width:{s}px;height:{s}px;background:{d["bg"]};{"border:1px solid rgba(43,29,23,.15)" if d["bg"]!="#2B1D17" else ""}"><img src="marks/{k}-{d["fg"]}.png" alt=""></div>' for s in sizes)
P=[]
tiles=''.join(f'<div style="display:grid;gap:14px"><img src="tiles2/{k}.jpg" style="width:330px;height:330px;border-radius:30px;display:block"><div><b style="font-stretch:125%;font-weight:800;font-size:26px">{IC[k]["n"]}</b><div style="opacity:.75;font-size:17px;margin-top:4px">{IC[k]["line"]}</div></div></div>' for k in IC)
P.append(f'''<section class="page dark"><div class="mono" style="position:absolute;left:70px;top:60px;opacity:.6">The A icon · your three picks</div>
<h1 style="position:absolute;left:70px;top:120px;font-size:92px">Three finalists.</h1>
<p style="position:absolute;left:70px;top:236px;width:900px;font-size:21px;line-height:1.5;opacity:.85">The idea behind each one, how it looks with the ARVERNA wordmark, how it sits on real packaging, and the final colour palette, now led by silver and beige.</p>
<div style="position:absolute;left:70px;top:410px;display:flex;gap:40px">{tiles}</div>{foot(1,"")}</section>''')
n=2
for k,d in IC.items():
    steps=''.join(f'<li><span>{t}</span></li>' for t in d['read'])
    P.append(f'''<section class="page"><img src="tiles2/{k}.jpg" alt="" style="position:absolute;left:70px;top:66px;width:520px;height:520px;border-radius:34px">
<div style="position:absolute;left:70px;top:612px;width:520px"><div class="lab">Profile picture down to browser-tab size</div><div style="display:flex;gap:20px;align-items:center">{avs(k)}</div></div>
<div style="position:absolute;left:70px;top:786px;width:520px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;height:120px">
<div class="box" style="background:#E3D5BF;border-radius:14px"><img src="lockups/{k}-espresso.png"></div><div class="box" style="background:#C5C7CA;border-radius:14px"><img src="lockups/{k}-espresso.png"></div><div class="box" style="background:#2B1D17;border-radius:14px"><img src="lockups/{k}-silver.png"></div></div>
<div style="position:absolute;left:650px;top:62px;right:70px"><div class="mono" style="opacity:.55">Finalist · the idea</div><h1 style="font-size:84px;margin:8px 0 6px">{d['n']}</h1>
<div style="font-stretch:125%;font-weight:700;font-size:30px;color:#93755B;margin-bottom:22px">{d['line']}</div><p style="font-size:20.5px;line-height:1.5">{d['idea']}</p></div>
<div style="position:absolute;left:650px;top:400px;width:420px"><div class="lab">How to read it</div><ol>{steps}</ol></div>
<div style="position:absolute;left:1110px;top:400px;right:70px;display:grid;gap:20px">
<div><div class="lab">Where it wins</div><p style="font-size:17.5px;line-height:1.42">{d['good']}</p></div>
<div><div class="lab">Watch out</div><p style="font-size:17.5px;line-height:1.42">{d['watch']}</p></div>
<div><div class="lab">Best on</div><p style="font-size:17.5px;line-height:1.42">{d['use']}</p></div></div>{foot(n,d['n'])}</section>''')
    n+=1
    ph=lambda b,l,w,h:f'<div class="ph" style="width:{w}px;height:{h}px"><img src="mock/{k}-{b}.jpg"><span>{l}</span></div>'
    hl=''.join(f'<div style="display:grid;gap:5px;justify-items:center;font-size:11px;color:#2B1D17"><div style="width:52px;height:52px;border-radius:50%;background:{c};border:1px solid rgba(43,29,23,.15);display:grid;place-items:center"><img src="marks/{k}-{f}.png" style="width:44%;height:44%;object-fit:contain"></div>{t}</div>' for c,f,t in [('#E3D5BF','espresso','New in'),('#C5C7CA','espresso','Denim'),('#2B1D17','silver','Reviews'),('#93755B','beige','Sizing'),('#F2A2BE','espresso','Sale')])
    P.append(f'''<section class="page"><div style="position:absolute;left:70px;top:54px;right:70px;display:flex;justify-content:space-between;align-items:baseline"><h1 style="font-size:46px">{d['n']} in the real world</h1><span class="mono" style="opacity:.55">Exact icon placed on photos</span></div>
<div style="position:absolute;left:70px;top:130px;display:flex;gap:20px">{ph('bagstreet','On the street',350,437)}{ph('bag','Shopping bag',350,437)}{ph('tag','Hang tag',350,437)}{ph('box','Gift box',350,437)}</div>
<div style="position:absolute;left:70px;top:590px;display:flex;gap:20px">{ph('seal','Sticker seal',350,330)}
<div style="width:720px;height:330px;background:#fffdf9;border-radius:20px;border:1px solid rgba(43,29,23,.12);padding:26px 30px;font-family:-apple-system,Helvetica,Arial,sans-serif">
<div style="display:flex;gap:30px;align-items:center">{avs(k,(104,))}<div style="flex:1"><div style="font-weight:700;font-size:20px">arvernacom</div><div style="margin-top:10px;font-size:14.5px;line-height:1.4"><b>ARVERNA</b><br>Women's fashion from Hebron · arvernaps.com</div></div></div>
<div style="display:flex;gap:26px;margin-top:26px">{hl}</div></div>
<div style="width:350px;height:330px;border-radius:20px;background:{d['bg']};{"border:1px solid rgba(43,29,23,.15);" if d['bg']!='#2B1D17' else ''}display:grid;place-items:center"><img src="lockups/{k}-{d['fg']}.png" style="width:66%"></div></div>{foot(n,d['n']+" · mockups")}</section>''')
    n+=1
# comparison
S={3:'<span class="s s3">Strong</span>',2:'<span class="s s2">Good</span>',1:'<span class="s s1">Weak</span>'}
rows=[('Reads as an A at a glance',2,2,3),('Still clear when tiny',1,3,3),('Feels feminine',3,3,2),('Sits well with the bold wordmark',1,2,3),('Tells a story on its own',3,3,1)]
head=''.join(f'<th style="text-align:center;opacity:1"><div style="display:grid;justify-items:center;gap:10px">{avs(k,(92,))}<b style="font-family:Archivo;font-stretch:125%;font-weight:800;font-size:22px;letter-spacing:0;opacity:1;color:#2B1D17">{IC[k]["n"]}</b></div></th>' for k in IC)
body=''.join(f'<tr><td>{r[0]}</td>'+''.join(f'<td style="text-align:center">{S[v]}</td>' for v in r[1:])+'</tr>' for r in rows)
P.append(f'''<section class="page"><h1 style="position:absolute;left:70px;top:58px;font-size:52px">Side by side</h1>
<p style="position:absolute;left:70px;top:128px;width:900px;font-size:19px;line-height:1.45;opacity:.8">My own read of the three, judged from the tests on the previous pages. These are opinions, not measurements.</p>
<table style="position:absolute;left:70px;top:210px;width:1460px;border-collapse:collapse"><tr><th style="width:38%"></th>{head}</tr>{body}</table>
<div style="position:absolute;left:70px;top:760px;right:70px;background:#2B1D17;color:#F6F1E9;border-radius:22px;padding:26px 32px;display:grid;grid-template-columns:300px 1fr;gap:30px;align-items:center"><b style="font-stretch:125%;font-weight:800;font-size:23px;color:#C5C7CA">My recommendation</b><p style="font-size:19px;line-height:1.45">A-LINE as the one main icon. It has a real idea and survives every size. Keep HER as a large illustration for bags and boxes only, and STRIDE as the stamp for the denim line. One icon leads; the other two never replace it.</p></div>{foot(n,"Compare")}</section>''')
n+=1
# palette
def sw(name,hx,role,share,fg,w,bgcss=None):
    return f'<div style="flex:{w};background:{bgcss or hx};color:{fg};padding:24px 24px 22px;display:flex;flex-direction:column;justify-content:space-between"><div class="mono" style="opacity:.8">{share}</div><div><b style="font-stretch:125%;font-weight:800;font-size:28px;display:block">{name}</b><div class="mono" style="margin:6px 0 10px">{hx}</div><div style="font-size:15.5px;line-height:1.4">{role}</div></div></div>'
SILV='linear-gradient(125deg,#E6E7E9 0%,#BFC2C6 38%,#DADCDE 55%,#A9ADB2 100%)'
core=sw('Beige','#E3D5BF','The lead colour. Backgrounds, tags, tissue, posts.','About 45%','#2B1D17',4.2)+sw('Silver','#C5C7CA','The signature. Foil on bags and boxes, hardware, highlights. On screen a flat cool grey.','About 20%','#2B1D17',3,SILV)+sw('Ivory','#F6F1E9','Breathing room: website and page backgrounds.','About 15%','#2B1D17',2.2)+sw('Espresso','#2B1D17','Text, the icon and the wordmark.','About 10%','#F6F1E9',2)
acc=sw('Mocha','#93755B','The brown of your wordmark. Boxes, bags, warm blocks.','Support','#F6F1E9',1)+sw('Washed denim','#84A3C8','Denim drops, sizing guides.','Accent','#2B1D17',1)+sw('Gloss','#F2A2BE','Sale, new-in, community.','Accent','#2B1D17',1)
combos=''.join(f'<div style="display:grid;gap:6px;justify-items:center;font-size:12.5px"><div class="av" style="width:78px;height:78px;background:{HEX[b]};border:1px solid rgba(43,29,23,.14)"><img src="marks/a-line-{f}.png"></div>{lab}</div>' for b,f,lab in [('beige','espresso','best'),('ivory','espresso','best'),('espresso','silver','best'),('silver','espresso','best'),('mocha','ivory','large only'),('beige','silver','foil only')])
P.append(f'''<section class="page"><h1 style="position:absolute;left:70px;top:58px;font-size:52px">The final colour palette</h1>
<p style="position:absolute;left:70px;top:128px;width:1000px;font-size:19px;line-height:1.45;opacity:.8">Silver and beige lead, as you asked. Ivory gives them air, espresso keeps everything readable, and three supporting colours appear in small amounts.</p>
<div class="lab" style="position:absolute;left:70px;top:204px">Core</div>
<div style="position:absolute;left:70px;top:232px;width:1460px;height:290px;display:flex;border-radius:24px;overflow:hidden;border:1px solid rgba(43,29,23,.16)">{core}</div>
<div class="lab" style="position:absolute;left:70px;top:552px">Supporting, about 10% together</div>
<div style="position:absolute;left:70px;top:580px;width:760px;height:230px;display:flex;border-radius:24px;overflow:hidden">{acc}</div>
<div style="position:absolute;left:880px;top:552px;right:70px"><div class="lab">How the icon may be coloured</div><div style="display:flex;gap:16px;margin:6px 0 20px">{combos}</div>
<div style="display:grid;gap:8px;font-size:16.5px;line-height:1.4"><div><b>Silver needs a dark ground on screen.</b> Flat silver on beige is almost invisible, so online the silver icon sits on espresso.</div><div><b>In print, silver is real foil or metallic ink</b> (Pantone 877 C). Foil reflects light, so it works on beige and mocha too.</div><div><b>Text</b> is always espresso on beige or ivory, or ivory on espresso.</div></div></div>{foot(n,"Colour")}</section>''')
n+=1
P.append(f'''<section class="page dark"><h1 style="position:absolute;left:70px;top:70px;font-size:64px">Next step</h1>
<div style="position:absolute;left:70px;top:230px;width:860px;display:grid;gap:26px;font-size:21px;line-height:1.45">
<div><b style="color:#C5C7CA">1 · Tell me your pick.</b> One of the three, or the split I suggested: A-LINE as the main icon, HER for large packaging, STRIDE for denim.</div>
<div><b style="color:#C5C7CA">2 · I redraw it as final artwork.</b> The icons here are concept renders. The chosen one is redrawn as a clean vector with exact curves, so a printer or embroiderer can use it at any size.</div>
<div><b style="color:#C5C7CA">3 · I update everything.</b> Logo files, profile picture, packaging and the brand book.</div>
<div style="opacity:.7">The packaging photos are mock-ups from earlier in this project with the icon placed on them. They show scale and feel, not a finished print.</div></div>
<div style="position:absolute;right:70px;top:110px;display:grid;gap:18px">{''.join(f'<img src="tiles2/{k}.jpg" style="width:240px;height:240px;border-radius:26px">' for k in IC)}</div>{foot(n,"Next")}</section>''')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ARVERNA A Icon Finalists</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>'+css+'</style></head><body>'+''.join(P)+'</body></html>'
open(OUT,'w').write(html); print('ok',len(P))
