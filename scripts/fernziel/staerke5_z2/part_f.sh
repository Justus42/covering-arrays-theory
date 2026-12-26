#!/bin/sh
# Teil F: Kostenmessung Ordnung 49 mit Knotenlimit (kein Befund ueber Existenz).
# Komponenten in spreads49.py (des, andre_*): 0 = {x=0}, 1 = {y=0}; Paar {0,1}.
set -e
cd "$(dirname "$0")"
mkdir -p tmpf
python3 mktab.py 7 des > tmpf/t_des.txt
echo "== F1 arcz2, PG(2,49), Paar {x=0,y=0}, erster Bogen gesucht, Knotenlimit 2e7 =="
./arcz2 0 1 1 20000000 < tmpf/t_des.txt
for n in andre_0 des; do
  echo "== F2 z2add, $n, Paar {x=0,y=0}, Knotenlimit 2e5 =="
  python3 mkpair.py 7 $n 0 1 | ./z2add 1 200000 | grep -v '^sol '
done
rm -rf tmpf
