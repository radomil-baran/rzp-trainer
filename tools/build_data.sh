#!/bin/sh
# Rebuilds data/*.txt: for every RZP (XcYe), every case and all DR solutions of up to 7 moves
# that start with a move other than U/D. Needs python3 and gcc.
set -e
cd "$(dirname "$0")"
python3 tables.py            # writes tables.bin (move tables: corner orientation, edge orientation, E-slice positions)
gcc -O2 -o core core.c
for c in 0 2 3 4 5 6 7 8; do
  for k in 0 1 2 3 4; do
    [ "$c" = 0 ] && [ "$k" = 0 ] && continue          # 0c0e is DR already
    n="${c}c$((2*k))e"
    ./core $c $k 7 tmp_$n.txt
    grep ':' tmp_$n.txt > ../data/$n.txt || true
    rm tmp_$n.txt
    [ -s ../data/$n.txt ] || rm ../data/$n.txt        # no solution of 7 moves or less (2c8e, 6c0e, 7c0e)
  done
done
