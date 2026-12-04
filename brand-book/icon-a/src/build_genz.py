# Gen Z letter-A icon deck. Usage: [THEME=minimal] [SET=2] python3 build_genz.py <out.html>
import sys, os, hashlib, numpy as np
from PIL import Image
OUT=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(OUT))
MIN=os.environ.get('THEME')=='minimal'; SETN=int(os.environ.get('SET','1')); SET2=SETN>=2; SET3=SETN==3; OFF=12*(SETN-1)
if MIN:   # ivory, light grey and charcoal only
    INK='#2A2A28'; IVORY='#F5F2EC'; LG='#DDDDDA'; GREY='#C6C6C2'; SOFT='#FBFAF7'; TONE='#9C9C98'
    PRE='gm'; PAGE=IVORY
    COV=(LG,INK,INK,TONE)                      # cover bg, text, strip mark, strip alt
    NEW=(LG,INK); OLD=SOFT                     # before/after cards
    SCH=[(LG,INK),(SOFT,INK),(GREY,INK),(GREY,INK),(LG,INK),(SOFT,INK)]
    TILES=((LG,INK),(SOFT,INK),(SOFT,TONE),(INK,IVORY))
    SIDE=((LG,INK),(GREY,INK),(INK,IVORY),(LG,INK))   # big card, two small cards, profile circle
    END=(LG,INK,(SOFT,INK)); ACC=INK; BORDER='border:1px solid rgba(42,42,40,.10);'
    LAB={'bagstreet':'Shopping bag, ivory','bag':'Paper bag, light grey','tag':'Swing tag','box':'Gift box, light grey'}
else:
    INK='#1E1F1A'; IVORY='#F6F1E9'; OLIVE='#666846'; STONE='#D9D3C5'
    PRE='gz'; PAGE=IVORY
    COV=(INK,IVORY,IVORY,STONE)
    NEW=(INK,IVORY); OLD=STONE
    SCH=[(INK,IVORY),(STONE,INK),(OLIVE,IVORY),(OLIVE,IVORY),(INK,IVORY),(STONE,INK)]
    TILES=((INK,IVORY),(OLIVE,IVORY),(STONE,INK),('#FFFFFF',INK))
    SIDE=((INK,IVORY),(OLIVE,IVORY),(STONE,INK),(INK,IVORY))
    END=(OLIVE,IVORY,(INK,IVORY)); ACC=OLIVE; BORDER=''
    LAB={'bagstreet':'Shopping bag, ivory on ink','bag':'Paper bag with the wordmark','tag':'Swing tag','box':'Gift box'}
def art(rel,fill,mx):
    name=hashlib.md5((rel+fill+str(mx)).encode()).hexdigest()[:12]+'.png'; out=os.path.join(HERE,'pal',name)
    if not os.path.exists(out):
        A=Image.open(os.path.join(HERE,rel)).getchannel('A'); A.thumbnail((mx,mx),Image.LANCZOS); w,h=A.size
        rgb=np.zeros((h,w,3),np.uint8); rgb[:]=[int(fill[i:i+2],16) for i in (1,3,5)]
        im=Image.fromarray(rgb).convert('RGBA'); im.putalpha(A); im.save(out,optimize=True)
    return 'pal/'+name
def img(rel,fill,w,h,mx=700,extra=''): return f'<img src="{art(rel,fill,mx)}" style="width:{w}px;height:{h}px;object-fit:contain;display:block;{extra}" alt="">'
def mark(k,fill,s,extra=''): return img(f'marks/gz-{k}-oat.png',fill,s,s,max(120,min(900,s*3)),extra)
def lock(k,fill,w): return img(f'lockups/gz-{k}-oat.png',fill,w,int(w*.62),900)
def word(fill,w): return img('../refresh/assets/word-oat.png',fill,w,int(w*.16),900)
def foot(n,t,c=INK): return f'<div class="foot mono" style="color:{c}"><span>ARVERNA · A icon · {'A + V monogram' if SET3 else 'second set' if SET2 else 'street direction'}</span><span>{t}</span><span>{n:02d}</span></div>'
M=[
('block','BLOCK','The A of your own wordmark, made heavier. The simplest and the hardest to get wrong.'),
('cut','CUT','One diagonal slash replaces the crossbar. Fast and sharp, like a price tag being cut.'),
('dot','DOT','No crossbar. A dot stands between the legs: a full stop, or a person in a doorway.'),
('split','SPLIT','A stencil seam down the middle, like the print on a shipping crate.'),
('varsity','VARSITY','A college-jacket letter. Made for hoodies, caps and patches.'),
('bolt','BOLT','A lightning bolt cut out of a solid A. Energy for drops and new arrivals.'),
('pixel','PIXEL','An 8-bit A built from squares. Gaming and internet culture.'),
('slice','SLICE','Three bands sliding apart, like a glitch or a stack of folded denim.'),
('echo','ECHO','The A with two outlines trailing behind it. Sticker energy.'),
('tape','TAPE','Three strips crossing, like tape on a studio wall. The most streetwear of the set.'),
('lower','LOWERCASE','A small "a" and a square full stop. Quiet and confident.'),
('arv','ARV','A short name in place of a letter, the way Bershka shortens to BSK.'),
]
if SET2:
    M=[
    ('arch','ARCH','A solid A with a doorway cut into it, like the stone arches of old Hebron.'),
    ('link','LINK','The A and the V of ARVERNA sharing one stroke. A monogram, not only a letter.'),
    ('badge','BADGE','The A punched out of a circle. A ready-made stamp, sticker and profile picture.'),
    ('tile','TILE','The A cut out of a square and running off the bottom edge, like a cropped poster.'),
    ('line','LINE','Only the outline, with a solid centre. Light on the page, still bold in shape.'),
    ('rush','RUSH','Leaning forward with a speed line through it. Sporty and fast.'),
    ('label','LABEL','The A inside square brackets, like a size tag or a caption.'),
    ('puff','PUFF','Rounded like a puffer jacket. Friendly without being cute.'),
    ('scan','SCAN','Built from horizontal lines, like a screen or a barcode.'),
    ('at','AT','A small "a" in a ring, a nod to the @ in your Instagram name.'),
    ('plus','PLUS','A plus: the top grade. It can also name things, like A+ denim or A+ basics.'),
    ('grin','GRIN','A wide smile cut through the letter. The friendliest of the set.'),
    ]
if SET3:
    M=[
    ('avzig','ZIG','The A and the V share one thick stroke and become a single block. The cleanest of the set.'),
    ('avfold','FOLD','The same monogram built from strips of tape that cross over and under.'),
    ('avhalf','HALF','A solid A with the V drawn only as an outline: half filled, half open.'),
    ('avmirror','MIRROR','A on top, V underneath as its reflection. Tall and narrow, like a label.'),
    ('avblocks','BLOCKS','Two solid blocks, one pointing up and one pointing down, fitted together.'),
    ('avnest','NEST','A bold A with a small V sitting inside it. You see the A first, then find the V.'),
    ('avline','OUTLINE','Only the outline of the monogram. Made for big prints on shirts and bags.'),
    ('avglitch','GLITCH','The monogram sliced into three bands that slide apart.'),
    ('avtype','SHORT','Simply AV in heavy wide letters like your wordmark, the way Bershka uses BSK.'),
    ('avlow','LOWERCASE','Small letters and a square full stop: av.'),
    ('avtile','TILE','The monogram cut out of a square. A ready-made app icon and woven label.'),
    ('avbadge','BADGE','The monogram cut out of a circle. A ready-made sticker and profile picture.'),
    ]
IDX={k:i for i,(k,_,_) in enumerate(M)}
HEAD="A + V,<br>one icon." if SET3 else "Twelve<br>more A's." if SET2 else "Twelve A's<br>for the<br>street."
COVMARK='avzig' if SET3 else 'link' if SET2 else 'tape'
css='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#111;font-family:Archivo,sans-serif;color:INKC}
.page{width:1600px;height:1000px;position:relative;overflow:hidden;background:PAGEC;page-break-after:always}
.mono{font-family:"IBM Plex Mono",monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
h1{font-stretch:125%;font-weight:900;line-height:.94;letter-spacing:-.015em;text-transform:uppercase}
.foot{position:absolute;left:70px;right:70px;bottom:30px;display:flex;justify-content:space-between;opacity:.55}
.card{border-radius:6px;position:relative;overflow:hidden;display:grid;place-items:center}
.nm{font-stretch:125%;font-weight:900;font-size:22px;text-transform:uppercase;letter-spacing:.01em}
.ph{border-radius:6px;overflow:hidden;position:relative}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph span{position:absolute;left:12px;bottom:10px;font-family:"IBM Plex Mono",monospace;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:rgba(20,20,16,.62);padding:4px 8px;border-radius:3px}
li{list-style:none;padding-left:26px;position:relative;font-size:18px;line-height:1.42;margin-bottom:11px}
li:before{content:"";position:absolute;left:0;top:9px;width:11px;height:11px;background:ACCC}
'''
css=css.replace('INKC',INK).replace('PAGEC',PAGE).replace('ACCC',ACC)
COVTXT=('Twelve ways to join the A and the V of ARVERNA in one bold, street-style icon. Numbered 25 to 36.' if SET3 else 'A second set of bold, unisex A marks, numbered 13 to 24, in the same quiet ivory and light grey. Four alternative palettes are at the end.' if SET2 else 'The same twelve bold A\'s, now in the quietest palette possible: ivory, light grey and one charcoal. Nothing else.' if MIN else 'Heavier, younger and not feminine. Flat, bold letters in the family of Bershka and Pull&amp;Bear, made to be stamped on a bag, a hoodie or a profile picture.')
P=[]
# 1 cover
strip=''.join(f'<div style="width:86px;height:86px;display:grid;place-items:center">{mark(k,COV[2] if i%4 else COV[3],60)}</div>' for i,(k,_,_) in enumerate(M))
P.append(f'''<section class="page" style="background:{COV[0]};color:{COV[1]}">
<div style="position:absolute;left:70px;top:60px">{word(COV[1],230)}</div>
<div class="mono" style="position:absolute;right:70px;top:66px;opacity:.6">{'Brand icon · quiet colours' if MIN else 'Brand icon · new direction'}</div>
<h1 style="position:absolute;left:70px;top:226px;font-size:106px;white-space:nowrap">{HEAD}</h1>
<p style="position:absolute;left:70px;top:{480 if SET2 else 590}px;width:700px;font-size:22px;line-height:1.5;opacity:.82">{COVTXT}</p>
<div style="position:absolute;right:100px;top:200px">{mark(COVMARK,COV[1],450)}</div>
<div style="position:absolute;left:58px;right:58px;bottom:84px;display:flex;justify-content:space-between;border-top:1px solid {COV[1]}33;padding-top:22px">{strip}</div>
{foot(1,'Twelve options',COV[1])}</section>''')
# 2 what changed
old=''.join(f'<div class="card" style="width:206px;height:206px;background:{OLD};{BORDER}">{img(f"marks/{k}-oat.png",INK,116,116)}</div>' for k in ('her','a-line','stride'))
new=''.join(f'<div class="card" style="width:206px;height:206px;background:{NEW[0]}">{mark(k,NEW[1],116)}</div>' for k in ('block','tape','dot'))
rules=[('Heavy and flat','Thick strokes, straight edges, one colour. No curves, no dresses, no hearts.'),
       ('Built from your wordmark','The same wide, bold letter shapes as ARVERNA, so icon and name always look like one brand.'),
       ('Made to be stamped','Each one still reads at 16 pixels: profile picture, zip pull, woven label, sticker.')]
rl=''.join(f'<div style="flex:1;border-top:3px solid {INK};padding-top:18px"><div class="mono" style="opacity:.55">Rule {i+1}</div><div class="nm" style="margin:8px 0 12px;font-size:27px">{a}</div><p style="font-size:20px;line-height:1.45;opacity:.85">{b}</p></div>' for i,(a,b) in enumerate(rules))
P.append(f'''<section class="page">
<div class="mono" style="position:absolute;left:70px;top:64px;opacity:.55">What changed</div>
<h1 style="position:absolute;left:70px;top:104px;font-size:78px">From soft to street.</h1>
<div style="position:absolute;left:70px;top:270px;width:690px"><div class="mono" style="opacity:.55;margin-bottom:16px">Before · soft, figure and dress shapes</div><div style="display:flex;gap:18px;opacity:.75">{old}</div></div>
<div style="position:absolute;left:840px;top:270px;width:690px"><div class="mono" style="opacity:.55;margin-bottom:16px">Now · bold, flat, for anyone</div><div style="display:flex;gap:18px">{new}</div></div>
<div style="position:absolute;left:766px;top:378px;font-size:54px;font-weight:900;color:{ACC}">→</div>
<div style="position:absolute;left:70px;right:70px;top:630px;display:flex;gap:44px">{rl}</div>
{foot(2,'The brief')}</section>''')
if SET2: P.pop()
# 3-4 grids
for g in range(2):
    cells=''
    for j in range(6):
        k,nm,idea=M[g*6+j]; bg,fg=SCH[j]
        cells+=f'''<div><div class="card" style="width:474px;height:250px;background:{bg};{BORDER}">{mark(k,fg,150)}
<div style="position:absolute;right:16px;bottom:14px;display:flex;gap:10px;align-items:flex-end">{mark(k,fg,30)}{mark(k,fg,16)}</div>
<div class="mono" style="position:absolute;left:16px;top:14px;color:{fg};opacity:.6;font-size:11.5px">{OFF+g*6+j+1:02d}</div></div>
<div class="nm" style="margin:12px 0 4px">{nm}</div><p style="font-size:15.5px;line-height:1.4;opacity:.8;width:460px">{idea}</p></div>'''
    P.append(f'''<section class="page">
<div class="mono" style="position:absolute;left:70px;top:58px;opacity:.55">The twelve · {g+1} of 2</div>
<h1 style="position:absolute;left:70px;top:88px;font-size:50px">Options {OFF+g*6+1:02d} to {OFF+g*6+6:02d}</h1>
<div style="position:absolute;left:70px;top:176px;display:grid;grid-template-columns:repeat(3,474px);gap:26px 19px">{cells}</div>
{foot(len(P)+1,'Small copies in each corner show 30 and 16 pixels')}</section>''')
# 5-8 top four
TOP=[('tape','My pick',['Looks hand-built, which is what streetwear labels want right now.','Not symmetrical, so it has attitude without any decoration.','The three strips can land one by one in a reel: an instant logo animation.']),
     ('block','The safe one',['Same letter shapes as the ARVERNA wordmark, so the two always match.','Reads at any size, on any material, in one colour.','Nothing in it can go out of fashion.']),
     ('dot','The clever one',['One small move makes it yours. No other fashion A has the dot.','The dot can travel alone: a full stop after headlines, a button, a sticker.','Reads as a person in a doorway without being cute.']),
     ('slice','The loud one',['Looks like movement: a glitch, or a stack of folded denim.','Each band can take its own colour, or slide for animation.','Needs some size. Under 24 pixels the bands close up, so tiny uses fall back to BLOCK.'])]
if SET2:
    TOP=[('link','My pick',['It is a monogram of your own name, so no other brand can have it.','Three equal strokes: easy to embroider, emboss or cut as a metal tag.','From far away it is one zigzag. Up close it is an A and a V.']),
         ('arch','The one with a story',['Ties the brand to Hebron with no folklore, only a doorway.','The heaviest shape of the set, so it holds on denim patches and rivets.','The arch can become a window for photos in posts and stories.']),
         ('badge','The stamp',['Already a circle, so it drops straight into a profile picture, a sticker or a button.','Works as a seal on tissue paper and boxes.','The plainest idea of the four. It depends on the letter being drawn well.']),
         ('label','The fashion one',['The brackets can hold anything: sizes, prices, dates, the word NEW.','That gives you a whole graphic system, not only an icon.','It is wider than it is tall, so the A gets smaller inside a round profile picture.'])]
if SET3:
    TOP=[('avzig','My pick',['One block, one colour, no small parts. It prints, embroiders and embosses without problems.','Still clear at 16 pixels.','It is the monogram of your own name, so no other brand can have it.']),
         ('avfold','The street one',['Looks hand-made, like tape on a studio wall.','The strips can land one by one in a reel: an instant logo animation.','The thin gaps close up under about 24 pixels, so tiny uses fall back to ZIG.']),
         ('avhalf','The fashion one',['Solid next to outline is a streetwear classic, and it shows the two letters as two different things.','The outline V can be filled with a colour or a photo in campaigns.','The outline is thin, so it needs some size.']),
         ('avmirror','The tall one',['The only vertical option: it fits a zip pull, a neck label and the spine of a box.','Reads top to bottom as A, then V, with no confusion.','In a round profile picture it sits smaller than the others.'])]
POS={'bagstreet':'50% 38%','bag':'50% 70%','tag':'50% 66%','box':'62% 44%'}
for n,(k,tagl,why) in enumerate(TOP):
    _,nm,idea=M[IDX[k]]
    ph=''.join(f'<div class="ph" style="width:437px;height:414px"><img src="mock/{PRE}-{k}-{b}.jpg" style="object-position:{POS[b]}" alt=""><span>{LAB[b]}</span></div>' for b in ('bagstreet','bag','tag','box'))
    tiles=''.join(f'<div class="card" style="width:112px;height:112px;background:{bg};{BORDER}">{mark(k,fg,62)}</div>' for bg,fg in TILES)
    sizes=''.join(f'<div style="display:grid;gap:6px;justify-items:center">{mark(k,INK,s)}<span class="mono" style="font-size:10px;opacity:.5">{s}</span></div>' for s in (48,32,24,16))
    P.append(f'''<section class="page">
<div class="mono" style="position:absolute;left:70px;top:62px;opacity:.55">Option {IDX[k]+1+OFF:02d} · {tagl}</div>
<h1 style="position:absolute;left:70px;top:94px;font-size:96px">{nm}</h1>
<p style="position:absolute;left:70px;top:212px;width:520px;font-size:21px;line-height:1.45">{idea}</p>
<ul style="position:absolute;left:70px;top:336px;width:520px">{''.join(f'<li>{w}</li>' for w in why)}</ul>
<div style="position:absolute;left:70px;top:604px;display:flex;gap:14px">{tiles}</div>
<div style="position:absolute;left:70px;top:752px;display:flex;gap:26px;align-items:flex-end">{sizes}
<div style="margin-left:34px;border-left:1px solid rgba(30,31,26,.2);padding-left:34px">{lock(k,INK,190)}</div></div>
<div style="position:absolute;left:640px;top:62px;display:grid;grid-template-columns:437px 437px;gap:16px">{ph}</div>
{foot(len(P)+1,'Finalist '+str(n+1)+' of 4')}</section>''')
# 9 side by side
cols=''
for k,tagl,_ in TOP:
    _,nm,_i=M[IDX[k]]
    cols+=f'''<div style="display:grid;gap:14px;width:347px">
<div class="card" style="height:270px;background:{SIDE[0][0]}">{mark(k,SIDE[0][1],140)}</div>
<div style="display:flex;gap:14px"><div class="card" style="flex:1;height:166px;background:{SIDE[1][0]}">{mark(k,SIDE[1][1],82)}</div><div class="card" style="flex:1;height:166px;background:{SIDE[2][0]}">{mark(k,SIDE[2][1],82)}</div></div>
<div class="card" style="height:172px;background:#FFFDF8;border:1px solid rgba(30,31,26,.12)">{lock(k,INK,210)}</div>
<div style="display:flex;gap:16px;align-items:center;margin-top:4px"><div style="width:74px;height:74px;border-radius:50%;background:{SIDE[3][0]};display:grid;place-items:center">{mark(k,SIDE[3][1],40)}</div><div style="width:44px;height:44px;border-radius:50%;background:{SIDE[3][0]};display:grid;place-items:center">{mark(k,SIDE[3][1],24)}</div>
<div><div class="nm" style="font-size:20px">{IDX[k]+1+OFF:02d} {nm}</div><div class="mono" style="font-size:11px;opacity:.55;margin-top:3px">{tagl}</div></div></div></div>'''
P.append(f'''<section class="page">
<div class="mono" style="position:absolute;left:70px;top:58px;opacity:.55">Side by side</div>
<h1 style="position:absolute;left:70px;top:88px;font-size:50px">The four finalists, same test.</h1>
<div style="position:absolute;left:70px;top:176px;display:flex;gap:24px">{cols}</div>
{foot(len(P)+1,'Circles show the Instagram profile picture at two sizes')}</section>''')
if MIN:
    sw=[('Ivory',IVORY,'The base. Backgrounds, bags, boxes, the website.',INK,'60%'),('Light grey',LG,'The second surface. Cards, packaging, tissue paper.',INK,'25%'),('Grey',GREY,'Small details only. Lines, labels, quiet text.',INK,'10%'),('Charcoal',INK,'The icon and the text. Never a big area.',IVORY,'5%')]
    cols=''.join(f'<div style="flex:{fl};background:{hx};color:{fg};padding:26px 24px;display:flex;flex-direction:column;justify-content:space-between;{BORDER}"><span class="mono" style="opacity:.6">{sh} of the brand</span><div><div class="nm" style="font-size:30px">{n}</div><div class="mono" style="margin:8px 0 12px">{hx}</div><p style="font-size:17px;line-height:1.45;opacity:.85;max-width:300px">{r}</p></div></div>' for (n,hx,r,fg,sh),fl in zip(sw,(6,3.6,2.6,2.6)))
    P.append(f'''<section class="page">
<div class="mono" style="position:absolute;left:70px;top:58px;opacity:.55">The colours</div>
<h1 style="position:absolute;left:70px;top:88px;font-size:50px">Ivory, light grey, one dark.</h1>
<p style="position:absolute;left:70px;top:160px;width:900px;font-size:20px;line-height:1.5;opacity:.82">Three quiet tones and a single charcoal for the icon and the words. No accent colour, so the clothes and the photos bring the colour.</p>
<div style="position:absolute;left:70px;right:70px;top:270px;height:440px;display:flex;gap:12px">{cols}</div>
<div style="position:absolute;left:70px;right:70px;top:748px;display:flex;gap:14px;align-items:center">
<div class="card" style="width:150px;height:150px;background:{LG}">{mark('tape',INK,84)}</div><div class="card" style="width:150px;height:150px;background:{SOFT};{BORDER}">{mark('tape',TONE,84)}</div><div class="card" style="width:150px;height:150px;background:{GREY}">{mark('tape',SOFT,84)}</div><div class="card" style="width:150px;height:150px;background:{INK}">{mark('tape',IVORY,84)}</div>
<p style="margin-left:26px;font-size:17px;line-height:1.5;opacity:.82;width:560px">The four ways the icon may appear: charcoal on grey for every day, grey on white and white on grey for a tone-on-tone print or embossing, and ivory on charcoal only when a dark version is needed.</p></div>
{foot(len(P)+1,'Four tones')}</section>''')
if SET2:
    P.pop()
    PALS=[('A','Ivory and light grey','Neutral. The one used in this file.',[('Ivory','#F5F2EC'),('Light grey','#DDDDDA'),('Grey','#C6C6C2'),('Charcoal','#2A2A28')]),
          ('B','Bone and greige','Warmer. Closer to linen, sand and stone.',[('Bone','#F4EFE6'),('Greige','#DDD6CA'),('Taupe','#BDB4A6'),('Soft black','#2B2724')]),
          ('C','Paper and silver','Cooler. Cleaner and a little more technical.',[('Paper','#F4F4F2'),('Silver','#DADDE0'),('Steel','#B5BABF'),('Graphite','#23262A')]),
          ('D','Cloud','The lightest. Almost white, with a softer dark.',[('White','#FAFAF8'),('Fog','#E9E9E6'),('Ash','#D2D2CE'),('Slate','#3C3C3A')])]
    cols=''
    for L,nm,mood,sw in PALS:
        dk=sw[3][1]; rows=''.join(f'<div style="height:70px;background:{hx};color:{sw[0][1] if j==3 else dk};display:flex;justify-content:space-between;align-items:center;padding:0 16px;{BORDER if j==0 else ""}"><b style="font-stretch:125%;font-weight:800;font-size:16px">{n}</b><span class="mono" style="font-size:12px">{hx}</span></div>' for j,(n,hx) in enumerate(sw))
        cols+=f'''<div style="width:350px"><div style="display:flex;gap:12px;align-items:baseline;margin-bottom:12px"><span class="nm" style="font-size:34px">{L}</span><span class="nm" style="font-size:17px">{nm}</span></div>
<div style="display:flex;height:250px"><div class="card" style="flex:1.35;border-radius:6px 0 0 6px;background:{sw[1][1]}">{mark(COVMARK,dk,120)}</div><div class="card" style="flex:1;border-radius:0 6px 6px 0;background:{sw[0][1]};{BORDER}">{mark(COVMARK,sw[2][1],80)}</div></div>
<div style="margin-top:12px;border-radius:6px;overflow:hidden">{rows}</div><p style="font-size:16.5px;line-height:1.45;opacity:.82;margin-top:14px">{mood}</p></div>'''
    P.append(f'''<section class="page">
<div class="mono" style="position:absolute;left:70px;top:58px;opacity:.55">The colours</div>
<h1 style="position:absolute;left:70px;top:88px;font-size:50px">Four quiet palettes.</h1>
<p style="position:absolute;left:70px;top:160px;width:980px;font-size:20px;line-height:1.5;opacity:.82">All four are an ivory, two greys and one dark, with no accent colour. They differ only in temperature: neutral, warmer, cooler, lighter.</p>
<div style="position:absolute;left:70px;top:262px;display:flex;gap:20px">{cols}</div>
{foot(len(P)+1,'Pick A, B, C or D')}</section>''')
# 10 next
steps=[('Pick an icon',('Send me a number. This file is 25 to 36. Anything from the earlier files, 01 to 24, is still fine too.' if SET3 else 'Send me a number. This file is 13 to 24 and the first file was 01 to 12, so any of the 24 is fine.' if SET2 else 'Send me a number from 01 to 12. You can also ask for a mix, for example the DOT idea in the VARSITY style.')),
       ('Pick a palette' if SET2 else 'Confirm the colours' if MIN else 'Pick the olive',('Send me a letter: A, B, C or D from the page before this one.' if SET2 else 'Tell me if this ivory and light grey palette is the one. I can make it a touch warmer or cooler if you want.' if MIN else 'Colours here use Olive Stone, the one you liked. The six olive options are still open, so send me the number you want.')),
       ('I finish it','Final logo files in every colour and format, new mockups, profile pictures, and the brand book updated to match.')]
st=''.join(f'<div style="flex:1;border-top:3px solid {END[1]};padding-top:18px"><div class="mono" style="opacity:.55">Step {i+1}</div><div class="nm" style="margin:8px 0 10px;font-size:27px">{a}</div><p style="font-size:18px;line-height:1.5;opacity:.85">{b}</p></div>' for i,(a,b) in enumerate(steps))
P.append(f'''<section class="page" style="background:{END[0]};color:{END[1]}">
<div class="mono" style="position:absolute;left:70px;top:64px;opacity:.65">Next step</div>
<h1 style="position:absolute;left:70px;top:104px;font-size:96px;width:1100px">Pick one.<br>I'll finish it.</h1>
<div style="position:absolute;right:80px;top:70px;display:grid;grid-template-columns:repeat(2,120px);gap:14px">{''.join(f'<div class="card" style="width:120px;height:120px;background:{END[2][0]}">{mark(k,END[2][1],66)}</div>' for k,_,_ in TOP)}</div>
<div style="position:absolute;left:70px;right:70px;top:470px;display:flex;gap:44px">{st}</div>
<p style="position:absolute;left:70px;top:790px;width:1100px;font-size:17px;line-height:1.5;opacity:.8">All twelve are real vector drawings, not AI pictures, so they are already sharp at any size. The photos are the same blank mockups as before with the new icon placed on them.</p>
{foot(len(P)+1,'Thank you',END[1])}</section>''')
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>ARVERNA A Icon, street direction</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap"><style>'+css+'</style></head><body>'+''.join(P)+'</body></html>'
open(OUT,'w').write(html); print('ok',len(P))
