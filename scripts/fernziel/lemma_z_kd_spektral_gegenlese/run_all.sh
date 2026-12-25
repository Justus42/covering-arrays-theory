#!/usr/bin/env bash
# Gegenlese (KD) spektral (docs/fernziel/GEGENLESE_KD_SPEKTRAL_OPUS.md): vollstaendige Reproduktion.
# Python 3 mit NumPy, ein Prozess, keine Zufallszahlen, keine Suche. Laufzeit etwa 7,5 min (s3_zeuge.py dominiert).
# s1_spektrum.py: Lemma (Eigenwerte) und S1-Identitaet an allen Zeugen-Codes.
# messen.py:      L(S), Verlustidentitaet, Flaechenform, lokale Flaechenidentitaet an vorhandenen Arrays/Zeugen.
# s2b_tabelle.py: Korollar S2b an Tiefmulden- und Muldenprofil (Brueche).
# s3_zeuge.py:    Satz S3, Zeuge exakt (Brueche, ganzzahlige Krawtchouk-Werte) und Zusatzungleichungen.
# Aufruf: ./run_all.sh          -> vergleicht mit output.txt (bytegleich)
#         ./run_all.sh --neu    -> schreibt output.txt neu
set -euo pipefail
cd "$(dirname "$0")"
run() { python3 s1_spektrum.py; python3 messen.py; python3 s2b_tabelle.py; python3 s3_zeuge.py; }
if [[ "${1:-}" == "--neu" ]]; then
  run > output.txt
  echo "output.txt neu geschrieben"
else
  sha256sum -c --quiet SHA256SUMS
  run | diff -u output.txt -
  echo "OK: output.txt bytegleich reproduziert"
fi
