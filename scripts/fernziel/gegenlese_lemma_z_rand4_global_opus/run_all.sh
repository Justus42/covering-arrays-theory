#!/bin/sh
# Gegenlese Opus: Lemma Z, Rand 4, Nachtraege 416, 419, 420, 421, 425.
# Prueft SHA256SUMS, rechnet GK, TW und Zusatzpruefungen neu, vergleicht mit
# referenz.txt (ohne Zeiten) und laesst danach Dots drei Pruefer unveraendert laufen.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT HUP INT TERM
{
  python3 gk.py 2 3 4
  python3 tw.py 3 4 5
  python3 misc.py
} > "$t/ausgabe.txt"
cmp referenz.txt "$t/ausgabe.txt"
echo "Eigene Pruefer: OK (referenz.txt identisch)"
for d in lemma_z_agreement_dot lemma_z_kontext_schatten_dot lemma_z_rc_doppelloch_dot; do
  sh "../$d/run.sh" > "$t/$d.log" 2>&1
  echo "Dot $d: OK"
done
echo "alle Pruefungen OK"
