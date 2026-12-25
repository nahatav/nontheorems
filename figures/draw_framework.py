"""Draws the README graphics (header, buttons, framework figure) in a light and a dark version.
usage: python figures/draw_framework.py <temporary folder>      needs networkx, numpy and Microsoft Edge (used to render text)
Everything in the figure is computed: the dot field from the scan counts, the curve from the primes, the graphs from graph6 strings."""
import sys,subprocess,math,os;sys.path.insert(0,'figures')
import numpy as np,networkx as nx
from concurrent.futures import ThreadPoolExecutor
from draw_425e import G,pos,S as SET
TMP=os.path.abspath(sys.argv[1]);EDGE=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
THEME={'light':dict(ink='#202124',grey='#5f6368',mute='#dadce0',edge='#bdc1c6',blue='#1a73e8',pale='#8ab4f8',red='#d93025',zone='#f8f9fa',bg='#ffffff',border='#dadce0'),
       'dark':dict(ink='#e8eaed',grey='#9aa0a6',mute='#3c4043',edge='#5f6368',blue='#8ab4f8',pale='#4a78bd',red='#f28b82',zone='#161b22',bg='#0d1117',border='#3c4043')}
FONT="font-family=\"'Google Sans',Roboto,Arial,sans-serif\"";MATH="font-family=\"'STIX Two Text','Cambria Math',Cambria,serif\""
def framework(c):
    o=[]
    def T(x,y,s,z=14.5,f='grey',w=400,a='start',m=''):o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c[f]}" font-weight="{w}" text-anchor="{a}" {m or FONT}>{s}</text>')
    def H(x,y,s,a='start'):T(x,y,s,19,'ink',500,a)
    def L(d,f='edge',w=1.4,e=''):o.append(f'<path d="{d}" fill="none" stroke="{c[f]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')
    def arrow(d,f='grey'):L(d,f,1.6,f'marker-end="url(#{f})"')
    def D(x,y,r,f,s=None,w=1.3):o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c[f]}" '+(f'stroke="{c[s]}" stroke-width="{w}"' if s else '')+'/>')
    # 1 collect: one dot for ten abstracts, scattered at random
    H(0,22,'Collect');n,a,b=2588,286,188;P=np.random.default_rng(7).permutation(n)
    for i in range(n):k=P[i];D(3+5.05*(i%40),50+5.05*(i//40),1.75 if k>=a else 2.1,'mute' if k>=a else 'blue' if k<b else 'pale')
    for k,(f,m,s) in enumerate((('mute','25,875','arXiv abstracts'),('pale','2,861','state a conjecture'),('blue','1,884','not on public lists'))):
        D(5,410+27*k,5,f);T(18,415+27*k,m,15,'ink',500);T(71,415+27*k,s)
    arrow('M212 212 H252')
    # 2 attack
    o.append(f'<rect x="266" y="0" width="482" height="500" rx="20" fill="{c["zone"]}"/>')
    H(290,34,'Prove');X=[(306+15*i,72) for i in range(5)];Y=[(294+6*i,112+13*i) for i in range(5)];Z=[(378-6*i,112+13*i) for i in range(5)]
    for U,V in ((X,Y),(X,Z),(Y,Z)):
        for u in U:
            for v in V:L(f'M{u[0]} {u[1]} L{v[0]} {v[1]}','edge',.5)
    L(f'M{X[4][0]} 72 L404 56','ink',1.5)
    for v in X+Y+Z:D(*v,3.8,'zone','ink')
    D(404,56,4.4,'blue')
    I=lambda s:f'<tspan font-style="italic">{s}</tspan>'+('\u200a' if s in 'GDE' else '')
    for k,(s,f) in enumerate(((f'{I("i")}({I("G")}) ≤ 4 |{I("T")}<tspan font-size="13" dy="4">min</tspan><tspan dy="-4">| + |{I("E")}({I("G")}[{I("D")}])|</tspan>','ink'),(f'{I("i")}({I("G")}) ≤ 4 · 1 + 0 = 4','ink'),(f'{I("i")}({I("G")}) = {I("m")}, for every {I("m")} ≥ 2','red'))):T(446,84+35*k,s,19,f,m=MATH)
    T(446,54,'claim');T(446,186,'breaks once '+f'<tspan font-style="italic" {MATH} font-size="17">m</tspan> is 5 or more',14.5,'red')
    arrow('M566 212 V280','blue');arrow('M672 280 V212','blue');T(556,242,'where the',14.5,'blue',500,'end');T(556,260,'proof breaks',14.5,'blue',500,'end');T(682,242,'small',14.5,'blue',500);T(682,260,'cases',14.5,'blue',500)
    # estimate: expected number of primes p with p^2 | a(n), n < p
    H(290,318,'Estimate');sv=np.ones(65501,bool);sv[:2]=0
    for i in range(2,257):
        if sv[i]:sv[i*i::i]=0
    p=np.flatnonzero(sv);p=p[p>7];e=np.cumsum(1/(2*p));gx=lambda q:300+(math.log(q)-math.log(10))/(math.log(65500)-math.log(10))*158;gy=lambda v:448-v*118
    L('M300 340 V448 H458','edge');k=np.unique(np.geomspace(1,len(p),160).astype(int)-1);L('M'+' L'.join(f'{gx(p[i]):.1f} {gy(e[i]):.1f}' for i in k),'ink',2)
    i=int(np.flatnonzero(p==1709)[0]);L(f'M{gx(1709):.1f} 448 V{gy(e[i]):.1f}','blue',1.2,'stroke-dasharray="3 4"');D(gx(1709),gy(e[i]),5.5,'blue');T(gx(1709),469,'1709',14.5,'blue',500,'middle')
    T(306,352,'expected failures',13.5);T(300,469,'prime',13.5);print('expected failures by 1709 and 65500:',round(e[i],2),round(e[-1],2))
    arrow('M474 398 H526','blue');T(500,386,'how far',14.5,'blue',500,'middle')
    # search: orders 6 to 12; the last graph is the real counterexample
    H(544,318,'Search')
    for j,m in enumerate(range(6,13)):
        q=G if m==12 else next(h for h in (nx.gnm_random_graph(m,round(1.6*m),seed=z) for z in range(999)) if nx.is_connected(h));x0,y0=(560+50*(j%4),352) if j<4 else (560+50*(j-4),428);r=17 if m<12 else 25
        if m==12:x0+=20
        pt=[(x0+r*math.sin(2*math.pi*v/m),y0-r*math.cos(2*math.pi*v/m)) for v in q];hit=m==12
        for u,v in q.edges:L(f'M{pt[u][0]:.1f} {pt[u][1]:.1f} L{pt[v][0]:.1f} {pt[v][1]:.1f}','blue' if hit else 'edge',.9)
        for v in pt:D(*v,2.6 if hit else 1.9,'blue' if hit else 'grey')
        T(x0,y0+(36 if j<4 else 41),m,14,'blue' if hit else 'grey',500 if hit else 400,'middle')
    arrow('M754 212 H792')
    # 3 verify
    H(806,22,'Verify');A=np.array([pos[v] for v in G]);lo,hi=A.min(0),A.max(0);q={v:(pos[v]-lo)/(hi-lo)*[180,-255]+[812,316] for v in G}
    for u,v in G.edges:L(f'M{q[u][0]:.1f} {q[u][1]:.1f} L{q[v][0]:.1f} {q[v][1]:.1f}','edge',1.3)
    for v in G:D(*q[v],7,'blue' if v in SET else 'bg','blue' if v in SET else 'grey',1.6)
    T(806,415,'5 needed, 4 allowed',15,'ink',500);T(806,442,'Separate code agrees');T(806,469,'No earlier refutation found')
    mk=''.join(f'<marker id="{f}" viewBox="0 0 8 8" refX="6.5" refY="4" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M1.5 1 L6.5 4 L1.5 7" fill="none" stroke="{c[f]}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></marker>' for f in('grey','blue'))
    return 1004,502,f'<defs>{mk}</defs>'+''.join(o)
def header(c):return 1004,150,f'<text x="502" y="76" font-size="68" letter-spacing="-1.6" fill="{c["ink"]}" text-anchor="middle" {FONT}>Nontheorems</text><text x="502" y="128" font-size="23" fill="{c["grey"]}" text-anchor="middle" {FONT}>Finding counterexamples to published conjectures with AI</text>'
def button(s,w):return lambda c:(w,40,f'<rect x="1" y="1" width="{w-2}" height="38" rx="19" fill="none" stroke="{c["border"]}" stroke-width="1.2"/><text x="{w/2}" y="25.4" font-size="15" font-weight="500" fill="{c["blue"]}" text-anchor="middle" {FONT}>{s}</text>')
ITEMS=[('header',header),('framework',framework),('button-results',button('Results',100)),('button-methods',button('Methods',106)),('button-proofs',button('Proofs',92)),('button-log',button('Full log',102))]
def render(t):                        # all graphics of one theme on one page, one screenshot, then cut apart
    from PIL import Image
    y=0;b='';cut=[]
    for name,fn in ITEMS:
        w,h,body=fn(THEME[t]);b+=f'<svg style="position:absolute;left:0;top:{y}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>';cut.append((name,y,w,h));y+=h+10
    f=f'{TMP}/{t}.html';raw=f'{TMP}/{t}.png';open(f,'w',encoding='utf8').write(f'<!DOCTYPE html><meta charset=utf8><body style="margin:0">{b}')
    if os.path.exists(raw):os.remove(raw)
    subprocess.run([EDGE,'--headless','--disable-gpu',f'--user-data-dir={TMP}/edge-{t}','--hide-scrollbars','--default-background-color=00000000','--force-device-scale-factor=2',f'--window-size=1004,{y}',f'--screenshot={raw}','file:///'+f.replace('\\','/')],capture_output=True,timeout=40)
    im=Image.open(raw)
    for name,y,w,h in cut:im.crop((0,2*y,2*w,2*y+2*h)).save(f'figures/{name}-{t}.png')
with ThreadPoolExecutor(2) as ex:list(ex.map(render,THEME))
