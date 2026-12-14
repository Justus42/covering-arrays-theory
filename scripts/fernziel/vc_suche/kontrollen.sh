#!/bin/sh
# Positiv- und Negativkontrollen fuer pruefe_vc.py
set -u
D=$(mktemp -d)
Z=zeugen/sa_q7_r4_e16_s1_mds.txt
echo "== Positiv: $Z, behauptet vc=35"
python3 pruefe_vc.py $Z 35; echo "exit $?"
echo "== Negativ 1: letzte Zeile gestrichen (Ueberdeckung muss scheitern)"
head -n -1 $Z > $D/n1.txt; python3 pruefe_vc.py $D/n1.txt > $D/out 2>&1; echo "exit $?"; tail -1 $D/out
echo "== Negativ 2: falsches vc=36 behauptet"
python3 pruefe_vc.py $Z 36 > $D/out 2>&1; echo "exit $?"; tail -1 $D/out
echo "== Negativ 3: Punkt ausserhalb von L"
sed '2s/^0/1/;2s/^1 /2 /' $Z > $D/n3.txt; python3 pruefe_vc.py $D/n3.txt > $D/out 2>&1; echo "exit $?"; tail -1 $D/out
echo "== Positiv 2: Transversale {sum i x_i = 0} plus ein Punkt, q=7 r=4 (vc=1 erwartet)"
python3 -c "
from itertools import product
q=7
P=[x for x in product(range(q),repeat=4) if sum(x)%q==0 and sum(i*c for i,c in enumerate(x))%q==0]
P.append(next(x for x in product(range(q),repeat=4) if sum(x)%q==0 and x not in P))
print('# q=7 r=4 kontrolle')
print('\n'.join(' '.join(map(str,x)) for x in P))" > $D/p2.txt
python3 pruefe_vc.py $D/p2.txt 1; echo "exit $?"
rm -r $D
