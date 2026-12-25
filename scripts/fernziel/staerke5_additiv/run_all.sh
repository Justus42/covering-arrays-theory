#!/bin/sh
# Reproduces the computations of STAERKE5_ADDITIV_FABLE.md (orders 9, 25 complete; order 27 with two triples per pair orbit).
# Deterministic. About 40 minutes on 4 cores. Writes output.txt.
set -e
cd "$(dirname "$0")"
for f in spreads classify stab arcs check2 check2_27 inv3 arcs27; do gcc -O2 -w -o $f $f.c; done
{
echo "== order 9: spread sets, classes, stabilizers =="
./spreads 3 s9.txt 2>&1; ./classify 3 s9.txt > c9.txt 2>cl9.err; cat cl9.err; ./stab 3 < c9.txt
echo "== order 9: arcs of the form (all pair orbits) =="
./arcs 3 < c9.txt | grep -E '^[SO]'
echo "== order 9: second program (Python) =="
python3 check_arcs.py 3 c9.txt
echo "== order 25: spread sets, classes, stabilizers =="
./spreads 5 s25.txt 2>&1; ./classify 5 s25.txt > c25.txt 2>cl25.err; cat cl25.err; ./stab 5 < c25.txt
echo "== determinant product (Lemma WS), orders 9 and 25 =="
python3 detprod.py 3 c9.txt; python3 detprod.py 5 c25.txt
echo "== order 25: arcs of the form, all 21 classes, all pair orbits =="
rm -rf tmp25; mkdir tmp25; split -l 1 -d -a 2 c25.txt tmp25/plane_
ls tmp25/plane_?? | xargs -P 4 -I{} sh -c './arcs 5 < {} > {}.out'
cat tmp25/plane_??.out
echo "== order 25: second program (C), PG(2,25) and three non-Desarguesian cases =="
(sort -k2,2n c25.txt | head -1 | ./check2 5 0 1 > chk_a.tmp) &
(grep '^7 ' c25.txt | ./check2 5 0 1 > chk_b.tmp) &
(grep '^1 ' c25.txt | ./check2 5 3 20 > chk_c.tmp) &
(grep '^5362 ' c25.txt | ./check2 5 10 25 > chk_d.tmp) &
wait; cat chk_a.tmp chk_b.tmp chk_c.tmp chk_d.tmp; rm -f chk_?.tmp
echo "== order 27: representatives: spread check, shear classes, invariants, stabilizers =="
python3 verify27.py; ./inv3 h < reps27.txt | cut -c1-33; ./inv3 s < reps27.txt
echo "== order 27: arcs of the form, two triple classes per pair orbit =="
rm -rf tmp27; mkdir tmp27; for i in 1 2 3 4 5 6 7; do sed -n "${i}p" reps27.txt > tmp27/rep_$i; done
ls tmp27/rep_? | xargs -P 4 -I{} sh -c './arcs27 0 2 < {} > {}.out'
for i in 1 2 3 4 5 6 7; do echo "representative $i"; cat tmp27/rep_$i.out; done
echo "== sanity check of Lemma 1, Lemma D and the counting identities on the conic near-plane over GF(9) =="
python3 check_moments.py
} > output.txt 2>&1
rm -rf tmp25 tmp27 cl9.err cl25.err s9.txt s25.txt
echo done
