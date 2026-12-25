"""Puts the current SVG figures inside docs/index.html, which then needs no other file."""
import re
p='docs/index.html';h=open(p,encoding='utf8').read()
for f in('framework','counterexample-425e'):
    s=open(f'figures/{f}.svg',encoding='utf8').read().strip();m=re.search(rf'<img src="../figures/{f}.svg" alt="([^"]*)">',h)
    new=lambda alt:f'<!--{f}-->'+re.sub(r'<title>.*?</title>','',s).replace('<svg ',f'<svg role="img" aria-label="{alt}" ',1).replace(' role="img">','>',1)+f'<!--/{f}-->'
    if m:h=h.replace(m[0],new(m[1]))
    else:
        m=re.search(rf'<!--{f}-->.*?aria-label="([^"]*)".*?<!--/{f}-->',h,re.S);h=h.replace(m[0],new(m[1]))
open(p,'w',encoding='utf8',newline='\n').write(h)
