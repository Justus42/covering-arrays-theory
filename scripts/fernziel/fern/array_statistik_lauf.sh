#!/bin/sh
# Lauf FERN-STAT (IDEEN-FERN, 08.12.2026). Aufruf (Repo-Wurzel):
#   sh scripts/fernziel/fern/array_statistik_lauf.sh TABELLE_4_6_4 ELL_DIR > docs/fernziel/fern/array_statistik.txt
# TABELLE_4_6_4: CA_340_4_6_4.txt aus ca-tools (Commit 35de174, SHA-256 dd10b6b7...de20b); ELL_DIR: Ausgabe von ell_tensor.py --out
set -e
P=scripts/fernziel/fern/array_statistik.py
B=docs/fernziel/r3r4/b2
echo "# Array-Statistik: Hinderniszeugen C_lin, Tabellen-Arrays, beste Rang-Arrays (b2), RS-RATIONAL, elliptische Tensor-Arrays"
python3 $P clin:3 clin:4 clin:5
python3 $P "Tabelle(4,6,4)":4:"$1" "Tabelle(5,7,5)":5:results/phase7/CA_4250_5_7_5.txt
python3 $P "b2_s2_n5(t=q=3)":3:$B/rang2_s2_n5.txt.gz "b2_s3_n6(t=q=4)":4:$B/rang2_s3_n6.txt.gz "b2_s4_n7(t=q=5)":5:$B/rang2_s4_n7.txt.gz
python3 $P "b2_s2_n6(t=4>q=3)":3:$B/rang2_s2_n6.txt.gz "b2_s3_n7(t=5>q=4)":4:$B/rang2_s3_n7.txt.gz
python3 $P "b2_s3_n5(t=3<q=4)":4:$B/rang2_s3_n5.txt.gz "b2_s4_n5(t=3<q=5)":5:$B/rang2_s4_n5.txt.gz
python3 $P "RS-RATIONAL_s5_n5(q=6,t=3)":6:"$2"/ell_s5_n5.txt "RS-RATIONAL_s7_n5(q=8,t=3)":8:"$2"/ell_s7_n5.txt
python3 $P "ELL_s4_n7(t=q=5)":5:"$2"/ell_s4_n7.txt "ELL_s5_n7(q=6,t=5)":6:"$2"/ell_s5_n7.txt
