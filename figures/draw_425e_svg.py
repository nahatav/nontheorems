"""Plain version of the 425e counterexample for the project page (figures/counterexample-425e.svg)."""
import sys;sys.path.insert(0,'figures')
from draw_425e import G,pos,S
import numpy as np
P=np.array([pos[v] for v in G]);lo,hi=P.min(0),P.max(0);q={v:((pos[v]-lo)/(hi-lo)*[380,300]*[1,-1]+[20,320]).round(1) for v in G}
s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 340">'+''.join(f'<path d="M{q[a][0]} {q[a][1]} L{q[b][0]} {q[b][1]}" stroke="#bdc1c6" stroke-width="1.6"/>' for a,b in G.edges)+''.join(f'<circle cx="{q[v][0]}" cy="{q[v][1]}" r="9" fill="{"#1a73e8" if v in S else "#ffffff"}" stroke="{"#1a73e8" if v in S else "#5f6368"}" stroke-width="1.8"/>' for v in G)+'</svg>\n'
open('figures/counterexample-425e.svg','w',newline='\n').write(s)
