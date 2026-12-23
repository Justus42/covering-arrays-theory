#!/bin/bash
# Gegenlese Z-T Rang 8 / Ausreisser (Opus): alle Pruefer. Ausgabe nach stdout (= output.txt).
# Braucht Python 3 mit numpy (momente.py, identitaeten.py). Laufzeit etwa 20 s auf einem Thread.
set -e
cd "$(dirname "$0")"
for s in exponenten.py momente.py geometrie.py identitaeten.py; do
    echo "== $s"
    python3 "$s"
done
echo "== Ende"
