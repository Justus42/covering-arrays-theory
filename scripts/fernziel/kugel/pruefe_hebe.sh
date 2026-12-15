#!/bin/bash
# Gegencheck Lemma Q (c = 2, 3, 4): Zufallsmengen C heben und unabhaengig zaehlen.
# Ausgabe roh/hebe.txt.  Aufruf: ./pruefe_hebe.sh
cd "$(dirname "$0")" || exit 1
B=$(mktemp -d)
{
for x in "5 3 5 gen" "5 3 6 match" "7 3 5 gen" "5 2 4 kegel" "7 4 6 match" "8 3 6 match"; do
  set -- $x
  python3 gen.py quot $1 $2 $3 $4 1 > $B/i.txt
  echo "### gen.py quot $1 $2 $3 $4 1 ; hebe.py zufall 0.3 1"
  python3 hebe.py $B/i.txt zufall 0.3 1
done
# drei Ebenen (Satz M mit drei Matchings {01,23,45}, {12,34,50}, {03,14,25}), c = 3, r = 6
for q in 5 7; do
  python3 gen.py quot $q 3 6 "0,0,0;0,1,1;1,1,0;1,2,2;2,2,1;2,0,2" > $B/i.txt
  python3 -c "
from itertools import product
q=$q
pts=list(product(range(q),repeat=3))
print('S',' '.join(str(i) for i,p in enumerate(pts) if p[0]==0 or p[1]==1 or p[2]==2))" > $B/s.txt
  echo "### drei Ebenen q=$q r=6; Formel (q^3-(q-3)^3)/(2q-1) = $(python3 -c "print(($q**3-($q-3)**3)/(2*$q-1))")"
  python3 hebe.py $B/i.txt $B/s.txt
done
} > roh/hebe.txt 2>&1
grep -c UEBEREINSTIMMUNG roh/hebe.txt
