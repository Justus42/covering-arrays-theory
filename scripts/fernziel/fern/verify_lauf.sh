#!/bin/sh
# Dual-Verifikation der in IDEEN-FERN gebauten Arrays (Positivkontrollen, keine Rekorde; nichts wird nach results/ gelegt).
# Aufruf (Repo-Wurzel): sh scripts/fernziel/fern/verify_lauf.sh ARR_DIR ELL_DIR > docs/fernziel/fern/verify.txt
# ARR_DIR enthaelt: polychrom_q3_n5_M5.txt (polychrom_n.py 3 5 5 120, im ARR_DIR aufgerufen) und die drei Faser-Arrays:
#   faser_array.py 4 "10" "0,1,2,3;0,1,3,6;0,1,5,6;0,1,5,8;0,2,4,6" ARR_DIR/faser_q4_n5_Z10.txt
#   faser_array.py 5 "2,2,2,2" "0,1,2,4,8;0,1,2,4,15;0,1,2,8,15;0,1,4,8,15;0,2,4,8,15;0,3,5,9,14" ARR_DIR/faser_q5_n6_Z2hoch4.txt
#   faser_array.py 5 "5,5" "0,1,2,3,4;0,5,10,15,20;0,6,12,18,24;0,7,14,16,23;0,8,11,19,22;0,9,13,17,21" ARR_DIR/faser_q5_n6_Z5xZ5.txt
# ELL_DIR: Ausgabe von ell_tensor.py --out ELL_DIR
V() { f=$1; t=$2; k=$3; v=$4; N=$(wc -l < "$f")
  ./verifiers/ca_verify "$f" $t $v > /dev/null 2>&1; a=$?
  python3 verifiers/verify_independent.py "$f" $t $v -n $N -k $k > /dev/null 2>&1; b=$?
  grep -v "^0 0 " "$f" > "$f.neg"; ./verifiers/ca_verify "$f.neg" $t $v > /dev/null 2>&1; c=$?
  python3 verifiers/verify_independent.py "$f.neg" $t $v -n $(wc -l < "$f.neg") -k $k > /dev/null 2>&1; d=$?; rm -f "$f.neg"
  echo "$(basename "$f") N=$N t=$t k=$k v=$v ca_verify=$a verify_independent=$b | NEG(ohne Zeilen mit Praefix 0 0) ca_verify=$c verify_independent=$d | sha256 $(sha256sum "$f" | cut -d' ' -f1)"; }
V "$1"/polychrom_q3_n5_M5.txt 3 5 3
V "$1"/faser_q4_n5_Z10.txt 3 5 4
V "$1"/faser_q5_n6_Z2hoch4.txt 4 6 5
V "$1"/faser_q5_n6_Z5xZ5.txt 4 6 5
V "$2"/ell_s3_n5.txt 3 5 4
V "$2"/ell_s4_n7.txt 5 7 5
V "$2"/ell_s5_n7.txt 5 7 6
V "$2"/ell_s7_n7.txt 5 7 8
