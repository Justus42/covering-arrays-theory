#!/bin/bash
# dualverify.sh <array> <N>   -- beide Repo-Verifier, t=4, v=4, k=6; schreibt Exit-Codes und Zeiten
R=$(git rev-parse --show-toplevel)
f=$1; n=$2
echo "# $(date -u +%FT%TZ) $f N=$n sha256=$(sha256sum $f | cut -d' ' -f1)"
s=$(date +%s.%N); $R/verifiers/ca_verify $f 4 4 >/dev/null 2>&1; e1=$?; t1=$(echo "$(date +%s.%N)-$s"|bc)
echo "ca_verify $f 4 4 -> exit $e1 (${t1}s)"
s=$(date +%s.%N); python3 $R/verifiers/verify_independent.py $f 4 4 -n $n -k 6 >/dev/null 2>&1; e2=$?; t2=$(echo "$(date +%s.%N)-$s"|bc)
echo "verify_independent.py $f 4 4 -n $n -k 6 -> exit $e2 (${t2}s)"
