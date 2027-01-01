#!/bin/sh
# Fremdgegenlese Helium zu STAERKE5_KOERPERBLOCK_KERN_OPUS.md (Nachtrag 429)
# und LEMMA_Z_DOPPELLOCH_WAECHTER_OPUS.md (Nachtrag 430).
# Reine Python-Standardbibliothek, deterministisch, ohne Zeiten in referenz.txt.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT HUP INT TERM
{
  python3 indep_p3_codes.py
  python3 indep_mb.py
  python3 indep_gk_q16.py 2 3
} > "$t/ausgabe.txt"
diff -u referenz.txt "$t/ausgabe.txt"
echo "alle Pruefungen OK (referenz.txt identisch)"
