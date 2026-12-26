#!/bin/sh
# Teil B/C: Ordnung 9 (alle Paare, beide Programme) und Ordnung 25 (Paar {25,0} in allen 21 Ebenen).
set -e
cd "$(dirname "$0")"
C9=../staerke5_additiv/c9.txt; C25=../staerke5_additiv/c25.txt
mkdir -p tmp
echo "== B1 Ordnung 9, arcz2, alle 45 Paare je Ebene: Boegen mod Translationen =="
for id in 0 1; do python3 mktab.py 3 fable $C9 $id > tmp/t9_$id.txt
  r=""; for a in $(seq 0 9); do for b in $(seq $((a+1)) 9); do r="$r $(./arcz2 $a $b < tmp/t9_$id.txt | sed 's/.*sols=\([0-9]*\).*/\1/')"; done; done
  echo "Ebene $id:$r"; done
echo "== B2 Ordnung 9, z2add, alle 45 Paare (Loesungszahl; ext = Klasse b sichtbar) =="
for id in 0 1; do r=""; re=""; for a in $(seq 0 9); do for b in $(seq $((a+1)) 9); do
  r="$r $(python3 mkpair.py 3 fable:$C9:$id $a $b | ./z2add | sed -n 's/^sols=\([0-9]*\).*/\1/p')"
  re="$re $(python3 mkpair.py 3 fable:$C9:$id $a $b ext | ./z2add | sed -n 's/^sols=\([0-9]*\).*/\1/p')"; done; done
  echo "Ebene $id:$r"; echo "Ebene $id ext:$re"; done
echo "== B3 Ordnung 25, arcz2, Paar {25,0}, alle 21 Klassen =="
ids=$(cut -d' ' -f1 $C25)
for id in $ids; do echo $id; done | xargs -P 4 -I{} sh -c "python3 mktab.py 5 fable $C25 {} > tmp/t25_{}.txt; echo \"Klasse {}: \$(./arcz2 25 0 < tmp/t25_{}.txt)\" > tmp/b3_{}.out"
for id in $ids; do cat tmp/b3_$id.out; done
echo "== C Ordnung 25, z2add, Paar {25,0}, alle 21 Klassen, ohne und mit ext; Tiefenhistogramm =="
for id in $ids; do echo $id; done | xargs -P 4 -I{} sh -c "python3 mkpair.py 5 fable:$C25:{} 25 0 | ./z2add | grep -v '^sol ' | tr '\n' ' ' | sed 's/^/Klasse {}: /' > tmp/c_{}.out; echo >> tmp/c_{}.out; python3 mkpair.py 5 fable:$C25:{} 25 0 ext | ./z2add | grep -v '^sol ' | tr '\n' ' ' | sed 's/^/Klasse {} ext: /' >> tmp/c_{}.out; echo >> tmp/c_{}.out"
for id in $ids; do cat tmp/c_$id.out; done
rm -rf tmp
