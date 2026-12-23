#!/bin/sh
# STAERKE5-BZ: Zaehlschranke fuer Boegen der Form; Rechnungen zum Negativbefund.
# Laufzeit etwa 40 s auf einem Kern.  Keine Einzelrechnung (ein Aufruf unten) laeuft laenger als 1 min.
# Ebenen und Lagenbahnen der Ordnung 9 sowie boegen.c kommen unveraendert aus ../staerke5_ohne_e.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/profil" profil.c
gcc -O2 -Wall -o "$W/ueberdeckung" ueberdeckung.c
gcc -O2 -Wall -o "$W/boegen" ../staerke5_ohne_e/boegen.c
echo "== Lemma T: Rang ueber GF(2) =="
python3 -B bz.py "$W/profil" "$W" f2
echo "== Lemma P: gerade Ordnung =="
python3 -B bz.py "$W/profil" "$W" gerade
echo "== Lemma G: Teilboegen =="
python3 -B bz.py "$W/profil" "$W" formel
echo "== Paare, Punkte, Fahnen, Beruehrbueschel =="
python3 -B bz.py "$W/profil" "$W" fahnen
echo "== Netze, Familien, Lokalformen =="
python3 -B bz.py "$W/profil" "$W" lokal "$W/boegen" "$W/ueberdeckung"
