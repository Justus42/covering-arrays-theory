#!/usr/bin/env bash
# KORANG4-SUCHE: Treffer an einer Rekordschwelle ausrollen und nach RULES.md §3 dual pruefen.
# Usage: ./korang4_treffer.sh <ergebnis.json> <zielordner>   (ca_verify wird ausserhalb des Repos kompiliert)
set -euo pipefail
cd "$(dirname "$0")"
J="$1"; Z="$2"; mkdir -p "$Z"
R=$(git rev-parse --show-toplevel)
q=$(python3 -c "import json;print(json.load(open('$J'))['q'])")
TMPB=$(mktemp -d); gcc -O2 -o "$TMPB/ca_verify" "$R/verifiers/ca_verify.c"
T="$TMPB/roh.txt"
N=$(python3 korang4_suche.py rollout "$q" "$J" "$T")
k=$((q + 2))
F="$Z/CA_${N}_${q}_${k}_${q}.txt"; cp "$T" "$F"
L="$Z/CA_${N}_${q}_${k}_${q}.log"
{
  echo "Datei: $F"; echo "Quelle: $J (git $(git rev-parse HEAD))"; date -u +%FT%TZ
  sha256sum "$F"
  s=$(date +%s.%N); set +e; "$TMPB/ca_verify" "$F" "$q" "$q"; e1=$?; set -e
  echo "ca_verify $F $q $q -> exit $e1 ($(echo "$(date +%s.%N) - $s" | bc) s)"
  s=$(date +%s.%N); set +e; python3 "$R/verifiers/verify_independent.py" "$F" "$q" "$q" -n "$N" -k "$k"; e2=$?; set -e
  echo "verify_independent.py $F $q $q -n $N -k $k -> exit $e2 ($(echo "$(date +%s.%N) - $s" | bc) s)"
  head -n -1 "$F" > "$TMPB/neg.txt"
  set +e; "$TMPB/ca_verify" "$TMPB/neg.txt" "$q" "$q" > /dev/null; n1=$?
  python3 "$R/verifiers/verify_independent.py" "$TMPB/neg.txt" "$q" "$q" -n $((N - 1)) -k "$k" > /dev/null; n2=$?; set -e
  echo "Negativkontrolle (letzte Zeile gestrichen): ca_verify exit $n1, verify_independent exit $n2"
} 2>&1 | tee "$L"
sha256sum "$F" > "$F.sha256"
rm -rf "$TMPB"
