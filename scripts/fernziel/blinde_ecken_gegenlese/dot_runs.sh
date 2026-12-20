#!/bin/sh
# Nachlauf von Dots Patches (scripts/fernziel/blinde_ecken/) auf enum686.c (Blob 0ef6f6b5...),
# mit und ohne blind_proves (NOBLIND=1), plus Audit der Beschneidung (mk_audit.py) und Negativkontrolle.
# Aufruf aus diesem Verzeichnis: ./dot_runs.sh  -> logs/dot_*.log, logs/audit*.log   (ca. 5 min)
set -e
cd "$(dirname "$0")"
R=$(git rev-parse --show-toplevel)
mkdir -p build logs
git -C "$R" show 0ef6f6b5dd032bf1ed3ada817a96cf3943a0d926 > build/enum686.c
patch -s -o build/ca-dedup.c build/enum686.c < "$R/scripts/fernziel/blinde_ecken/ca-dedup.patch"
patch -s -o build/ca-dedup-nine.c build/enum686.c < "$R/scripts/fernziel/blinde_ecken/ca-dedup-nine.patch"
python3 mk_audit.py build/ca-dedup-nine.c build/audit-nine.c
python3 mk_audit.py build/ca-dedup-nine.c build/audit-kaputt.c --kaputt
cmp build/audit-nine.c audit-nine.c
for f in ca-dedup ca-dedup-nine audit-nine audit-kaputt; do cc -O3 -march=native build/$f.c -o build/$f; done
B=./build
: > logs/dot_q6_mit.log; : > logs/dot_q6_ohne.log; : > logs/audit_q6.log; : > logs/dot_q6_k23.log
for a in "4 =1268" "5 =1378" "6 =1488" "7 =1598" "8 =1708" "9 =1818" "10 =1928" "11 =2038"; do
  set -- $a
  $B/ca-dedup-nine 6 $1 $1 $2 2>/dev/null >> logs/dot_q6_mit.log
  NOBLIND=1 $B/ca-dedup-nine 6 $1 $1 $2 2>/dev/null >> logs/dot_q6_ohne.log
  $B/audit-nine 6 $1 $1 $2 2>/dev/null >> logs/audit_q6.log
done
for a in "2 =680" "3 =1096"; do set -- $a
  $B/ca-dedup 6 $1 $1 $2 2>/dev/null >> logs/dot_q6_k23.log
  $B/audit-nine 6 $1 $1 $2 2>/dev/null >> logs/audit_q6.log
done
for a in "1 =195" "2 =431" "3 =706" "4 =1022" "5 =1034" "6 =1022" "7 =1010" "8 =998"; do set -- $a
  $B/ca-dedup 5 $1 $1 $2 2>/dev/null; done > logs/dot_q5.log
{ $B/audit-kaputt 6 3 3 =1096 2>/dev/null; $B/audit-kaputt 6 4 4 =1268 2>/dev/null; } | grep AUDIT > logs/audit_kaputt.log
