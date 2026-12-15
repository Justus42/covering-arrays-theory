#!/bin/sh
# GLOBAL-LAUF2: CP-SAT (OR-Tools 9.15), Saat 1, 2 Threads je Lauf.
#  (a) kreuz.py: Ansatz "Hauptebene minus punktierte Geraden", c = 3 (max k)
#  (b) kegel_opt.py: kleinste Kegelbasis B in PG(c-1, q) unter (K)
# Ausgaben nach roh/kreuz_*.txt und roh/kegelopt_*.txt.
# Am 15.12.2026 liefen je zwei Laeufe nebeneinander (4 Kerne).
cd "$(dirname "$0")" || exit 1
mkdir -p roh
for q in 3 4 5 7 8 9; do
  python3 kreuz.py $q kubik 240 2 > roh/kreuz_q${q}_kubik.txt
done
python3 kreuz.py 8 frob:1:2:0:1 240 2 > roh/kreuz_q8_frob.txt
for a in "3 3 kubik 60" "4 3 kubik 60" "5 3 kubik 60" "7 3 kubik 60" \
         "5 4 kubik 600" "5 5 einheit 900" "7 4 kubik 900"; do
  set -- $a
  python3 kegel_opt.py $1 $2 $3 $4 2 > roh/kegelopt_q$1_c$2_$3.txt
done
python3 kegel_opt.py 4 4 einheit 400 4 > roh/kegelopt_q4_c4_einheit.txt
grep -h "^q=\|^k=\|^|B|" roh/kreuz_*.txt roh/kegelopt_*.txt
