#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 orbits.py > orbits.out
c++ -O3 -std=c++17 hist.cpp -o hist
python3 verify.py > result.out
python3 quotient_control.py >> result.out
cat orbits.out result.out
diff -u ref/orbits.out orbits.out
diff -u ref/result.out result.out
