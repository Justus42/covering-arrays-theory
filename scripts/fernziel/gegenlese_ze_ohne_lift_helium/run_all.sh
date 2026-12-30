#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
{
    python3 -I k1_schichten_und_kugeln.py
    python3 -I k2_schwere_flaechen_und_rang5.py
    python3 -I k3_ueberlagerung_und_loecher.py
    python3 -I k4_lift_unsichtbarkeit_und_tabelle.py
} | diff -u referenz.txt -
echo "OK: Ausgabe gleich referenz.txt"
