#!/bin/sh
set -e
gcc -O2 -o solve964 solve964.c
nice -n 10 ./solve964 100000000 100 > results964.csv
grep '^#' results964.csv
python3 verify.py
