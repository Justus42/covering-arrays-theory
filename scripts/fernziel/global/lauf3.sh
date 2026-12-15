#!/bin/sh
# GLOBAL-LAUF3: Kegelklasse im vollen Rang q = 5 mit zyklischer Symmetrie, q = 7 bei c = 5,
# unabhaengige Pruefung der q = 5-Loesungen (eigene Projektion + beide Repo-Verifier).
# CP-SAT, Saat 1.  Am 15.12.2026: die beiden --sym-Laeufe nebeneinander (je 2 Threads).
cd "$(dirname "$0")" || exit 1
python3 kegel_opt.py 5 5 einheit 600 2 --sym=voll > roh/kegelopt_q5_c5_einheit_symvoll.txt
python3 kegel_opt.py 5 5 einheit 600 2 --sym=kurz > roh/kegelopt_q5_c5_einheit_symkurz.txt
python3 kegel_opt.py 7 5 kubik 600 4 > roh/kegelopt_q7_c5_kubik.txt
# Pruefung (setzt roh/kegelopt_q5_c5_einheit.txt aus lauf2.sh voraus)
python3 pruefe_voll.py 5 roh/kegelopt_q5_c5_einheit.txt roh/T_q5_s292.txt > roh/pruefung_q5.txt
python3 pruefe_voll.py 5 roh/kegelopt_q5_c5_einheit_symvoll.txt roh/T_q5_s292_z6.txt >> roh/pruefung_q5.txt
python3 profil.py 5 roh/T_q5_s292.txt >> roh/pruefung_q5.txt
python3 profil.py 5 roh/T_q5_s292_z6.txt >> roh/pruefung_q5.txt
V=../../../verifiers
B=${TMPDIR:-/tmp}/ca_verify_global
gcc -O3 -pthread -Wall -o "$B" $V/ca_verify.c
for f in roh/T_q5_s292.txt roh/T_q5_s292_z6.txt; do
  "$B" $f 4 5 2 | tail -1 >> roh/pruefung_q5.txt
  python3 $V/verify_independent.py $f 4 5 -n 917 -k 6 | sed 's/ \[elapsed.*//' | tail -1 >> roh/pruefung_q5.txt
done
cat roh/pruefung_q5.txt
# volles Problem ohne Kegelannahme, Start bei 292 (Skript der Konzentrations-Lieferung)
python3 - <<'PY'
T = [tuple(map(int, z.split())) for z in open('roh/T_q5_s292_z6.txt')]
P = [tuple(int(i == j) for j in range(5)) for i in range(5)] + [(0,) * 5]
C = sorted(y[:5] for y in T)
with open('roh/hinweis_q5_s292_z6.txt', 'w') as f:
    f.write('q=5 c=5 P=einheit (Hinweis aus kegelopt_q5_c5_einheit_symvoll.txt)\n')
    f.write(f'P {P}\n|C|={len(C)}\nC {C}\n')
PY
(cd ../konzentration && python3 voll.py 5 600 2 ../global/roh/hinweis_q5_s292_z6.txt) > roh/voll_q5_start292.txt
