import sys
OUT=sys.argv[1]
C=[('her','HER','The woman is the letter. Her head is the apex, and the arm lifting her skirt draws the crossbar.','#EFE6D8','espresso'),
('a-line','A-LINE','Fashion already owns a letter A: the A-line. Waist at the top, hem swinging at the bottom.','#93755B','oat'),
('together','TOGETHER','Two friends lean in, heads touching, arms linked. The community itself draws the A.','#2B1D17','gloss'),
('alef','ALEF','Latin A and Arabic <span style="font-family:Alexandria">أ</span> in one letter. An alef for the right stem, a hamza for the crossbar.','#84A3C8','oat'),
('stride','STRIDE','Wide-leg jeans mid-step. The front leg kicks out, so the letter is always walking somewhere.','#EFE6D8','espresso'),
('arch','ARCH','A Hebron old-city arch cut into the letter. An A you can walk into.','#EFE6D8','mocha'),
('drape','DRAPE','One ribbon of fabric dropped into a loop. Soft and liquid, the closest to your Pinterest board.','#F2A2BE','espresso'),
('wink','WINK','An A with lashes. Less a logo than a face: a sticker, a mood, a reaction.','#F2A2BE','oat'),
('heart','HEART','Written like lip gloss. The crossbar knots itself into a heart.','#2B1D17','gloss'),
('sparkle','SPARKLE','The new-outfit glow. A four-point shine replaces the hole in the A.','#93755B','oat'),
('hanger','HANGER','The apex curls into a hanger hook. One line, instantly fashion.','#2B1D17','oat'),
('needle','NEEDLE','A needle for one stem, its thread for the other. Made, not just sold.','#EFE6D8','mocha')]
D={c[0]:c for c in C}
css='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#1a1310;font-family:Archivo,sans-serif;color:#2B1D17}
.page{width:1600px;height:1000px;position:relative;overflow:hidden;background:#EFE6D8;page-break-after:always}
.dark{background:#2B1D17;color:#EFE6D8}
.mono{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
h1{font-stretch:125%;font-weight:800;line-height:.95;letter-spacing:-.01em}
.foot{position:absolute;left:70px;right:70px;bottom:36px;display:flex;justify-content:space-between;opacity:.55}
.grid{position:absolute;left:70px;right:70px;top:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 28px}
.card{display:grid;grid-template-columns:230px 1fr;gap:20px;align-items:center}
.card img{width:230px;height:230px;border-radius:26px;display:block;object-fit:cover}
.card b{font-stretch:125%;font-weight:800;font-size:25px;display:block;margin:6px 0 8px}
.card p{font-size:16px;line-height:1.42;opacity:.85}
.pick{display:inline-block;background:#F2A2BE;color:#2B1D17;border-radius:99px;padding:3px 10px;font-size:11px;margin-left:8px;vertical-align:middle}
.av{border-radius:50%;display:grid;place-items:center;flex:none}
.av img{width:58%;height:58%;object-fit:contain}
.box{border-radius:22px;display:grid;place-items:center}
.box img{max-width:74%;max-height:76%}
.col h3{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:500;opacity:.6;margin-bottom:8px}
.col p{font-size:18px;line-height:1.45}
'''
def foot(n,t,dark=False): return f'<div class="foot mono"><span>ARVERNA · the A icon</span><span>{t}</span><span>{n:02d}</span></div>'
P=[]
# cover
strip=''.join(f'<img src="tiles/{k}.jpg" style="width:150px;height:150px;border-radius:20px">' for k in ['a-line','together','her','alef','drape','wink','stride','arch'])
P.append(f'''<section class="page dark"><div class="mono" style="position:absolute;left:70px;top:64px;opacity:.6">Icon exploration · round one</div>
<h1 style="position:absolute;left:70px;top:200px;font-size:118px;width:1250px">One letter.<br>Twelve ways to say <span style="color:#F2A2BE">ARVERNA.</span></h1>
<p style="position:absolute;left:70px;top:560px;width:820px;font-size:22px;line-height:1.5;opacity:.85">The wordmark stays exactly as it is. This is only the icon: a letter A that could not belong to any other brand. Each idea hides something of ARVERNA inside the letter: a garment, a girl, her friends, her city.</p>
<div style="position:absolute;left:70px;bottom:92px;display:flex;gap:18px">{strip}</div>{foot(1,"")}</section>''')
def grid(items,n,title,start):
    cards=''
    for i,k in enumerate(items):
        _,nm,tx,bg,fg=D[k]; pick='<span class="pick mono">finalist</span>' if k in('a-line','together','her') else ''
        cards+=f'<div class="card"><img src="tiles/{k}.jpg" alt=""><div><span class="mono" style="opacity:.55">{start+i:02d}</span><b>{nm}{pick}</b><p>{tx}</p></div></div>'
    return f'<section class="page"><h1 style="position:absolute;left:70px;top:58px;font-size:44px">{title}</h1><div class="grid">{cards}</div>{foot(n,"The twelve")}</section>'
ks=[c[0] for c in C]
P.append(grid(ks[:6],2,'The twelve, part one',1).replace('grid-template-columns:repeat(3,1fr)','').replace('class="grid"','class="grid" style="grid-template-columns:repeat(2,1fr)"'))
P.append(grid(ks[6:],3,'The twelve, part two',7).replace('class="grid"','class="grid" style="grid-template-columns:repeat(2,1fr)"'))
HEX={'espresso':'#2B1D17','oat':'#EFE6D8','mocha':'#93755B','gloss':'#F2A2BE','denim':'#84A3C8'}
def final(k,n,rank,why,watch,use):
    _,nm,tx,bg,fg=D[k]
    avs=''.join(f'<div class="av" style="width:{s}px;height:{s}px;background:{bg}"><img src="marks/{k}-{fg}.png" alt=""></div>' for s in (120,64,36,20))
    return f'''<section class="page"><img src="tiles/{k}.jpg" alt="" style="position:absolute;left:70px;top:70px;width:560px;height:560px;border-radius:36px">
<div style="position:absolute;left:70px;top:662px;width:560px"><div class="mono" style="opacity:.55;margin-bottom:12px">As the Instagram profile picture, down to favicon size</div><div style="display:flex;gap:22px;align-items:center">{avs}</div></div>
<div style="position:absolute;left:690px;top:66px;right:70px"><div class="mono" style="opacity:.55">{rank}</div><h1 style="font-size:76px;margin:10px 0 14px">{nm}</h1><p style="font-size:21px;line-height:1.45;max-width:780px">{tx}</p></div>
<div style="position:absolute;left:690px;top:300px;right:70px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;height:300px">
<div class="box" style="background:#fff8ee;border:1px solid rgba(43,29,23,.12)"><img src="lockups/{k}-espresso.png" alt=""></div>
<div class="box" style="background:#93755B"><img src="lockups/{k}-oat.png" alt=""></div>
<div class="box" style="background:#2B1D17"><img src="lockups/{k}-oat.png" alt=""></div></div>
<div class="mono" style="position:absolute;left:690px;top:612px;opacity:.55">With the wordmark, unchanged</div>
<div style="position:absolute;left:690px;top:668px;right:70px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px">
<div class="col"><h3>Why it is ARVERNA</h3><p>{why}</p></div><div class="col"><h3>Best used for</h3><p>{use}</p></div><div class="col"><h3>Watch out</h3><p>{watch}</p></div></div>{foot(n,"Finalists")}</section>'''
P.append(final('a-line',4,'Finalist one · my pick for the main icon','ARVERNA starts with A, and the A-line is a real cut every customer knows. No other label can claim that link so directly.','Some people may see a flask or a bell before a dress. The final drawing needs a tuned waist and hem.','Everything: profile picture, tags, buttons, embroidery, stamps. It is the simplest, so it survives the smallest sizes.'))
P.append(final('together',5,'Finalist two · the community mark','You asked for a brand that builds a community. This is that idea drawn as a letter: two girls, one A.','At very small sizes the two heads can read as a bow or bear ears. It needs a simplified small version.','Stickers, order inserts, loyalty and referral ("bring a friend"), Stories. It also animates well: the two lean in.'))
P.append(final('her',6,'Finalist three · the most elegant','It puts the customer inside the name. She is literally the first letter of ARVERNA.','The face and the thin arm disappear below about 36 pixels, and a long gown leans evening-wear while you sell denim and street pieces.','Large uses: bag print, box lid, foil on tags, the website hero. Not for tiny icons.'))
P.append(f'''<section class="page dark"><h1 style="position:absolute;left:70px;top:70px;font-size:64px;width:900px">What I would do next</h1>
<div style="position:absolute;left:70px;top:250px;width:880px;display:grid;gap:26px;font-size:21px;line-height:1.45">
<div><b style="color:#F2A2BE">1 · Pick one direction.</b> My recommendation: A-LINE as the main icon, with TOGETHER kept as a community sticker next to it.</div>
<div><b style="color:#F2A2BE">2 · I redraw it as a clean vector.</b> These are concept renders, good for choosing but not final artwork. The chosen one gets redrawn with exact curves, tested at 16 pixels and matched to the weight of the wordmark.</div>
<div><b style="color:#F2A2BE">3 · Roll it out.</b> Profile picture, tags, bags, stickers and the brand book, replacing the earlier icon.</div>
<div style="opacity:.7">You can also mix: tell me "A-LINE but softer", "TOGETHER in oat on mocha", or name any of the twelve to push further.</div></div>
<div style="position:absolute;right:70px;top:120px;display:grid;gap:20px"><img src="tiles/a-line.jpg" style="width:330px;height:330px;border-radius:30px"><img src="tiles/together.jpg" style="width:330px;height:330px;border-radius:30px"></div>{foot(7,"Next")}</section>''')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ARVERNA A Icon</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Alexandria:wght@400;600&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>'+css+'</style></head><body>'+''.join(P)+'</body></html>'
open(OUT,'w').write(html); print('ok',len(P))
