#!/bin/bash
# kontrolle_kern_klassen.sh <q>: Positivkontrolle der Zerlegung. Je Lam-Klasse das Modell kern mit --nur-W
# (ohne lateinische Fortsetzung, = stern_kern.py mit festem Lam). Lösungen werden mit pruefe_kern.py nachgeprüft.
set -u
q=$1; : "${KISSAT:?}"
tmp=$(mktemp -d)
grep -v '^#' roh/lam_klassen_q$q.txt | awk '{print NR, $1}' | while read i lam; do
  python3 stern_cnf.py $q --modell kern --nur-W --lam $lam > $tmp/c.cnf
  "$KISSAT" -q --time=600 $tmp/c.cnf > $tmp/o.txt; rc=$?
  p=""; [ $rc = 10 ] && p=$(python3 pruefe_kern.py $tmp/c.cnf $tmp/o.txt)
  printf "%03d %s exit=%s %s\n" $i $lam $rc "$p"
done
rm -rf "$tmp"
