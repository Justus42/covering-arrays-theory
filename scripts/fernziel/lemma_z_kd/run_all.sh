#!/usr/bin/env bash
# Lemma Z, Bedingung (KD): vollstaendige Reproduktion der Kontrollen (Bericht docs/fernziel/LEMMA_Z_KD_OPUS.md).
# Python 3 mit NumPy, ein Prozess, fester Seed (20261224 + q) fuer die ausgeduennten Testmengen, keine Suche.
# check.py: (H), (HS), (Q), (P), (E'), F4c an allen Testmengen und an den CP-SAT-Zeugen in witness/.
# profil.py: Muldenprofil (Zaehlmodell, Brueche).
# solve.py (CP-SAT, erzeugt witness/, Protokolle log_*.txt) gehoert nicht zur Reproduktion.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
{ python3 check.py; python3 profil.py; } | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
