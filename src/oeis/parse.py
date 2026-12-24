"""Extract machine-checkable conjectures (a(n) = ... recurrences and closed forms, rational g.f.s, polynomial-coefficient recurrences) from OEIS entries that contain the word conjecture.
Input: conj.txt (entries in OEIS internal format).  Output: JSON list of {id, offset, data, blen, kind, text, by}.
usage: parse.py conj.txt out.json"""
import re,sys,json
ents=[];cur=None
for l in open(sys.argv[1],encoding='utf8',errors='replace'):
    if l.startswith('%I '):cur=[l[3:10],[]];ents.append(cur)
    cur[1].append(l.rstrip('\n'))
out=[]
def clean(t):return re.sub(r'\s*- _[^_]+_,.*$','',t).strip()
for a,L in ents:
    data=[int(x) for l in L if l[:2] in('%S','%T','%U') for x in l[11:].split(',') if x.strip()]
    sg=[int(x) for l in L if l[:2] in('%V','%W','%X') for x in l[11:].split(',') if x.strip()]
    if sg:data=sg
    off=next((int(l[11:].split(',')[0]) for l in L if l[:2]=='%O' and re.match(r'-?\d+',l[11:])),0)
    bl=0
    for l in L:
        if l[:2]=='%H':
            m=re.search(r'[Tt]able of n, a\(n\) for n ?= ?(-?\d+)\.\.(\d+)',l) or re.search(r'n ?= ?(-?\d+)\.\.(\d+)',l)
            if m and 'b'+a[1:] in l:bl=max(bl,int(m.group(2))-int(m.group(1))+1)
    inb=False;by=''
    for l in L:
        if l[:2] not in('%C','%F','%N','%e'):continue
        t=l[11:]
        if re.search(r'[Cc]onjectur',t):
            by=(re.search(r'_([^_]+)_',t) or [0,''])[1]
            if '(Start)' in t:inb=True;continue
            m=re.match(r'(?:[^:]{0,90}[Cc]onjectur\w*[^:]{0,60}:|[Cc]onjecture)\s*(.*)$',t)
            body=clean(m.group(1)) if m else ''
        elif inb:body=clean(t)
        else:continue
        if '(End)' in t:inb=False;body=body.replace('(End)','').strip()
        k=None
        if re.match(r'(?:Conjecture:? *)?(?:with )?(?:D-finite )?(?:with )?recurrence:? *[^=]*=\s*0',body,re.I) or re.match(r'D-finite with recurrence.*= *0',body,re.I):k='dfin'
        elif re.match(r'[Gg]\.f\.:? ?(?:A\(x\) *= *)?[-(\dx+*/^ ).]+$',body):k='gf'
        elif re.match(r'a\(n\) *=',body) and 'A0' not in body and not re.search(r'A\d{6}',body):k='an'
        if k:out.append(dict(id=a,off=off,data=data,blen=bl,kind=k,text=body,by=by))
import collections
print(collections.Counter(o['kind'] for o in out),'sequences',len({o['id'] for o in out}),'with longer b-file',len({o['id'] for o in out if o['blen']>len(o['data'])}))
json.dump(out,open(sys.argv[2],'w'))
import random;random.seed(2)
for k in('an','gf','dfin'):
    for o in random.sample([o for o in out if o['kind']==k],6):print(k,o['id'],o['blen'],len(o['data']),o['text'][:170].encode('ascii','replace').decode())
