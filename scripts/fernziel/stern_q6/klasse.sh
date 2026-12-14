#!/bin/bash
# klasse.sh <q> <idx> <Lam> <zeit>: eine Lam-Klasse (Modell kern, Lam fest) mit Kissat lösen.
# Umgebung: KISSAT, DRATTRIM (Pfade), PROOF=1: DRAT schreiben und bei UNSAT mit drat-trim prüfen.
set -u
q=$1; idx=$2; lam=$3; zeit=$4
: "${KISSAT:?}"; : "${DRATTRIM:?}"
c=cnf/zq$q/k$idx.cnf; r=roh/zerlegung_q$q/k$idx.txt; d=cnf/zq$q/k$idx.drat
python3 stern_cnf.py $q --modell kern --lam $lam > $c
extra=""; [ "${PROOF:-0}" = 1 ] && extra="--no-binary $d"
{
  echo "# $(date -u +%FT%TZ) Klasse $idx Lam=$lam: kissat --time=$zeit $c $extra"
  echo "# sha256 cnf: $(sha256sum $c | cut -d' ' -f1)"
  s=$(date +%s.%N); "$KISSAT" --time=$zeit $c $extra; rc=$?; e=$(date +%s.%N)
  echo "# exit=$rc wall=$(echo "$e - $s" | bc) s"
  if [ "${PROOF:-0}" = 1 ] && [ $rc = 20 ]; then
    echo "# drat sha256: $(sha256sum $d | cut -d' ' -f1) bytes: $(stat -c %s $d)"
    s=$(date +%s.%N)
    "$DRATTRIM" $c $d -t 100000 > $d.log 2>&1
    e=$(date +%s.%N)
    grep -ao 's VERIFIED\|s NOT VERIFIED\|verification time: [0-9.]* seconds' $d.log | sed 's/^/# drat-trim: /'
    echo "# drat-trim wall=$(echo "$e - $s" | bc) s"
  fi
} > $r 2>&1
v=$(grep -o 's VERIFIED\|s NOT VERIFIED' $r | head -1)
[ $rc = 20 ] && [ "$v" = "s VERIFIED" ] && rm -f $c $d $d.log
echo "$idx $lam exit=$rc ${v:-ohne_drat} $(grep -o '^# exit=[0-9]* wall=[^ ]*' $r | cut -d' ' -f3)"
