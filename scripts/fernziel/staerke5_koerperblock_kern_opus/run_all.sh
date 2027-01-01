#!/bin/sh
# Reproduktion: Staerke 5, Koerperblock-Kern (Opus). Python 3 mit numpy (lift_p3, paarbasen_p3),
# momente.py nur Standardbibliothek. Laufzeit ca. 3 min auf einem Kern.
# Vergleicht die Ausgabe zeilengenau mit referenz.txt (ohne Zeitangaben).
set -e
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
{ python3 lift_p3.py; python3 paarbasen_p3.py; python3 momente.py 5 7; } > ausgabe.txt
if diff -u referenz.txt ausgabe.txt; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
