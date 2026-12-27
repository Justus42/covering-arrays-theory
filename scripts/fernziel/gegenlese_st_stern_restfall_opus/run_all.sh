#!/bin/sh
# Gegenlese Nachtrag 316 (Dot, St*-Restfall): alle Pruefer, Vergleich mit ref/.
# Laufzeit etwa 3 Minuten (Python 3, nur Standardbibliothek).
set -eu
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for f in satz_p kubik nuklei satz_e; do
    python3 "$f.py" > "$tmp/$f.txt"
    diff -u "ref/$f.txt" "$tmp/$f.txt"
    echo "$f: Referenz bestaetigt"
done
echo "Alle vier Referenzvergleiche bestanden."
