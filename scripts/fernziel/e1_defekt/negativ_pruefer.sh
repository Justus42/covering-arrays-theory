#!/bin/bash
# negativ_pruefer.sh: Negativkontrollen fuer pruefe_zeuge.py (jede muss Exit 1 geben).
set -u
z=zeugen/kontrolle_typ1_q7_r4.txt; t=$(mktemp -d)
head -n -1 $z > $t/weniger.txt                                   # ein Punkt gestrichen
awk 'NR==5{$1=($1+1)%7; $2=($2+6)%7} {print}' $z > $t/verschoben.txt  # Punkt in L verschoben
grep -v "^0 0 0 0$" $z > $t/ohne0.txt; sed -n 2p $z >> $t/ohne0.txt  # 0 ersetzt durch Duplikat
awk 'NR==3{$1=($1+1)%7} {print}' $z > $t/nichtL.txt              # Punkt nicht mehr in L
for f in weniger verschoben ohne0 nichtL; do
  python3 pruefe_zeuge.py $t/$f.txt 7 4 --typ 1 > $t/$f.log 2>&1; echo "$f: exit=$? $(sed -n 2,3p $t/$f.log | tr '\n' ' ')"
done
python3 pruefe_zeuge.py $z 7 4 --typ 2 > $t/typ.log 2>&1; echo "typ1-Zeuge als Typ 2: exit=$? $(sed -n 2,3p $t/typ.log | tr '\n' ' ')"
rm -rf $t
