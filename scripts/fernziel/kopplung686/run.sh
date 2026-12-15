#!/bin/sh
# Reproduction of KOPPLUNG-686 (outputs to out/).  gcc/g++, std only; python3 stdlib only.
# Usage: ./run.sh [--long]   (--long adds B minima for q = 6 and A without (P2) for k = 7, 8, 9)
set -e
cd "$(dirname "$0")"
mkdir -p build out
cc  -O3 -march=native -o build/enum686 enum686.c
g++ -O3 -march=native -std=c++17 -o build/bf686 bf686.cpp
cc  -O2 -o build/ctrl686 ctrl686.c
MIN6==336,504,567,672,875,1200,1469,1682,1839
MIN5==189,252,315,432,618,762,864
# --- implementation A (enum686) ---
./build/enum686 6 1 9 6 1      > out/enum_q6_c6.txt        2> out/enum_q6_c6.err      # MAIN: (K6), c = 6, k <= 9
./build/enum686 6 1 9 61 10    > out/enum_q6_c61_10.txt    2> out/enum_q6_c61_10.err  # equality sets (S_2)
DUMP686=1 ./build/enum686 6 1 9 61 10 2>/dev/null | grep DUMP > out/enum_q6_c61_10_dump.txt
./build/enum686 6 1 9 $MIN6    > out/enum_q6_minima.txt    2> out/enum_q6_minima.err  # exact minima (L <= M_k)
./build/enum686 6 1 9 7 1      > out/enum_q6_c7.txt        2> out/enum_q6_c7.err      # negative control c = 7
./build/enum686 5 1 7 5 1      > out/enum_q5_c5.txt        2> /dev/null               # q = 5 control (K5): empty
./build/enum686 5 1 7 $MIN5    > out/enum_q5_minima.txt    2> /dev/null               # q = 5 minima 189..864
./build/enum686 4 1 5 10 1     > out/enum_q4_c10.txt       2> /dev/null               # q = 4 minima (J4 x 6)
# --- ablation: identity bound switched off, 'under' must be unchanged ---
NOPRUNE686=1 ./build/enum686 5 1 7 7 1  > out/abl_q5_c7.txt  2> /dev/null
./build/enum686 5 1 7 7 1               > out/pr_q5_c7.txt   2> /dev/null
NOPRUNE686=1 ./build/enum686 6 1 6 7 1  > out/abl_q6_c7.txt  2> /dev/null
NOPRUNE686=1 ./build/enum686 6 1 2 20 1 > out/abl_q6_c20.txt 2> /dev/null
./build/enum686 6 1 2 20 1              > out/pr_q6_c20.txt  2> /dev/null
NOPRUNE686=1 ./build/enum686 6 1 6 6 1  > out/abl_q6_c6_k1_6.txt 2> /dev/null   # MAIN without (P2), k <= 6
if [ "$1" = "--long" ]; then   # first runs of these are archived in out/long_*.txt
  for k in 7 8; do NOPRUNE686=1 ./build/enum686 6 $k $k 6 1 > out/long_abl_q6_c6_k$k.txt 2> out/long_abl_q6_c6_k$k.err; done
  for p in 0 1 2 3; do NOPRUNE686=1 ./build/enum686 6 9 9 6 1 $p 4 > out/long_abl_q6_c6_k9_p$p.txt 2> out/long_abl_q6_c6_k9_p$p.err & done; wait
fi
# --- implementation B (bf686) ---
./build/bf686 6 1 9 6 1        > out/bf_q6_c6.txt          2> out/bf_q6_c6.err        # MAIN, second program
if [ "$1" = "--long" ]; then ./build/bf686 6 1 9 $MIN6 > out/long_bf_q6_minima.txt 2> out/long_bf_q6_minima.err; fi   # first run stopped after k = 5 (out/long_bf_q6_minima_k1_5.*)
./build/bf686 5 1 7 $MIN5      > out/bf_q5_minima.txt      2> /dev/null
./build/bf686 4 1 5 10 1       > out/bf_q4_c10.txt         2> /dev/null
# --- witnesses recounted directly in the cube ---
python3 wit686.py out/enum_q6_minima.txt out/enum_q5_minima.txt out/enum_q4_c10.txt > out/witnesses.txt
# --- controls on explicit arrays ---
python3 mkctrl686.py build/ctrl > out/ctrl_make.txt
./build/ctrl686 build/ctrl/CA_RS7_6_8_6.txt 6        > out/ctrl_RS7.txt
./build/ctrl686 build/ctrl/CA_RS7_plus3_6_8_6.txt 6  > out/ctrl_RS7_plus3.txt
./build/ctrl686 build/ctrl/CA_PAR_6_8_6.txt 6        > out/ctrl_PAR.txt
if ./build/ctrl686 build/ctrl/CA_RS7_minus1_6_8_6.txt 6 > out/ctrl_RS7_minus1_NEG.txt; then echo "NEG control did not fire"; exit 1; else echo "NEG control fired" >> out/ctrl_RS7_minus1_NEG.txt; fi
sha256sum build/ctrl/*.txt > out/ctrl_arrays.sha256
# repository verifiers (read-only; binary built from verifiers/ca_verify.c as documented there)
V=../../../verifiers
for f in RS7 RS7_plus3; do
  $V/ca_verify build/ctrl/CA_${f}_6_8_6.txt 6 6 > out/verify_${f}.txt 2>&1
  python3 $V/verify_independent.py build/ctrl/CA_${f}_6_8_6.txt 6 6 -k 8 >> out/verify_${f}.txt 2>&1
done
if $V/ca_verify build/ctrl/CA_RS7_minus1_6_8_6.txt 6 6 > out/verify_RS7_minus1_NEG.txt 2>&1; then echo "NEG verifier did not fire"; exit 1; else echo "NEG verifier fired" >> out/verify_RS7_minus1_NEG.txt; fi
python3 bilanz686.py > out/bilanz.txt
sha256sum enum686.c bf686.cpp ctrl686.c mkctrl686.py wit686.py bilanz686.py run.sh out/*.txt out/*.err out/*.sha256 2>/dev/null | grep -v SHA256SUMS > out/SHA256SUMS
echo done
