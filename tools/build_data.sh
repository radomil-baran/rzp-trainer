#!/bin/sh
# Rebuilds data/*.txt: every RZP case, all DR solutions of up to 7 moves that start with a non-U/D move.
# Needs: python3 with tools/cube.py-style model (see tables.py), gcc.
set -e
cd "$(dirname "$0")"
python3 tables.py            # writes tables.bin (move tables for corner orientation, edge orientation, E-slice)
gcc -O2 -o core core.c
for d in 3c2e:3:1 3c4e:3:2 3c6e:3:3 4c2e:4:1 4c4e:4:2 4c6e:4:3 5c4e:5:2 5c6e:5:3 6c6e:6:3 7c8e:7:4 8c8e:8:4; do
  n=${d%%:*}; r=${d#*:}; c=${r%%:*}; k=${r#*:}
  ./core $c $k 7 tmp_$n.txt
  grep ':' tmp_$n.txt > ../data/$n.txt; rm tmp_$n.txt
done
