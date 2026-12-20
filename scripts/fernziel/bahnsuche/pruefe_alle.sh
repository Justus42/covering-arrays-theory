#!/bin/bash
# Prueft die abgelegten Arrays mit eigenem Pruefer, ca_verify (ca-tools) und den Repo-Verifiern,
# jeweils mit Negativkontrolle (letzte Zeile gestrichen). Aufruf aus dem Repo-Wurzelverzeichnis:
#   CA_TOOLS=/pfad/zu/ca-tools bash scripts/fernziel/bahnsuche/pruefe_alle.sh
set -u
D=scripts/fernziel/bahnsuche; CT=${CA_TOOLS:?}
TMP=$(mktemp -d); gcc -O2 -o $TMP/ca_verify_ct $CT/ca_verify.c -lpthread
echo "# $(date -u +%FT%TZ) ca-tools $(git -C $CT rev-parse HEAD) ca_verify.c $(sha256sum $CT/ca_verify.c | cut -c1-64)"
run(){ local t0=$(date +%s.%N); "$@" >/dev/null 2>&1; local rc=$?; printf '%s | rc=%d | %.2fs\n' "$*" $rc $(echo "$(date +%s.%N)-$t0" | bc); }
for spec in "CA_380_4_6_4_z4.txt 4 6 4 380" "CA_4550_5_7_5_z5tc.txt 5 7 5 4550"; do
  set -- $spec; f=$D/out/$1; t=$2; k=$3; v=$4; n=$5
  echo "## $1 sha256 $(sha256sum $f | cut -c1-64)"
  run python3 $D/pruef.py $f $t $k $v
  run $TMP/ca_verify_ct $f $t $v
  run ./verifiers/ca_verify $f $t $v
  run python3 verifiers/verify_independent.py $f $t $v -n $n -k $k
  head -n -1 $f > $TMP/neg.txt; echo "# Negativkontrolle (letzte Zeile gestrichen), erwartet rc=1"
  run python3 $D/pruef.py $TMP/neg.txt $t $k $v
  run $TMP/ca_verify_ct $TMP/neg.txt $t $v
  run ./verifiers/ca_verify $TMP/neg.txt $t $v
  run python3 verifiers/verify_independent.py $TMP/neg.txt $t $v -n $((n-1)) -k $k
done
rm -rf $TMP
