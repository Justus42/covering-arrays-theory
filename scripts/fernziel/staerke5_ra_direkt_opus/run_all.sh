#!/bin/sh
# Reproduktion: Staerke 5, direkte RA-Route (Baustein C). Python 3, nur Standardbibliothek.
# Laufzeit ca. 30 s. Vergleicht die Ausgabe zeilengenau mit referenz.txt.
set -e
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
{ PYTHONSAFEPATH=1 python3 ra_direkt.py 5; PYTHONSAFEPATH=1 python3 ra_direkt.py 7; } > ausgabe.txt
if diff -u referenz.txt ausgabe.txt; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
