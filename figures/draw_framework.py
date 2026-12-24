"""Framework figure for the README."""
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch as B, FancyArrowPatch as A
INK,BLUE,GREY,RED='#2b3440','#1f5fa8','#8a94a3','#c8452d'
plt.rcParams['font.family']='DejaVu Sans'
f,ax=plt.subplots(figsize=(11,6.1),dpi=200);ax.set_xlim(0,110);ax.set_ylim(0,61);ax.axis('off')
def box(x,y,w,h,n,t,lines,fc='white',ec=INK,tc=INK):
    ax.add_patch(B((x,y),w,h,boxstyle='round,pad=0,rounding_size=1.3',fc=fc,ec=ec,lw=1.5))
    ax.text(x+2,y+h-3.3,(f'{n}  ' if n else '')+t,fontsize=11.5,weight='bold',color=tc,va='center')
    for i,l in enumerate(lines):ax.text(x+2,y+h-7.4-3.05*i,l,fontsize=9.2,color=tc if fc!='white' else '#4a5563',va='center')
def arrow(a,b,c=INK,s='-',r=0):ax.add_patch(A(a,b,arrowstyle='-|>',mutation_scale=15,lw=1.6,color=c,linestyle=s,connectionstyle=f'arc3,rad={r}',shrinkA=0,shrinkB=0))
box(1,41,31,17,1,'Collect',['conjectures from arXiv papers,','problem lists and the OEIS,','with their exact wording'])
box(39.5,41,31,17,2,'Screen',['already proved or refuted?','how far was it tested?','keep the lightly tested ones'])
box(78,41,31,17,3,'Think',['try to prove it by hand;','where the proof breaks shows','what a counterexample needs'])
ax.add_patch(B((1,20.5),108,15.5,boxstyle='round,pad=0,rounding_size=1.3',fc='#eef3f9',ec=BLUE,lw=1.5))
ax.text(3,32.8,'4  Search',fontsize=11.5,weight='bold',color=BLUE,va='center')
for x,t,l in((3,'Exhaustive',['every graph or object','up to a given size']),(29.8,'Exact solvers',['SAT and integer','programming']),(56.6,'Constructions',['infinite families built','from the failed proof']),(83.4,'Guided search',['random and local search,','for candidates only'])):
    ax.add_patch(B((x,21.8),23.6,8.9,boxstyle='round,pad=0,rounding_size=.9',fc='white',ec='#b9c9de',lw=1));ax.text(x+1.4,28.5,t,fontsize=9.8,weight='bold',color=INK,va='center')
    for i,s in enumerate(l):ax.text(x+1.4,25.9-2.55*i,s,fontsize=8.7,color='#4a5563',va='center')
box(78,1,31,14.5,5,'Verify',['separate code, exact arithmetic,','then a second literature check'])
box(1,1,70,14.5,6,'Record',[],fc=INK,ec=INK,tc='white')
for x,t,s in((3,'Counterexample','explicit, checkable'),(22.5,'Proof','it was true'),(35.5,'Survived','exact range searched'),(54,'Rediscovery','credited to others')):
    ax.text(x,7.6,t,fontsize=9.8,weight='bold',color='white',va='center');ax.text(x,4.5,s,fontsize=8.7,color='#cfd6df',va='center')
arrow((32,49.5),(39.5,49.5));arrow((70.5,49.5),(78,49.5));arrow((100,41),(100,36));arrow((93.5,20.5),(93.5,15.5));arrow((78,8.2),(71,8.2))
arrow((85,36),(85,41),BLUE,(0,(2.2,1.6)));ax.text(82.8,38.5,'near misses guide the next idea',fontsize=8.7,color=BLUE,ha='right',va='center',style='italic')
f.savefig('figures/framework.png',bbox_inches='tight',facecolor='white',pad_inches=.08)
