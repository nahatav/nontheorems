# usage: run_chunks.sh NAME PROCS MOD CHECKER GENG_FLAGS N   -- resumable: finished chunks are skipped.
NAME=$1; P=$2; M=$3; CH=$4; FL=$5; N=$6; O=~/hunt/out/$NAME; mkdir -p $O; export M CH FL N O
seq 0 $((M-1)) | nice -n 10 xargs -P $P -I{} bash -c '[ -s $O/{}.txt ] || { set -o pipefail; nauty-geng $FL $N {}/$M 2>/dev/null | ~/hunt/bin/$CH > $O/{}.part && mv $O/{}.part $O/{}.txt; }'
cd $O; echo "$NAME chunks $(ls | grep -c txt)/$M graphs $(cat *.txt | grep DONE | sed 's/.*graphs=\([0-9]*\).*/\1/' | paste -sd+ | bc) hits $(cat *.txt | grep -c HIT)"; grep -h HIT *.txt | head -20
