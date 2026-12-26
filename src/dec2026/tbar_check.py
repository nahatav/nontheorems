import numpy as np,sys
T=np.fromfile(sys.argv[1],dtype=np.uint64).astype(object) if False else np.fromfile(sys.argv[1],dtype=np.uint64)
N=len(T)-1; print('N =',N)
def t(n): return int(T[n])
fails={}
def chk(name,n,mod):
    if n>N: return False
    if t(n)%mod: fails.setdefault(name,[]).append((n,mod,t(n)%mod))
    return True
def chkeq(name,a,b,mod):
    if a>N: return False
    if (t(a)-t(b))%mod: fails.setdefault(name,[]).append((a,b,mod,(t(a)-t(b))%mod))
    return True
cnt={}
def run(name,gen):
    c=0
    for _ in gen: c+=1
    cnt[name]=c
def g81():
    a=0
    while 16**a*69<=N:
        b=0
        while 16**a*9**b*69<=N:
            n=0
            while chk('8.1a',16**a*9**b*(72*n+69),128): n+=1; yield 1
            b+=1
        a+=1
    a=0
    while 4*16**a*69<=N:
        b=0
        while 4*16**a*9**b*69<=N:
            n=0
            while chk('8.1b',4*16**a*9**b*(72*n+69),31104): n+=1; yield 1
            b+=1
        a+=1
run('8.1',g81())
def gl(name,f,mod):
    n=0
    while chk(name,f(n),mod): n+=1; yield 1
run('8.2',gl('8.2',lambda n:96*n+20,729))
for r in (147,245,294): run('8.3/'+str(r),gl('8.3',lambda n,r=r:343*n+r,81))
def g84():
    al=0
    while 9**(al+1)<=N:
        mod=9 if al==0 else 27 if al==1 else 3**(al+3)
        n=0
        while chkeq('8.4',9**(al+1)*n,9**al*n,mod): n+=1; yield 1
        al+=1
run('8.4',g84())
def g85():
    al=0
    while 4**(al+1)*69<=N:
        mod=1024 if al<2 else 2**(2*al+8)
        n=0
        while chkeq('8.5',4**(al+1)*(72*n+69),4**al*(72*n+69),mod): n+=1; yield 1
        al+=1
run('8.5',g85())
def g86():
    al=0
    while 9**(al+1)*84<=N:
        n=0
        while chkeq('8.6',9**(al+1)*(96*n+84),9**al*(96*n+84),3**(2*al+8)): n+=1; yield 1
        al+=1
run('8.6',g86())
for B in (1365,2373,2877): run('8.7/'+str(B),gl('8.7',lambda n,B=B:3528*n+B,512))
def g88():
    m=1
    while m*m*276<=N:
        n=0
        while chk('8.8',m*m*(288*n+276),243): n+=1; yield 1
        m+=2
run('8.8',g88())
from sympy import primerange
def v3(x):
    c=0
    while x%3==0: x//=3;c+=1
    return c
def g89():
    for p in primerange(5,int(N**(1/3))+2):
        if p%6!=5: continue
        mod=3**(2+v3(p+1))
        for j in range(1,p):
            n=0
            while chk('8.9',p**4*n+p**3*j,mod): n+=1; yield 1
run('8.9',g89())
def g810():
    m=1
    while 375*m*m*11<=N:
        for r in (11,14):
            n=0
            while chk('8.10',375*m*m*(15*n+r),25): n+=1; yield 1
        m+=1
run('8.10',g810())
def g811():
    for c,mod in ((69,128),(141,256),(861,1024),(2157,2048)):
        m=1
        while chk('8.11',c*m*m,mod): m+=1; yield 1
run('8.11',g811())
print('instances checked:',cnt)
print('FAILURES:' if fails else 'no failures')
for k,v in fails.items(): print(k,len(v),v[:6])
