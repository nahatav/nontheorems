#!/bin/bash
# usage: dedupe.sh raw.txt out_edges.txt ; keeps one graph per isomorphism class not already in seen_canon.txt
cd "$(dirname "$0")"; touch seen_canon.txt
tr -d "\r" < "$1" > /tmp/hc_raw.$$; cut -d" " -f1 /tmp/hc_raw.$$ > /tmp/hc_names.$$; cut -d" " -f2 /tmp/hc_raw.$$ > /tmp/hc_g6.$$
nauty-labelg -q /tmp/hc_g6.$$ > /tmp/hc_can.$$ || { echo "labelg failed"; rm -f /tmp/hc_*.$$; exit 1; }
[ $(wc -l < /tmp/hc_can.$$) -eq $(wc -l < /tmp/hc_g6.$$) ] || { echo "count mismatch"; rm -f /tmp/hc_*.$$; exit 1; }
paste -d' ' /tmp/hc_can.$$ /tmp/hc_names.$$ /tmp/hc_g6.$$ | sort -u -k1,1 | awk 'FILENAME==ARGV[1]{s[$1]=1;next} !($1 in s)' seen_canon.txt - > /tmp/hc_new.$$
cut -d' ' -f1 /tmp/hc_new.$$ >> seen_canon.txt
awk '{print $2, $3}' /tmp/hc_new.$$ | python3 -c "
import sys, networkx as nx
for l in sys.stdin:
    nm, g = l.split(); G = nx.from_graph6_bytes(g.encode())
    print(nm, G.number_of_nodes(), G.number_of_edges(), ' '.join(f'{u} {v}' for u, v in G.edges()))
" > "$2"
wc -l < "$2"; rm -f /tmp/hc_*.$$
