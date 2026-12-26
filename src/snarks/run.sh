#!/bin/bash
# run.sh N flags res mod : generate part res/mod of connected cubic graphs on N vertices and test them
cd "$(dirname "$0")"
nauty-geng -cq -d3 -D3 $2 $1 $3/$4 | ./snirr > out_$1_$3_$4.txt 2>&1
echo done >> out_$1_$3_$4.txt
