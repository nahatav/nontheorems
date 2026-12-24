#!/bin/bash
# drive2.sh SCRATCH FIRSTSEED TOTALSECONDS WORKERS NMIN NMAX : hunt2 workers, restarted after a solver crash
end=$((SECONDS+$3)); for w in $(seq 1 $4); do ( i=0; while [ $((end-SECONDS)) -gt 15 ]; do left=$((end-SECONDS)); python src/agf/hunt2.py "$1" $(($2+w*1000+i)) $((left<120?left:120)) $5 $6 >> "$1/run2_$2_$w.txt" 2>/dev/null; i=$((i+1)); done ) 2>/dev/null & done; wait; echo finished
