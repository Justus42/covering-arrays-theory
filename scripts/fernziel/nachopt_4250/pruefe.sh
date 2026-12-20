#!/bin/bash
# Prueft das Startarray mit eigenem Pruefer, ca_verify (ca-tools) und den Repo-Verifiern, dazu
# Negativkontrolle (Zeile 1876 = Index 1875 gestrichen, erwartet rc=1). Aus dem Repo-Wurzelverzeichnis:
#   CA_TOOLS=/pfad/zu/ca-tools bash scripts/fernziel/nachopt_4250/pruefe.sh
set -u; D=scripts/fernziel/nachopt_4250; CT=${CA_TOOLS:?}; F=results/phase7/CA_4250_5_7_5.txt
TMP=$(mktemp -d); gcc -O2 -o $TMP/ca_verify_ct $CT/ca_verify.c -lpthread
echo "# $(date -u +%FT%TZ) ca-tools $(git -C $CT rev-parse HEAD) ca_verify.c $(sha256sum $CT/ca_verify.c | cut -c1-64)"
run(){ local t0=$(date +%s.%N); "$@" >/dev/null 2>&1; local rc=$?; printf '%s | rc=%d | %.2fs\n' "$*" $rc $(echo "$(date +%s.%N)-$t0" | bc); }
echo "## $F sha256 $(sha256sum $F | cut -c1-64)"
run python3 $D/pruef.py $F 5 7 5 4250
run $TMP/ca_verify_ct $F 5 5
run ./verifiers/ca_verify $F 5 5
run python3 verifiers/verify_independent.py $F 5 5 -n 4250 -k 7
sed '1876d' $F > $TMP/neg.txt; echo "# Negativkontrolle (Zeile 1876 gestrichen, N=4249), erwartet rc=1"
run python3 $D/pruef.py $TMP/neg.txt 5 7 5 4249
run $TMP/ca_verify_ct $TMP/neg.txt 5 5
run ./verifiers/ca_verify $TMP/neg.txt 5 5
run python3 verifiers/verify_independent.py $TMP/neg.txt 5 5 -n 4249 -k 7
rm -rf $TMP
