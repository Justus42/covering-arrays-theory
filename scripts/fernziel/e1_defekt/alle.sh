#!/bin/bash
# alle.sh: alle Laeufe dieses Auftrags in Reihenfolge (Rohausgaben nach roh/, Zeugen nach zeugen/).
# Umgebung: KISSAT, DRATTRIM. Zusatzfaelle (gross) mit ZUSATZ=1.
set -u
L() { ZEIT=${ZEIT:-3600} ./loese.sh "$@"; }
# Kontrollen
L kontrolle_typ2_q4_r4 4 4                       # muss UNSAT sein (Zusatz zu Lemma C)
for qr in "4 4" "5 4" "7 4" "8 4" "9 4" "7 5" "8 5" "7 6"; do set -- $qr
  L kontrolle_typ1_q$1_r$2 $1 $2 --typ 1         # Positivkontrolle: erster Typ, muss SAT sein
  python3 pruefe_zeuge.py zeugen/kontrolle_typ1_q$1_r$2.txt $1 $2 --typ 1 > roh/pruefe_kontrolle_typ1_q$1_r$2.txt; echo "  pruefe: exit=$?"
done
./negativ_pruefer.sh > roh/negativ_pruefer.txt
# Hauptfaelle (Typ 2, ohne Symmetriebrechung)
for qr in "5 4" "7 4" "7 5" "8 4" "9 4" "7 6" "8 5"; do set -- $qr; L typ2_q$1_r$2 $1 $2; done
# Gegenprobe mit Symmetriebrechung
for qr in "5 4" "7 4" "7 5" "8 4" "9 4" "7 6" "8 5"; do set -- $qr; L typ2sb_q$1_r$2 $1 $2 --sb; done
# Diagnosen: r = 3 (lokales Problem in einem 3-Flach) und Relaxierung auf 3-Flachs durch 0
for q in 4 5 7 8 9; do L diagnose_r3_q$q $q 3
  [ -f zeugen/diagnose_r3_q$q.txt ] && { python3 pruefe_zeuge.py zeugen/diagnose_r3_q$q.txt $q 3 > roh/pruefe_diagnose_r3_q$q.txt; echo "  pruefe: exit=$?"; }
done
for qr in "5 4" "7 4" "8 4" "9 4" "7 5" "8 5" "7 6" "9 5"; do set -- $qr; L diagnose_lokal_q$1_r$2 $1 $2 --lokal $(($2-3)); done
# Hyperebenen-Reduktion r -> r-1 maschinell (Klausel-Inklusion)
for qr in "5 5" "7 5" "8 5" "9 5" "7 6"; do set -- $qr; python3 reduktion.py $1 $2; done > roh/reduktion.txt
# Erweiterung r = 4 auf groessere q (mit Symmetriebrechung), nur mit ERW=1
if [ "${ERW:-0}" = 1 ]; then
  for q in 11 13 16; do ZEIT=3600 ./loese.sh erw_sb_q${q}_r4 $q 4 --sb; done
fi
