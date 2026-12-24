import glob,sys
E=sorted({int(x) for f in glob.glob('e.*.txt') for x in open(f)});S=set(E)
L=[71,2543,146687,55871,63703,353087,606239,21073228,4606428,19212172,16301375,88507864,228238087,126691212,121909855,366845415,448525727,1818767247,1319413228,341968924,673747279,188739607,2366756975,1770393855,411629407,1240489516]
print('E size',len(E),'max',E[-5:])
for n in range(3,46):
    r=[]
    for k in reversed(E):
        b=1;ok=True
        while b**n<=k:
            if k-b**n not in S:ok=False;break
            b+=1
        if ok:
            r.append(k)
            if len(r)==4:break
    old=L[n-3] if n-3<len(L) else None
    print(n,'largest',r,'listed',old,'' if old is None or old==r[0] else '<<< DIFFERENT')
