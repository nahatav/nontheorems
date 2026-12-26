B=~/hunt/bin; T=~/hunt/test; cd $T
t(){ local s=$(date +%s.%N); eval "$2"; echo "$1: $(echo "$(date +%s.%N)-$s" | python3 -c 'print(round(eval(input()),1))')s"; }
(t "wowii n<=9" '(for n in 3 4 5 6 7 8 9; do nauty-geng -cq $n; done) | $B/wowii | tail -8') > s1 2>&1 &
(t "wowii n=10 chunk 3/200" 'nauty-geng -cq 10 3/200 | $B/wowii | tail -5') > s2 2>&1 &
(t "wowii n=11 chunk 7/20000" 'nauty-geng -cq 11 7/20000 | timeout 70 $B/wowii | tail -5') > s3 2>&1 &
(t "w133 n=4..12" 'for n in 4 5 6 7 8 9 10 11 12; do echo -n "n=$n "; nauty-geng -cfq $n | $B/w133 | tail -3; done') > s4 2>&1 &
(t "e699 to 2e6" 'OMP_NUM_THREADS=4 timeout 70 $B/e699 4 2000000 | tail -30') > s5 2>&1 &
wait; cat s1 s2 s3 s4 s5
