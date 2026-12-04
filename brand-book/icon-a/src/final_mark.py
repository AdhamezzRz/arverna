# Final lowercase icons "av." and "a." as true vector paths.
# Letters: Archivo (open licence), width 125, weight 900, outlines in final_glyphs.json. Spacing and the square dot are custom.
# Usage: python3 final_mark.py <svgdir> <render.html>
import sys, os, json
G=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'final_glyphs.json')))
DOT=206; H=552                                   # dot side = one unit; 540 x-height zone + 12 overshoot
def body(kind,round_dot=False):
    a=f'<path transform="translate(-30 0)" d="{G["a"]["d"]}"/>'
    if kind=='av': vx=788; dx=vx+650; mid=f'<path transform="translate({vx} 0)" d="{G["v"]["d"]}"/>'
    else: dx=826; mid=''
    dot=f'<circle cx="{dx+DOT/2}" cy="{DOT/2}" r="{DOT/2}"/>' if round_dot else f'<rect x="{dx}" y="0" width="{DOT}" height="{DOT}"/>'
    return dx+DOT, f'<g transform="translate(0 540) scale(1 -1)">{a}{mid}{dot}</g>'
SIZE={k:body(k)[0] for k in ('av','a')}           # widths: av 1644, a 1032
COL={'charcoal':'#2A2A28','ivory':'#F5F2EC','grey':'#C6C6C2','white':'#FFFFFF'}
if __name__=='__main__':
    SVGDIR,HTML=sys.argv[1:3]; h='<!doctype html><html><body style="margin:0;background:transparent">'
    for k in ('av','a'):
        W,b=body(k)
        for cn,cv in COL.items():
            if cn=='white': continue
            open(f'{SVGDIR}/ARVERNA-{k}-{cn}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="{cv}">{b}</svg>')
        h+=f'<svg id="m-{k}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="#fff" style="display:block;width:{W*2}px;height:{H*2}px">{b}</svg>'
    open(HTML,'w').write(h+'</body></html>'); print(SIZE)
