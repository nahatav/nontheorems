"""Harvest arXiv abstracts that state conjectures. usage: arxiv.py OUT.jsonl   (one request every 3.5 s, resumable)"""
import urllib.request,urllib.parse,json,sys,time,os
import xml.etree.ElementTree as X
out=sys.argv[1];seen=set()
if os.path.exists(out):seen={json.loads(l)['id'] for l in open(out,encoding='utf8')}
Q=[f'cat:{c} AND abs:{w}' for c in('math.CO','math.NT','cs.DM','math.SP','math.GR','math.MG') for w in('"we conjecture"','"conjecture that"','"conjectured that"','"pose a conjecture"','"propose a conjecture"','"some conjectures"','"open problems"')]
a='{http://www.w3.org/2005/Atom}'
with open(out,'a',encoding='utf8') as f:
    for q in Q:
        s=0;new=0
        while s<9000:
            u='http://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,sortBy='submittedDate',sortOrder='ascending',start=s,max_results=500));E=None
            for t in range(4):
                try:E=list(X.fromstring(urllib.request.urlopen(u,timeout=90).read()).iter(a+'entry'));break
                except Exception as e:time.sleep(10*(t+1))
            time.sleep(3.5)
            if not E:break
            for e in E:
                i=e.find(a+'id').text.split('/abs/')[-1].rsplit('v',1)[0]
                if i in seen:continue
                seen.add(i);new+=1;f.write(json.dumps(dict(id=i,date=e.find(a+'published').text[:10],title=' '.join(e.find(a+'title').text.split()),abs=' '.join(e.find(a+'summary').text.split())))+'\n')
            f.flush();s+=500
            if len(E)<500:break
        print(q,'new',new,'total',len(seen),flush=True)
