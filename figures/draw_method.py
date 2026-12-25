"""Figure 1 of the README: the four steps of the search, shown on WOWII conjecture 425e. Graph and highlighted set come from draw_425e.py."""
import sys;sys.path.insert(0,'figures')
from draw_425e import G,pos,S,T,nx,plt
import numpy as np
plt.rcParams.update({'font.family':['Segoe UI','DejaVu Sans'],'mathtext.fontset':'stix'})
INK,GREY,LINE,BLUE='#1d2733','#66717f','#b9c1cb','#1f5fa8'
fig=plt.figure(figsize=(10,3.45),dpi=200,facecolor='white');W=.218;X=[.018+i*.2485 for i in range(4)]
steps=[('Read','Take the exact statement. Look for\nearlier proofs and refutations.'),
 ('Try to prove it','The proof breaks here: the bound\nstays at 4, the left side grows.'),
 ('Search','How small can one be? A SAT solver\nexcludes 6 to 11 vertices.'),
 ('Check','Separate code confirms it: five\nvertices needed, four allowed.')]
A=[]
for k,(x,(t,c)) in enumerate(zip(X,steps)):
    fig.add_artist(plt.Line2D([x,x+W],[.955,.955],color=INK,lw=1.1))
    fig.text(x,.915,str(k+1),fontsize=12.5,color=BLUE,va='top',weight='semibold');fig.text(x+.02,.915,t,fontsize=12.5,color=INK,va='top',weight='semibold')
    for r,l in enumerate(c.split('\n')):fig.text(x,.745-.052*r,l,fontsize=9.6,color=INK,va='baseline')
    a=fig.add_axes([x,.01,W,.59]);a.axis('off');a.patch.set_visible(False);a.set_xlim(-1,1);a.set_ylim(-1,1);A.append(a)
a=A[0]                                # the statement
a.text(-1,.62,'Written on the Wall II, no. 425e',fontsize=9.2,color=GREY,va='center')
a.text(-1,.36,'Every connected graph with\nmore than 3 vertices has',fontsize=9.8,color=INK,va='top',linespacing=1.45)
a.text(-1,-.36,r'$i(G)\,\leq\,4\,|T_{\min}|+|E(G[D])|$',fontsize=13,color=INK,va='center')
a.text(-1,-.74,'Listed as open since 2010',fontsize=9.2,color=GREY,va='center')
a=A[1];a.set_aspect('equal')          # K_{5,5,5} with a pendant vertex
P=[]
for j,th in enumerate((90,210,330)):
    c=np.array([.62*np.cos(np.radians(th))-.22,.62*np.sin(np.radians(th))-.1]);d=np.array([-np.sin(np.radians(th)),np.cos(np.radians(th))]);P.append([c+d*u for u in np.linspace(-.36,.36,5)])
for i in range(3):
    for u in P[i]:
        for v in P[(i+1)%3]:a.plot(*zip(u,v),color=LINE,lw=.55,zorder=1,clip_on=False)
w=P[0][0]+np.array([.44,.12]);a.plot(*zip(P[0][0],w),color=INK,lw=1.1,zorder=1);a.scatter(*zip(*(P[0]+P[1]+P[2])),s=30,color='white',edgecolor=INK,lw=1,zorder=2,clip_on=False);a.scatter(*w,s=30,color=BLUE,edgecolor=INK,lw=1,zorder=3)
a.text(w[0]+.1,w[1],'one extra\nvertex',fontsize=8.6,color=GREY,va='center')
a=A[2];n=list(range(6,13));xs=np.linspace(-.93,.83,len(n)) # orders searched
a.plot([-1,1],[-.12,-.12],color=LINE,lw=1)
for x,k in zip(xs,n):
    f=k==12;a.scatter(x,-.12,s=95 if f else 46,color=BLUE if f else 'white',edgecolor=BLUE if f else GREY,lw=1.1,zorder=3);a.text(x,-.4,str(k),fontsize=9.6,color=BLUE if f else GREY,ha='center',va='center',weight='semibold' if f else 'normal')
a.text((xs[0]+xs[5])/2,.24,'no counterexample',fontsize=9.4,color=GREY,ha='center');a.text(xs[-1],.24,'found',fontsize=9.6,color=BLUE,ha='center',weight='semibold');a.text(-.05,-.72,'number of vertices',fontsize=9.2,color=GREY,ha='center',va='center')
a=A[3];Q=np.array([pos[v] for v in G]);lo,hi=Q.min(0),Q.max(0);q={v:(pos[v]-(lo+hi)/2)/((hi-lo)/2)*[.88,.86] for v in G}
for u,v in G.edges:a.plot(*zip(q[u],q[v]),color=LINE,lw=.8,zorder=1)
for v in G:a.scatter(*q[v],s=52,color=BLUE if v in S else 'white',edgecolor=INK,lw=1,zorder=2)
fig.savefig('figures/method.png',facecolor='white')
