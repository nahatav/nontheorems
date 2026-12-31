"""Draws the method figure (Figure 1 of the paper and the site's Method figure) as framework.svg, .png and .pdf next to
this file. The palette draws on Chen Liu's figures4papers. The earlier, detailed figure is drawn by
draw_framework_detailed.py.
usage: python docs/figures/draw_framework.py      needs numpy, playwright, Microsoft Edge and Google Sans
"""
from pathlib import Path
import numpy as np
from math import sin,cos,pi
from playwright.sync_api import sync_playwright
out=Path(__file__).resolve().parent
ink='#272727';gray='#4D4D4D';muted='#CFCECE';blue='#3775BA';red='#B64342';green='#32704A'
def start():
 global o,rng
 
 o=['''<defs>

 </defs>''']
 for c in (ink,gray,red,blue,green):
  o.append(f'<defs><marker id="a{c[1:]}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path fill="{c}" d="M0 0L8 4L0 8L2 4Z"/></marker></defs>')
def text(x,y,s,z=17,c=ink,w=400,anchor='middle',italic=False):
 o.append(f'<text x="{x}" y="{y}" font-family="Google Sans,Arial,sans-serif" font-size="{z}" font-weight="{w}" text-anchor="{anchor}" fill="{c}" font-style="{"italic" if italic else "normal"}">{s}</text>')
def head(x,y,s):text(x,y,s,21,ink,500)
def path(d,c=ink,w=1.6,arr=False,dash='',fill='none'):
 end=f' marker-end="url(#a{c[1:]})"' if arr else ''
 o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash or "none"}" stroke-linecap="round" stroke-linejoin="round"{end}/>')
def dot(x,y,r,c,edge='none',w=1.4):
 o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{w}"/>')
def export(name,h):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1390" height="{h}" viewBox="0 0 1390 {h}">'+''.join(o)+'</svg>'
 (out/(name+'.svg')).write_text(svg,encoding='utf8')
 page=browser.new_page(viewport=dict(width=1390,height=h),device_scale_factor=3)
 page.set_content(f'<style>@page{{size:1390px {h}px;margin:0}}body{{margin:0}}svg{{display:block}}</style>'+svg)
 page.evaluate('document.fonts.ready')
 boxes=page.evaluate("Array.from(document.querySelectorAll('text'),t=>{let r=t.getBBox();r=t.getBoundingClientRect();return [t.textContent,r.left,r.top,r.right,r.bottom]})")
 for i,(label,x,y,r,b) in enumerate(boxes):
  if x<0 or r>1390 or y<0 or b>h: print('overflow',label)
  for other,u,v,a,d in boxes[:i]:
   if min(r,a)>max(x,u)+1 and min(b,d)>max(y,v)+2:print('spacing',label,other)
 page.screenshot(path=str(out/(name+'.png')))
 page.pdf(path=str(out/(name+'.pdf')),prefer_css_page_size=True,print_background=True)
 page.close()
def label(x,y,s,c=gray):text(x,y,s,18,c)
def title(x,y,s,c=ink):text(x,y,s,22,c,500)
def flow(d,c=gray,dash=''):path(d,c,1.9,True,dash)
def poly(p,c,edge='none',w=1):
 path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in p)+'Z',edge,w,fill=c)
def rect(x,y,w,h,c,r=0,edge='none'):
 o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{edge}"/>')
def net(x,y,cols,dx,dy,line,node,r=4,w=1,outline='none'):
 pts=[[(x+(i-(len(cols)-1)/2)*dx,y+(j-(n-1)/2)*dy) for j in range(n)] for i,n in enumerate(cols)]
 for a,b in zip(pts,pts[1:]):
  for u,v in a:
   for h,k in b:path(f'M{u} {v}L{h} {k}',line,w)
 for col in pts:
  for u,v in col:dot(u,v,r,node,outline,1.2)
navy='#0F4D92'; sky='#83A9CF'; mint='#008876'; pink='#d52b76';gold='#d49a12'
# Color roles adapted from Chen Liu's figures4papers reference palette.
def arrow(d,c,dash,w):path(d,c,w,True,dash)
def diagram():
    start()
    o.append('<g transform="translate(0,-42)">')
    stages=[(3,183,'Collect'),(209,410,'Try a proof'),(436,708,'Estimate'),(734,1010,'Search'),(1036,1202,'Verify'),(1228,1387,'Record')]
    for i,(a,b,title0) in enumerate(stages):
        rect(a,50,b-a,264,'#F8F9FA',7,'#AFB6BC')
        text((a+b)/2,86,title0,21,ink,500)
        if i<5:arrow(f'M{b+4} 202H{b+22}',gray,'',1.8)
    path('M872 314V324Q872 336 860 336H660',gray,1.55,False,'5 5')
    arrow('M522 336H322Q310 336 310 324V317',gray,'5 5',1.55)
    text(591,342,'Refine the proof',17,gray,400)
    for j,s in enumerate(['arXiv','Papers','Problem lists','WOW II','OEIS','Other sources']):
        v=119+34*j
        if j in [0,1]:
            rect(23,v-12,17,21,'white',1,sky)
            rect(27,v-9,17,21,'white',1,navy)
            if j==0:
                path(f'M31 {v-4}l9 11M40 {v-4}L31 {v+7}',navy,1.65)
            else:
                for row,w in enumerate([9,7,9,6]):rect(31,v-5+4*row,w,1.5,navy)
        if j==2:
            rect(24,v-10,20,21,'white',1,navy)
            for row in range(3):
                dot(29,v-5+5.5*row,1.15,navy)
                rect(32,v-5.8+5.5*row,8,1.5,navy,.5)
        if j==3:
            for a,b in [(0,-10),(-9,7),(9,7)]:
                path(f'M34 {v}L{34+a} {v+b}',blue,1.6)
                dot(34+a,v+b,3.1,blue)
            dot(34,v,3.5,navy)
        if j==4:
            for k,h in enumerate([5,9,14,20]):rect(23+k*6,v+10-h,4.2,h,[sky,blue,navy,navy][k],.6)
        if j==5:
            for k in range(3):dot(26+k*8,v,2.35,navy)
        text(57,v+5.7,s,16.4,ink,400,'start')
    # The first unsupported assumption can occur at any point.
    net(309,133,[3,4,4,3],22,15,'#95b7d8',navy,4.6,1.4,'white')
    path('M245 187V224','#aac6e4',1.7)
    for y,lengths in [(187,[34,43,29]),(223,[46,19,44])]:
        dot(245,y,9,'#d9eaff')
        dot(245,y,4.2,navy)
        x=267
        for w in lengths:
            rect(x,y-7,w,5,blue,1.6)
            x+=w+4
        rect(267,y+3,73 if y==187 else 91,4.5,sky,1.6)
    for y in (242,250,258):dot(245,y,2.2,blue)
    dot(245,282,12,'#ffdf9c')
    text(245,288,'?',18,'#874300',700)
    rect(264,267,123,30,'#ffedc7',4)
    text(325.5,288,'Assumption',17,'#874300',500)
    # Schematic cumulative expectations on a single pair of axes.
    o.append('<g transform="translate(460,196) rotate(-90)">')
    text(0,0,'Expected failures',15.1,ink,400)
    o.append('</g>')
    path('M479 114V268H684','#72859a',1.75)
    text(581,295,'Max case size',16,ink)
    cobalt='#1565c0'
    path('M481 266C510 257 537 221 563 193S623 146 651 131',cobalt,4.4)
    path('M481 266C510 257 528 232 558 227S618 224 651 224',mint,4.4,False,'8 6')
    dot(670,124,19,cobalt)
    dot(668,122,7.4,'none','white',2.5)
    path('M673 127l7 7','white',3)
    dot(670,224,19,mint)
    path('M662 213H674L679 218V235H662Z','white',1.8)
    path('M674 213V218H679M666 222H675M666 226H675M666 230H672','white',1.55)
    o.append('<g transform="translate(150,0)">')
    # docs/playbooks/5-search.md lists these eight alternative methods.
    def method(x,y,k,a,b=''):
        if k==0:
            for i in range(4):
                for j in range(i+1):
                    dot(x+(j-i/2)*6.4,y+5.8*(i-1.5),2.2,blue if i==3 else sky)
        elif k==1:
            for n,h,v,r,c in [(3,x-7,y+3,5,sky),(5,x+5,y-2,7.5,navy)]:
                pp=[(h+r*sin(2*pi*j/n),v-r*cos(2*pi*j/n)) for j in range(n)]
                for j,(u,z) in enumerate(pp):
                    for w,q in pp[:j]:path(f'M{u} {z}L{w} {q}',c,1)
                    dot(u,z,1.9,c)
        elif k==2:
            for i in range(3):
                for j in range(3):
                    rect(x-10+j*7,y-10+i*7,5.2,5.2,navy if i==j or i+j==1 else 'white',.4,blue)
        elif k==3:
            for i in range(3):
                v=y+8-i*6
                path(f'M{x-11} {v} Q{x} {v-13} {x+11} {v}',[sky,blue,navy][i],1.65)
        elif k==4:
            path(f'M{x-11} {y-10}v20h22M{x-11} {y-1}l12 -8 10 14',blue,1.25)
            for i in range(4):
                for j in range([2,3,3,1][i]):dot(x-7+i*5,y+6-j*5,1.7,navy)
        elif k==5:
            path(f'M{x-13} {y-7}c4 0 4 8 7 8s3 -6 6 -6 4 13 8 13q3 0 5 -6',blue,1.7)
            for i,j in [(-13,-7),(-6,1),(0,-5),(8,8)]:dot(x+i,y+j,2.5,navy)
        elif k==6:
            for i,j in enumerate([2,0,1]):
                path(f'M{x-9} {y-9+i*9}L{x+9} {y-9+j*9}',blue,1.5)
            for u in [-9,9]:
                for v in [-9,0,9]:dot(x+u,y+v,2.6,navy if u<0 else sky)
        elif k==7:
            dot(x,y,9,'none',sky,1.2)
            for j in range(8):dot(x+9*sin(pi*j/4),y-9*cos(pi*j/4),2.2,navy if j%2==0 else sky)
            dot(x,y,2.3,blue)
        text(x+20,y+5-(8 if b else 0),a,15,ink,400,'start')
        if b:text(x+20,y+14,b,15,ink,400,'start')
    for k,(a,b) in enumerate([('All small','cases'),('Graph','families'),('SAT solver',''),('Algebraic','families'),('Integer','programs'),('Annealing',''),('Matching','and flow'),('Divisibility','tests')]):
        method(614+131*(k%2),124+44*(k//2),k,a,b)
    for j in range(3):dot(659+j*7,289,1.95,blue)
    text(683,294,'Other methods',14.5,gray,400,'start')
    o.append('<g transform="translate(84,0)">')
    # The two independent computations converge at the equality test.
    o.append('<g transform="translate(0,24)">')
    text(884,96,'Search code',16,ink,400)
    text(884,270,'Separate code',16,ink,400)
    for k,c in [(-1,blue),(1,navy)]:
        v=178+k*49
        path(f'M820 178C849 178 836 {v} 871 {v}H899C927 {v} 916 178 940 178',blue,2)
        dot(881,v,22,c)
        path(f'M875 {v-8}l-8 8 8 8M887 {v-8}l8 8 -8 8M884 {v-10}l-6 20','white',2)
    dot(820,178,5,navy)
    dot(940,178,14,'white',navy,1.8)
    path('M933 175h14M933 181h14',navy,2)
    o.append('</g>')
    for i,(s,c,fill) in enumerate([('Refuted',red,'#F6CFCB'),('Proved',green,'#DDF3DE'),('Open',navy,'#DFEAF6'),('Dropped',gray,'#EAEAEA')]):
        v=128+50*i
        dot(1027,v,14,fill)
        if i==0:path(f'M1022 {v-5}l10 10m-10 0l10 -10',c,2.3)
        if i==1:path(f'M1020 {v}l5 5 9 -10',c,2.3)
        if i==2:
            dot(1027,v,7.6,'none',c,1.7)
            path(f'M1027 {v-5}v6l4 2',c,1.9)
        if i==3:path(f'M1021 {v}h12',c,2.2)
        text(1053,v+6,s,17.5,ink,400,'start')
    o.append('</g>')
    o.append('</g>')
    o.append('</g>')
    export('framework',306)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    diagram();browser.close()








