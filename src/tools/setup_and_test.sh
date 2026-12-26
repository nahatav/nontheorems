# Build into ~/hunt/bin and cross-check every invariant against brute force (parts run in parallel).
cd "$(dirname "$0")/../.."; B=~/hunt/bin; T=~/hunt/test; mkdir -p $B $T; rm -f $T/*
g++ -O3 -march=native -o $B/wowii src/wowii/wowii.cpp & g++ -O3 -march=native -o $B/w133 src/wowii/w133.cpp & g++ -O3 -march=native -fopenmp -o $B/e699 src/erdos699/e699.cpp & wait
(for n in 3 4 5 6; do nauty-geng -cq $n; done; nauty-geng -cq 7 | awk 'NR%6==0') > $T/g1
for k in 0 1 2 3; do (awk "NR%4==$k" $T/g1 | $B/wowii dump | timeout 80 python3 verify/check_invariants.py wowii > $T/wowii$k 2>&1 || echo "FAILED/TIMEOUT part $k" >> $T/wowii$k) & done
((for n in 4 5 6 7 8 9; do nauty-geng -cfq $n; done) | $B/w133 dump | timeout 80 python3 verify/check_invariants.py w133 > $T/w133 2>&1 || echo FAILED >> $T/w133) &
($B/e699 4 120 | grep -v DONE | sort > $T/c1; timeout 80 python3 verify/check_699.py 120 | sort > $T/c2; cmp $T/c1 $T/c2 && echo "699 matches brute force to n=120: $(wc -l < $T/c1) strict exceptions"; head -20 $T/c1) > $T/e699 2>&1 &
wait; tail -n 25 $T/wowii? $T/w133 $T/e699
