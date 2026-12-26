#!/bin/bash
cd "$(dirname "$0")"; f=$1; shift
for nm in "$@"; do k=$(python3 vtcheck.py $f $nm | nauty-labelg -q -f0 2>/dev/null | sort -u | wc -l); echo "$nm forms=$k"; done
