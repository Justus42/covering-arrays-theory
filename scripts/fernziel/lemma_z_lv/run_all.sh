#!/usr/bin/env bash
# Lemma Z, Vermutung (LV): alle Rechnungen zu docs/fernziel/LEMMA_Z_LV_OPUS.md.
# Abhaengigkeiten: Python 3 (getestet 3.13), numpy (2.5.3), ortools (9.15, nur hull_min.py).
# Laufzeit: etwa 4 min Wanduhr (3 min 41 s gemessen) auf 4 Kernen (Xeon 2,3 GHz), Speicher bis etwa 1 GB (q = 7: Felder mit 7^9 Eintraegen).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
# 1. Satz A (Paritaetscode, Vergleichsmengen), Bau E (c0 = q(q-1)), Satz B (Stichprobe)
python3 saetze.py > out/saetze.txt
# 2. Zertifikate der Huellenmengen nachrechnen und auffuellen (Satz C)
for q in 4 5 7; do python3 fill.py "$q" > out/fill_q"$q".txt; done
# 3. q = 4 ohne Huellenbedingung: Tauschsuche bei festem |S|
for f in zertifikate/hull_q4_S0.txt ../lemma_z_kd/hint/q4_N362_S.txt out/fill_q4_Yk3.txt out/fill_q4_Yk2.txt \
         out/fill_q4_2xYk2.txt; do
  python3 tausch_q4.py "$f" 300000 1
done > out/tausch_q4.txt
# 4. Suche der Huellenmengen (CP-SAT, deterministische Zeit, verschraenkte Worker).
#    q = 4, 5 reproduzieren die Zertifikate bytegleich; q = 7 deterministisch liefert nur c0 = 42,
#    das Zertifikat c0 = 24 stammt aus dem Wanduhrlauf (python3 hull_min.py 7 3 20 3 --wand, out/hull_q7_wand.log).
python3 hull_min.py 4 3 10 4 > out/hull_q4.log
python3 hull_min.py 5 3 10 4 > out/hull_q5.log
python3 hull_min.py 7 3 20 6 > out/hull_q7.log
cmp out/hull_q4_dim3.json zertifikate/hull_q4.json
cmp out/hull_q5_dim3.json zertifikate/hull_q5.json
sha256sum -c SHA256SUMS
