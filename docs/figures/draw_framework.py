"""Draws the README graphics (header, buttons, framework figure) in a light and a dark version.
usage: python docs/figures/draw_framework.py <temporary folder> [names to redraw]      needs numpy, pillow and Microsoft Edge (used to render text)
The dot field uses the real scan counts; everything else in the figure is schematic."""
import sys,subprocess,math,os;ONLY=sys.argv[2:]
import numpy as np
from concurrent.futures import ThreadPoolExecutor
TMP=os.path.abspath(sys.argv[1]);EDGE=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
THEME={'light':dict(ink='#202124',grey='#5f6368',mute='#dadce0',edge='#bdc1c6',blue='#1a73e8',pale='#8ab4f8',red='#d93025',zone='#f8f9fa',bg='#ffffff',border='#dadce0'),
       'dark':dict(ink='#e8eaed',grey='#9aa0a6',mute='#3c4043',edge='#5f6368',blue='#8ab4f8',pale='#4a78bd',red='#f28b82',zone='#161b22',bg='#0d1117',border='#3c4043')}
FONT="font-family=\"'Google Sans',Roboto,Arial,sans-serif\""
def framework(c):
    o=[]
    def T(x,y,s,z=14.5,f='grey',w=400,a='start'):o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c[f]}" font-weight="{w}" text-anchor="{a}" {FONT}>{s}</text>')
    def H(x,y,s):T(x,y,s,19,'ink',500)
    def L(d,f='edge',w=1.4,e=''):o.append(f'<path d="{d}" fill="none" stroke="{c[f]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')
    def arrow(d,f='grey',e=''):L(d,f,1.6,f'marker-end="url(#{f})" '+e)
    def D(x,y,r,f,s=None,w=1.3):o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c[f]}" '+(f'stroke="{c[s]}" stroke-width="{w}"' if s else '')+'/>')
    # collect: one dot for ten abstracts, scattered at random
    H(0,22,'Collect');n,a,b=2588,286,188;P=np.random.default_rng(7).permutation(n)
    for i in range(n):k=P[i];D(3+5.05*(i%40),50+5.05*(i//40),1.75 if k>=a else 2.1,'mute' if k>=a else 'blue' if k<b else 'pale')
    for k,(f,m,s) in enumerate((('mute','25,875','arXiv abstracts'),('pale','2,861','state a conjecture'),('blue','1,884','not on public lists'))):
        D(5,407+26*k,5,f);T(18,412+26*k,m,15,'ink',500);T(71,412+26*k,s)
    T(0,494,'Prior work searched first;');T(0,512,'kept if a finite example could');T(0,530,'refute it and it is still open')
    arrow('M212 212 H252')
    o.append(f'<rect x="266" y="0" width="482" height="540" rx="20" fill="{c["zone"]}"/>')
    def chain(x0,y,dx,labs,lab_dy=27,vertical=False):
        P=[(x0+dx*i,y) if not vertical else (x0,y+dx*i) for i in range(len(labs))]
        for i in range(len(P)-1):
            (ax,ay),(bx,by)=P[i],P[i+1]
            if i==3:
                mx,my=(ax+bx)/2,(ay+by)/2
                if vertical:L(f'M{ax} {ay+9} V{my-8} M{ax} {my+8} V{by-9}','red',1.8);L(f'M{mx-6} {my-6} L{mx+6} {my+6} M{mx+6} {my-6} L{mx-6} {my+6}','red',2.2)
                else:L(f'M{ax+11} {ay} H{mx-9} M{mx+9} {ay} H{bx-11}','red',1.8);L(f'M{mx-6} {my-6} L{mx+6} {my+6} M{mx+6} {my-6} L{mx-6} {my+6}','red',2.2)
            elif vertical:L(f'M{ax} {ay+9} V{by-9}','grey' if i<3 else 'edge',1.6,'' if i<3 else 'stroke-dasharray="2 5"')
            else:L(f'M{ax+9} {ay} H{bx-9}','grey' if i<3 else 'edge',1.6,'' if i<3 else 'stroke-dasharray="2 5"')
        for i,((px,py),t) in enumerate(zip(P,labs)):
            D(px,py,7,'grey' if i<4 else 'zone','grey' if i<4 else 'edge',1.6)
            if vertical:T(px+18,py+5,t,13.5,'red' if t=='fails here' else 'grey',500 if t=='fails here' else 400)
            else:T(px,py+lab_dy,t,13.5,'grey',400,'middle')
        return P
    def chart(x0,x1,y0,y1,labels=True):
        gx=lambda u:x0+(x1-x0)*u;gy=lambda v:y1-v*(y1-y0)*.56;fn=lambda u:1.62*u**1.25;t=(1/1.62)**.8
        L(f'M{x0} {y0} V{y1} H{x1}','edge');L(f'M{x0} {gy(1):.1f} H{x1}','edge',1.2,'stroke-dasharray="3 4"')
        L('M'+' L'.join(f'{gx(u):.1f} {gy(fn(u)):.1f}' for u in np.linspace(0,1,60)),'ink',2);L(f'M{gx(t):.1f} {y1} V{gy(1):.1f}','blue',1.2,'stroke-dasharray="3 4"');D(gx(t),gy(1),5.5,'blue')
        if labels:T(x0+8,y0+12,'expected failures',13);T(x1,gy(1)-7,'one',13,'grey',400,'end');T(x0,y1+19,'size',13);T(gx(t),y1+19,'search to here',13.5,'blue',500,'middle')
        return gx(t)
    def tri(cx,cy,s=10):
        for r in range(6):
            for k in range(r+1):hit=(r,k)==(5,3);D(cx+(k-r/2)*s,cy+s*1.05*(r-2.5),4 if hit else 2.9*s/10,'blue' if hit else 'edge')
    def graphs(cx,cy,s=1):
        for mm,dx,dy,r in ((3,-20,0,8),(4,-5,18,10),(6,16,-15,14)):
            x,y,r=cx+dx*s,cy+dy*s,r*s;pt=[(x+r*math.sin(2*math.pi*v/mm),y-r*math.cos(2*math.pi*v/mm)) for v in range(mm)];f='blue' if mm==6 else 'edge'
            for i in range(mm):
                for j in range(i):L(f'M{pt[i][0]:.1f} {pt[i][1]:.1f} L{pt[j][0]:.1f} {pt[j][1]:.1f}',f,.9)
            for v in pt:D(*v,2,f)
    def descent(x0,cy,w=54):
        q=lambda u:(x0+w*u,cy-13*math.cos(2*math.pi*(1.9*u+.02))-24*(1-u)+16*u);L('M'+' L'.join('%.1f %.1f'%q(u) for u in np.linspace(0,1,60)),'edge',1.8)
        low=max(np.linspace(0,1,400),key=lambda u:q(u)[1]);D(*q(low),5,'blue')
        for u in (.02,.13,.27):D(*q(u),2.7,'grey')
    LE=290
    H(LE,36,'Prove');chain(298,86,80,('claim','step','step','step','','proved'));T(338+80*3-40+40,68,'fails here',13.5,'red',500,'middle')
    T(LE,152,'What kind of object makes this step fail?',15.5,'ink',500);T(LE,174,'Its properties describe a possible counterexample.',14)
    arrow('M496 200 V276','blue');arrow('M520 276 V200','blue')
    for k,t in enumerate(('shape of a','counterexample')):T(484,234+17*k,t,13.5,'blue',500,'end')
    for k,t in enumerate(('patterns in','small cases')):T(532,234+17*k,t,13.5,'blue',500)
    L('M290 296 H724','mute',1)
    H(LE,330,'Estimate');xt=chart(LE,470,356,478)
    arrow('M486 404 H516','blue');arrow('M516 428 H486','blue');T(501,394,'how far',12.5,'blue',500,'middle');T(501,446,'rate',12.5,'blue',500,'middle')
    H(532,330,'Search');tri(562,382);graphs(628,382);descent(668,382)
    for cx,lab in ((562,('every','small case')),(628,('growing','families')),(695,('guided','descent'))):
        for k,l in enumerate(lab):T(cx,436+16*k,l,13,'ink',400,'middle')
    T(532,497,'SAT, integer programming,',13);T(532,514,'exact solvers, annealing',13)
    arrow('M754 212 H792')
    # verify: two separate programs, then the literature
    H(806,22,'Verify');C=905
    T(C,58,'candidate',15,'ink',500,'middle')
    for x,lab in ((853,('search','program')),(957,('separate','program'))):
        L(f'M{C+(x-C)*.25:.1f} 68 L{x} 96','grey',1.5);L(f'M{x} 146 L{C+(x-C)*.3:.1f} 174','grey',1.5)
        for k,l in enumerate(lab):T(x,116+18*k,l,14.5,'ink',400,'middle')
    D(C,188,13,'bg','grey',1.5);L(f'M{C-6} 185 H{C+6} M{C-6} 191 H{C+6}','grey',1.7)
    T(C,222,'must agree exactly',14.5,'grey',400,'middle');arrow(f'M{C} 230 V246')
    T(C,264,'Lean, minimality proofs',14.5,'ink',400,'middle');arrow(f'M{C} 274 V290')
    T(C,308,'literature searched again',14.5,'ink',400,'middle');arrow(f'M{C} 318 V336')
    H(806,360,'Record')
    for k,(f,s,t) in enumerate((('red','Refuted','certificate page'),('blue','Proved','proof written'),('grey','Still open','range stated'),('edge','Already known','source credited'))):
        D(812,384+40*k,5,f);T(826,389+40*k,s,15,'ink',500);T(826,407+40*k,t,14)
    mk=''.join(f'<marker id="{f}" viewBox="0 0 8 8" refX="6.5" refY="4" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M1.5 1 L6.5 4 L1.5 7" fill="none" stroke="{c[f]}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></marker>' for f in('grey','blue'))
    return 1004,542,f'<defs>{mk}</defs>'+''.join(o)
def header(c):return 1004,150,f'<text x="502" y="76" font-size="68" letter-spacing="-1.6" fill="{c["ink"]}" text-anchor="middle" {FONT}>Nontheorems</text><text x="502" y="128" font-size="23" fill="{c["grey"]}" text-anchor="middle" {FONT}>Searching for counterexamples to conjectures with AI</text>'
def button(s,w):return lambda c:(w,40,f'<rect x="1" y="1" width="{w-2}" height="38" rx="19" fill="none" stroke="{c["border"]}" stroke-width="1.2"/><text x="{w/2}" y="25.4" font-size="15" font-weight="500" fill="{c["blue"]}" text-anchor="middle" {FONT}>{s}</text>')
ITEMS=[('title',header),('framework-v2',framework),('button-results',button('Results',100)),('button-methods',button('Methods',106)),('button-notes',button('Notes',86)),('button-proofs',button('Details',96)),('button-changes',button('Changelog',116))]
def render(t):                        # all graphics of one theme on one page, one screenshot, then cut apart
    from PIL import Image
    y=0;b='';cut=[]
    for name,fn in ITEMS:
        if ONLY and name not in ONLY:continue
        w,h,body=fn(THEME[t]);b+=f'<svg style="position:absolute;left:0;top:{y}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>';cut.append((name,y,w,h));y+=h+10
    f=f'{TMP}/{t}.html';raw=f'{TMP}/{t}.png';open(f,'w',encoding='utf8').write(f'<!DOCTYPE html><meta charset=utf8><body style="margin:0">{b}')
    if os.path.exists(raw):os.remove(raw)
    subprocess.run([EDGE,'--headless','--disable-gpu',f'--user-data-dir={TMP}/edge-{t}','--hide-scrollbars','--default-background-color=00000000','--force-device-scale-factor=2',f'--window-size=1004,{y}',f'--screenshot={raw}','file:///'+f.replace('\\','/')],capture_output=True,timeout=40)
    im=Image.open(raw)
    for name,y,w,h in cut:im.crop((0,2*y,2*w,2*y+2*h)).save(f'docs/figures/{name}-{t}.png')
with ThreadPoolExecutor(2) as ex:list(ex.map(render,THEME))
