#!/bin/bash
# Runde 2: SA-Nachoptimierung (gsa, Endzustand gespeichert), danach LNS ab Endzustand. Gesamt ca. 35 min.
cd "$(dirname "$0")"
export GSA_CYC=300
chain(){ # q k N start seed T0 tag r tl
  ./gsa $1 $2 0 $3 0 grp/triv_$1_$2.txt $5 1200 $6 out/$7 start/$4 > out/$7.log 2>&1
  fin=$(ls out/$7_final_unc*.txt | head -1)
  python3 lns.py $fin $1 $5 900 $8 $9 out/$7_lns $3 > out/$7_lns.log 2>&1 ; }
chain 7 9 468 p7_r2.txt 51 1 c7_r2 14 8 &
chain 7 9 468 p7_r3.txt 52 1 c7_r3 14 8 &
chain 9 11 944 p9_r0.txt 53 30 c9_r0 16 20 &
python3 lns.py start/CA_945_3_11_9.txt 9 54 2100 20 30 out/l9_b > out/l9_b.log 2>&1 &
wait
