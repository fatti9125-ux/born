#!/bin/bash
# render in 4 independent parts at the same time, then join with the soundtrack.  usage: render2.sh [start end]
set -e; cd "$(dirname "$0")/../dada"; mkdir -p fr
TOT=$(python3 -c "import json;print(round(json.load(open('tl.json'))['dur']*30))"); A=${1:-0}; Z=${2:-$TOT}; n=$(( (Z-A+3)/4 )); p=()
for k in 0 1 2 3; do a=$((A+k*n)); b=$((a+n)); [ $b -gt $Z ] && b=$Z; python3 ../tools/film2.py fr $a $b > r$k.log 2>&1 & p+=($!); done
for x in "${p[@]}"; do wait $x; done; echo "frames: $(ls fr | wc -l) of $TOT"
