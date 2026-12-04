# Gen Z letter-A marks drawn as vectors. Each mark is SVG mask content: white = ink, black = cut away.
import sys, os
OUT=sys.argv[1]; SVGDIR=sys.argv[2]
A_FULL='M6 176 L70 24 L130 24 L194 176 L138 176 L128 150 L72 150 L62 176 Z M87 116 L113 116 L100 78 Z'
A_SOLID='M6 176 L70 24 L130 24 L194 176 L138 176 L124 140 L76 140 L62 176 Z'
A_OUT='M6 176 L70 24 L130 24 L194 176 L138 176 L128 150 L72 150 L62 176 Z'
W='fill="#fff"'; K='fill="#000"'
pix=''.join(f'<rect x="{16+24*c}" y="{16+24*r}" width="24.4" height="24.4" {W}/>' for r,row in enumerate(['..XXX..','.XXXXX.','XX...XX','XX...XX','XXXXXXX','XX...XX','XX...XX']) for c,ch in enumerate(row) if ch=='X')
VARS='M6 176 L6 150 L24 150 L64 42 L50 42 L50 24 L150 24 L150 42 L136 42 L176 150 L194 150 L194 176 L115 176 L115 150 L130 150 L123 130 L77 130 L70 150 L85 150 L85 176 Z M87 106 L113 106 L100 66 Z'
M={
'block':f'<path fill-rule="evenodd" d="{A_FULL}" {W}/>',
'cut':f'<path d="{A_SOLID}" {W}/><path d="M-10 132 L210 78" stroke="#000" stroke-width="15"/>',
'dot':f'<path d="M8 176 L72 24 L128 24 L192 176 L136 176 L100 88 L64 176 Z" {W}/><circle cx="100" cy="157" r="19" {W}/>',
'split':f'<path fill-rule="evenodd" d="{A_FULL}" {W}/><rect x="95" y="10" width="10" height="180" {K}/>',
'varsity':f'<g transform="translate(100 100) scale(.86) translate(-100 -100)"><path d="{VARS}" fill="none" stroke="#fff" stroke-width="30" stroke-linejoin="miter"/><path d="{VARS}" fill="#000" stroke="#000" stroke-width="15" stroke-linejoin="miter"/><path fill-rule="evenodd" d="{VARS}" {W}/></g>',
'bolt':f'<path d="{A_SOLID}" {W}/><path d="M114 44 L78 102 L98 102 L86 136 L124 80 L104 80 Z" {K}/>',
'pixel':pix,
'slice':f'<defs><clipPath id="s1"><rect x="-30" y="0" width="260" height="70"/></clipPath><clipPath id="s2"><rect x="-30" y="77" width="260" height="46"/></clipPath><clipPath id="s3"><rect x="-30" y="130" width="260" height="70"/></clipPath></defs><g transform="translate(100 100) scale(.9) translate(-100 -100)"><g clip-path="url(#s1)"><path transform="translate(12 0)" fill-rule="evenodd" d="{A_FULL}" {W}/></g><g clip-path="url(#s2)"><path transform="translate(-12 0)" fill-rule="evenodd" d="{A_FULL}" {W}/></g><g clip-path="url(#s3)"><path transform="translate(12 0)" fill-rule="evenodd" d="{A_FULL}" {W}/></g></g>',
'echo':f'<g transform="translate(100 100) scale(.8) translate(-100 -100)"><path transform="translate(26 -26)" d="{A_OUT}" fill="none" stroke="#fff" stroke-width="9"/><path transform="translate(0 0)" d="{A_OUT}" fill="#000" stroke="#000" stroke-width="9"/><path transform="translate(0 0)" d="{A_OUT}" fill="none" stroke="#fff" stroke-width="9"/><path transform="translate(-26 26)" d="{A_OUT}" fill="#000" stroke="#000" stroke-width="20"/><path transform="translate(-26 26)" fill-rule="evenodd" d="{A_FULL}" {W}/></g>',
'tape':f'<path d="M12 180 L60 180 L118 20 L70 20 Z" {W}/><path d="M36 124 L164 124 L164 154 L26 154 Z" fill="#fff" stroke="#000" stroke-width="9"/><path d="M82 20 L130 20 L188 180 L140 180 Z" fill="#fff" stroke="#000" stroke-width="9"/>',
'lower':'<text x="80" y="164" text-anchor="middle" style="font-family:Archivo;font-weight:900;font-stretch:125%;font-size:196px" fill="#fff">a</text><rect x="160" y="132" width="32" height="32" fill="#fff"/>',
'arv':'<text x="100" y="131" text-anchor="middle" textLength="190" lengthAdjust="spacingAndGlyphs" style="font-family:Archivo;font-weight:900;font-stretch:125%;font-size:88px;letter-spacing:-3px" fill="#fff">ARV</text><rect x="6" y="146" width="188" height="14" fill="#fff"/>',
}
h='<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&display=swap"><style>body{margin:0;background:transparent}svg{display:block;width:1200px;height:1200px}</style></head><body><span style="font-family:Archivo;font-weight:900;font-stretch:125%">A</span>'
for k,v in M.items():
    svg=f'<svg id="m-{k}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><mask id="mk-{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200"><rect width="200" height="200" fill="#000"/>{v}</mask><rect width="200" height="200" fill="#fff" mask="url(#mk-{k})"/></svg>'
    h+=svg
    if k not in('lower','arv'): open(os.path.join(SVGDIR,f'ARVERNA-A-{k}.svg'),'w').write(svg.replace('fill="#fff" mask=','fill="#1E1F1A" mask=').replace(f' id="m-{k}"',''))
open(OUT,'w').write(h); print(len(M))
