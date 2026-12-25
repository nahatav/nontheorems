"""The framework figure (figures/framework.svg), used by the README and docs/index.html."""
INK,GREY,LINE='#202124','#5f6368','#9aa0a6';o=[]
def T(x,y,s,z=15,c=INK,w=400,a='start'):o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{w}" text-anchor="{a}">{s}</text>')
def R(x,y,w,h,f,r=16,st=''):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {st}/>')
def A(d):o.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.6" marker-end="url(#a)"/>')
X=[(0,212),(252,212),(504,340),(884,236)];Y,H=52,372
for (x,w),t in zip(X,('Collect','Filter','Attack','Verify')):T(x+4,30,t,21,INK,500)
for i in (0,1,3):R(X[i][0],Y,X[i][1],H,'#f8f9fa')
R(504,Y,340,H,'#e8f0fe')
for i in range(3):A(f'M{X[i][0]+X[i][1]+7} {Y+H/2} H{X[i+1][0]-9}')
# collect
for y,n,s in((96,'25,875','arXiv abstracts'),(196,'2,861','state a new conjecture'),(296,'1,884','on neither of two large|public lists')):
    T(20,y+4,n,27,INK,500)
    for k,l in enumerate(s.split('|')):T(20,y+27+19*k,l,14.5,GREY)
o.append(f'<path d="M20 146 H192 M20 246 H192 M20 358 H192" stroke="#dadce0"/>');T(20,384,'Also: open problem lists',14.5,GREY);T(20,403,'and the OEIS',14.5,GREY)
# filter
for k,(h,s) in enumerate((('Can it fail?','A finite example must be|able to break it'),('How well tested?','Prefer claims checked only|on small cases'),('Is it still open?','Search papers, web and|code for earlier proofs|and refutations'))):
    y=88+k*106;T(272,y,h,16,INK,500)
    for j,l in enumerate(s.split('|')):T(272,y+23+19*j,l,14.5,GREY)
# attack
def card(y,h,t,l,c):
    R(520,y,308,h,'#ffffff',12);T(538,y+28,t,16,INK,500)
    for j,s in enumerate(l):T(538,y+51+19*j,s,14.5,GREY)
card(68,84,'Prove',('Try to prove it. The step that breaks','shows what a counterexample looks like'),'#1a73e8')
card(188,84,'Estimate',('How often should it fail by chance?','That says where to look, and how far'),'#1a73e8')
card(308,102,'Search',('Every small case, SAT and integer','programming, explicit constructions,','annealing'),'#1a73e8')
for y in (156,276):o.append(f'<path d="M674 {y+3} V{y+26}" stroke="#1a73e8" stroke-width="1.6" fill="none" marker-start="url(#b)" marker-end="url(#b)"/>')
# verify
for k,(h,s) in enumerate((('Independent code','A second program, written|separately, must agree'),('Exact arithmetic','No result rests on rounding|when it can be avoided'),('Literature, again','Someone may have been|first in the meantime'))):
    y=88+k*106;T(904,y,h,16,INK,500)
    for j,l in enumerate(s.split('|')):T(904,y+23+19*j,l,14.5,GREY)
# record
T(4,480,'Record',21,INK,500);A(f'M1002 {Y+H+7} V463 Q1002 473 992 473 H88')
for k,(c,h,s) in enumerate((('#ea4335','Refuted','with an explicit example'),('#34a853','Proved','with a written proof'),('#fbbc04','Still standing','with the exact range searched'),('#9aa0a6','Already known','credited to whoever was first'))):
    x=k*283;R(x,502,271,76,'#ffffff',12,'stroke="#dadce0"');o.append(f'<circle cx="{x+24}" cy="529" r="6" fill="{c}"/>');T(x+40,534.5,h,16,INK,500);T(x+40,558,s,14.5,GREY)
s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 0 1144 592" font-family="'Google Sans',Roboto,'Segoe UI','Helvetica Neue',Arial,sans-serif" role="img"><title>The framework: collect, filter, attack, verify, record</title>
<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L7 4 L1 7" fill="none" stroke="{LINE}" stroke-width="1.4"/></marker><marker id="b" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1 1 L7 4 L1 7" fill="none" stroke="#1a73e8" stroke-width="1.4"/></marker></defs>
<rect x="-12" width="1144" height="592" fill="#ffffff"/>
'''+'\n'.join(o)+'\n</svg>\n'
open('figures/framework.svg','w',encoding='utf8',newline='\n').write(s)
