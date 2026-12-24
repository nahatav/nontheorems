#!/bin/bash
# drive.sh SCRATCH FIRSTSEED TOTALSECONDS WORKERS : restart workers with new seeds until time is up
end=$((SECONDS+$3)); for w in $(seq 1 $4); do ( i=0; while [ $SECONDS -lt $end ]; do left=$((end-SECONDS)); python src/agf/hunt.py "$1" $(($2+w*1000+i)) $((left<40?left:40)) >> "$1/run_$2_$w.txt" 2>/dev/null; i=$((i+1)); done ) & done; wait
