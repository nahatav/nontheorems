"""Hybrid H*-connectedness check: hstar (short randomized DFS, Posa rotations, bounded exhaustive DFS) on each graph,
then the SAT encoding (hpsat.py) for every end it leaves open and, as an independent second proof, for every end it
reports impossible.  Usage: drive.py graphs.txt > out.txt"""
import sys, subprocess, tempfile, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hpsat_lib as H
for line in open(sys.argv[1]):
    line = line.strip()
    if not line: continue
    name = line.split()[0]
    r = subprocess.run(['./hstar', '200000', '20', '20000', '300000'], input=line + '\n', capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))).stdout
    head = r.splitlines()[0]
    unk = [int(m) for m in re.findall(r'UNKNOWN 0-(\d+)', r)]; non = [int(m) for m in re.findall(r'NONE 0-(\d+)', r)]
    cnt = re.search(r'none=(\d+) unknown=(\d+)', head)
    assert cnt and int(cnt.group(1)) == len(non) and int(cnt.group(2)) == len(unk), 'listing truncated: ' + head
    n, adj = H.parse(line); res = {}
    for t in unk + non: res[t] = H.solve(n, adj, 0, t)[0]
    bad = [t for t in res if res[t] != 'PATH']
    disagree = [t for t in non if res[t] != 'NONE']
    print(f"{head} | sat_resolved={sum(1 for t in unk if res[t]=='PATH')}/{len(unk)} none_confirmed={sum(1 for t in non if res[t]=='NONE')}/{len(non)}"
          + (f" FAILS_AT={','.join(map(str, bad))}" if bad else '') + (f" DISAGREE={disagree}" if disagree else ''), flush=True)
