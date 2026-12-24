#!/usr/bin/env bash
# Lemma Z, grosse Codes in Fensterarrays: vollstaendige Reproduktion der Kontrollen
# (Bericht docs/fernziel/LEMMA_Z_GROSSCODE_FABLE.md).
# Python 3 mit NumPy, ein Prozess, fester Seed (20261224 + q) fuer die ausgeduennten Testmengen, keine Suche.
# check.py:       Landebilanz (L), (L3), (LK), Geradenform (G), (LS), (LSK), (E''), (V), (FE), (L4) an 52 Mengen,
#                 robuste Fassung (R) von F4a an 10 Paaren (S, K0).
# profil2.py:     Muldenprofil aus LEMMA_Z_KD_OPUS.md gegen (L), (V), (FE); Tiefmuldenprofil (Zaehlmodell, Brueche).
# check_stern.py: Zeugen der Sternrelaxation in witness/, ohne Loeser.
# stern.py (CP-SAT, erzeugt witness/, Protokoll stern_log.txt) gehoert nicht zur Reproduktion.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
{ python3 check.py; python3 profil2.py; python3 check_stern.py; } | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
