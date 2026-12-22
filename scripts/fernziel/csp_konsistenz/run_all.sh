#!/bin/bash
# CSP-Konsistenz q = 4 (Notiz 000141, Algorithmus 1): Gesamtlauf. Ausgabe nach stdout (= output.txt).
# Braucht: g++ (C++17), Python 3 mit numpy (nur gegenprobe.py). Laufzeit etwa 9 min auf 1 Thread, mit LANGE=1 etwa 30 min.
# LANGE=1 ./run_all.sh  rechnet zusaetzlich die langen Kontrollen (Netz V bei k = 5, q = 5 lokal bei k = 4).
set -e
cd "$(dirname "$0")"
mkdir -p inst
g++ -O2 -std=c++17 -Wall -o konsistenz konsistenz.cpp
K=./konsistenz
lauf() { echo "\$ konsistenz $*"; $K "$@" | sed 's/^/  /'; }
ergebnis() { echo "\$ konsistenz $*"; $K "$@" | grep -E "^(ERGEBNIS|ZEITLIMIT)" | sed 's/^/  /'; }

echo "== 1. Grundwahrheit q = 4 (klassen.py)"
python3 klassen.py
echo "== Kontrollen ungerader Ordnung, Instanzen (kontrollen.py)"
python3 kontrollen.py
echo "== 2. Gegenprobe der Implementierung (gegenprobe.py: woertliches Primalsystem gegen konsistenz)"
python3 gegenprobe.py | tail -1

echo "== 3. Volle Instanzen (64 Kreise, Fin 4), Stufe k = 2 und 3, p in {2, 3}"
for c in 1 2 3 4 5; do ergebnis inst/q4_k${c}_voll.txt 2; done
for c in 1 2 3 4 5; do lauf inst/q4_k${c}_voll.txt 3; done
echo "-- je Primzahl allein, k = 3"
for c in 2 3 4 5; do for p in 2 3; do ergebnis inst/q4_k${c}_voll.txt 3 $p; done; done

echo "== 4. Lokal: die 16 Kreise durch einen Punkt (Netz der Ableitung)"
echo "-- Vertreter mit Symmetrie: Netz C (Z4) und Netz V (Z2^2)"
for k in 2 3; do ergebnis inst/netz_C.txt $k; ergebnis inst/netz_V.txt $k; done
lauf inst/netz_C.txt 4
lauf inst/netz_V.txt 4
for p in 2 3; do lauf inst/netz_C.txt 4 $p; done
echo "-- je Klasse ein tatsaechliches C-Netz (ohne Symmetrie), k = 4"
ergebnis inst/q4_k2_lok_s0_w0.txt 4
ergebnis inst/q4_k3_lok_s2_w0.txt 4
ergebnis inst/q4_k4_lok_s0_w0.txt 4
ergebnis inst/q4_k5_lok_s0_w0.txt 4
echo "-- Vereinigungen von Netzen bei k = 3 (lokalitaet.py; Bahnvertreter unter Aut der Klasse)"
for c in 2 3 4 5; do python3 lokalitaet.py $c 3 1; done
for c in 2 3 5; do python3 lokalitaet.py $c 3 2; done

echo "== Soundness: Einschraenkungen echter Loesungen ueberleben"
$K inst/q4_k1_voll.txt 3 --dump inst/_k1_3.dump > /dev/null && python3 sound.py inst/q4_k1_voll.txt inst/_k1_3.dump 3
$K inst/netz_V.txt 4 --dump inst/_v_4.dump > /dev/null && python3 sound.py inst/netz_V.txt inst/_v_4.dump 4
rm -f inst/_k1_3.dump inst/_v_4.dump

echo "== Vergleich: klassische k-Konsistenz (ohne Tabellen mod p)"
for c in 1 2 3 4 5; do ergebnis inst/q4_k${c}_voll.txt 3 --klassisch; done
for c in 1 2 3 4 5; do ergebnis inst/q4_k${c}_voll.txt 4 --klassisch; done
for k in 4 5; do ergebnis inst/netz_C.txt $k --klassisch; done

echo "== 5. Kontrollen ungerader Ordnung (alle Fastebenen ergaenzbar)"
for k in 2 3 4; do ergebnis inst/q3_voll.txt $k; done
for k in 2 3 4 5 6; do ergebnis inst/q3_lok.txt $k; done
$K inst/q3_voll.txt 4 --dump inst/_q3_4.dump > /dev/null && python3 sound.py inst/q3_voll.txt inst/_q3_4.dump 4; rm -f inst/_q3_4.dump
for k in 2 3; do ergebnis inst/q5_voll.txt $k; done
for k in 2 3; do ergebnis inst/q5_lok.txt $k; done
if [ "${LANGE:-0}" = 1 ]; then
    echo "== Lange Kontrollen"
    lauf inst/q5_lok.txt 4
    lauf inst/netz_V.txt 5
fi
echo "== Ende"
