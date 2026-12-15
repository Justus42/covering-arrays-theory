#!/bin/sh
# Reproduction of KOPPLUNG-575 (all outputs to out/). gcc, -O2, no external libraries.
set -e
cd "$(dirname "$0")"
mkdir -p build out
cc -O2 -o build/enum575 enum575.c
cc -O2 -o build/bf575 bf575.c
# main certificate: (K5) with c = 5, beta = 5/3, alpha = 15/7, all k <= 7 (k >= 8 by identity)
./build/enum575 5 5 1                > out/enum_q5_c5.txt
# equality sets (threshold 51/10) and exact per-k minima (threshold 7, restricted to k <= 7)
./build/enum575 5 51 10              > out/enum_q5_c51_10.txt
DUMP575=1 ./build/enum575 5 51 10 | grep DUMP > out/enum_q5_c51_10_dump.txt
./build/enum575 5 7 1 10 6 7         > out/enum_q5_c7_minima.txt
# repetition price variation (c = 5): 3/2 and 19/10
./build/enum575 5 5 1 3 2            > out/enum_q5_c5_beta3_2.txt
./build/enum575 5 5 1 19 10          > out/enum_q5_c5_beta19_10.txt
# q = 4 control against (J4): minima 30/40/60/91/112 (x 12 / 60 scaling), and c = 4 empty
./build/enum575 4 7 1 8 5 5          > out/enum_q4_c7_minima.txt
./build/enum575 4 4 1                > out/enum_q4_c4.txt
# second implementation (direct 3D counts, symmetry only)
./build/bf575 4 5                    > out/bf_q4_k5.txt
./build/bf575 5 4                    > out/bf_q5_k4.txt
for p in 0 1 2 3; do ./build/bf575 5 5 5 $p 4 > out/bf_q5_k5_part$p.txt & done; wait
# reference counts, identity, positive / negative controls, balance and optimality
python3 ctrl575.py sets                                   > out/ctrl_sets.txt
python3 ctrl575.py identity 20261215 3000                 > out/ctrl_identity.txt
python3 ctrl575.py array ../../../results/phase7/CA_4250_5_7_5.txt > out/ctrl_CA4250.txt
python3 mkcontrols.py ../../../results/phase7/CA_4250_5_7_5.txt build
python3 ctrl575.py array build/CA_4253_plus3.txt         > out/ctrl_CA4253_plus3.txt
if python3 ctrl575.py array build/CA_4249_minus1.txt > out/ctrl_CA4249_minus1_NEG.txt 2>&1; then echo "NEG control did not fire"; exit 1; else echo "NEG control fired (exit $?)" >> out/ctrl_CA4249_minus1_NEG.txt; fi
python3 bilanz575.py                                       > out/bilanz.txt
echo done
