#!/bin/sh
# Reproduziert output.txt (rund 25 Minuten Wandzeit auf vier Kernen; Zeitangaben werden herausgefiltert).
# Mit VOLL=1 zusaetzlich: Teilklasse "Spaltenzykel" (rund 30 min, ein Kern).
set -e
cd "$(dirname "$0")"
TZ=../p11_tripelzwang
V=../../../verifiers
T=$(mktemp -d)
ohnezeit() { sed -E 's/, [0-9]+\.[0-9]+ s//; s/ \(Tiefe [0-9]+, Zweige [0-9]+\)//'; }
for f in translation untergruppe kanon kegel_suche ohne_symmetrie; do gcc -O2 -o $f $f.c; done
test -x $TZ/aufstieg || gcc -O2 -o $TZ/aufstieg $TZ/aufstieg.c
test -x $V/ca_verify || gcc -O2 -o $V/ca_verify $V/ca_verify.c

echo "=== 1. Kalibrierung p = 5, 7 (alle Codes mit Translation, Gewicht 5 und 4)"
for p in 5 7; do for w in 5 4; do
  ./translation $p $w alle > $T/k_${p}_$w.txt
  grep -E "^p =|^Summe|^Verteilung" $T/k_${p}_$w.txt | ohnezeit
  grep "^L" $T/k_${p}_$w.txt | ./kanon $p $w > $T/kk_${p}_$w.txt
  python3 auswertung.py $p $w $T/kk_${p}_$w.txt --ohne-netze
done; done
echo "--- p = 7 mit Beschnitt (Modus zyklenfrei) und Kontrolle des Schnelltests"
KONTROLLE=1 ./translation 7 4 zyklenfrei | grep -E "^Summe" | ohnezeit
./translation 7 5 zyklenfrei | grep -E "^Summe" | ohnezeit
for h in mul:2 mul:6 zykel; do ./untergruppe 7 $h zaehl | grep -v "^L" | ohnezeit; done
./kegel_suche 7 5 | grep -E "^p =|^Summe|^Verteilung" | ohnezeit

echo "=== 2. p = 11, Gewicht 4, vollstaendig (vier Teile parallel)"
for j in 0 1 2 3; do SPLITTIEFE=14 SPLIT=$j/4 ./translation 11 4 zyklenfrei > $T/w4_$j.txt & done
wait
for j in 0 1 2 3; do grep -E "^Summe" $T/w4_$j.txt | ohnezeit; done
for j in 0 1 2 3; do grep "^L" $T/w4_$j.txt; done > $T/w4_L.txt
echo "zyklenfreie Loesungen insgesamt: $(wc -l < $T/w4_L.txt)"
split -n l/4 -d $T/w4_L.txt $T/w4_L_
for j in 00 01 02 03; do ./kanon 11 4 < $T/w4_L_$j > $T/w4_K_$j & done
wait
cat $T/w4_K_00 $T/w4_K_01 $T/w4_K_02 $T/w4_K_03 > $T/w4_K.txt
python3 auswertung.py 11 4 $T/w4_K.txt
echo "--- Fuenfeck-Code in Normalform (Translation vom Gewicht 4 bzw. 5), kanonische Form"
python3 fuenfeck_bezug.py $T/ff > /dev/null
./kanon 11 4 < $T/ff_w4.txt | awk '{print "Fuenfeck, Gewicht 4:", $3}'

echo "=== 3. p = 11, Gewicht 5: Teilklasse Kegel (c -> 2c, 2 erzeugt F_11^*), zwei Programme"
./untergruppe 11 mul:2 zaehl > $T/m2.txt
grep -v "^L" $T/m2.txt | ohnezeit
grep "^L" $T/m2.txt | ./kanon 11 5 > $T/m2_K.txt
python3 auswertung.py 11 5 $T/m2_K.txt
./kegel_suche 11 5 > $T/kegel5.txt
grep -E "^p =|^Summe|^Verteilung" $T/kegel5.txt | ohnezeit
python3 kegel_klassen.py 11 5 $T/kegel5.txt
if [ "${VOLL:-0}" = 1 ]; then
  echo "--- Teilklasse Spaltenzykel (VOLL=1)"
  ./untergruppe 11 zykel zaehl > $T/zy.txt
  grep -v "^L" $T/zy.txt | ohnezeit
  grep "^L" $T/zy.txt | ./kanon 11 5 | awk '{print $3}' | sort | uniq -c
fi
echo "--- Fuenfeck-Code: kanonische Formen aller 70 Translationen vom Gewicht 5"
python3 - "$T" <<'PY'
import itertools, sys
p = 11
code = [tuple(map(int, l.split())) for l in open("../p11_tripelzwang/fuenfeck_11.txt")]
S = set(code)
tr = [u for u in itertools.product(range(p), repeat=5) if all(u) and all(tuple((a + b) % p for a, b in zip(c, u)) in S for c in code)]
with open(sys.argv[1] + "/ff5.txt", "w") as f:
    for u in tr:
        sc = [pow(x, p - 2, p) for x in u]
        new = {tuple(c[k] * sc[k] % p for k in range(5)) for c in code}
        rows = sorted({((((c[1] - c[0]) % p * p + (c[2] - c[0]) % p) * p + (c[3] - c[0]) % p) * p + (c[4] - c[0]) % p) for c in new})
        f.write("L 0 " + " ".join(map(str, rows)) + "\n")
PY
./kanon 11 5 < $T/ff5.txt | awk '{print $3}' | sort | uniq -c

echo "=== 4. Die Kegelcodes A, B, A+ (aus ihren Richtungsmengen) und ihre Pruefung"
python3 kegelcode.py codes
sha256sum codes/kegel_A_11.txt codes/kegel_B_11.txt codes/kegel_A_plus_11.txt
python3 -c "
import sys; sys.path.insert(0, '$TZ')
import fuenfeck as F
for n in ['codes/kegel_A_11.txt', 'codes/kegel_B_11.txt', 'codes/kegel_A_plus_11.txt']:
    F.analyse([tuple(map(int, l.split())) for l in open(n)], 11, n, full=True)
"
$V/ca_verify codes/kegel_A_plus_11.txt 3 11 | tail -1
python3 $V/verify_independent.py codes/kegel_A_plus_11.txt 3 11 -n 1331 -k 6 | sed -E 's/ \[elapsed.*//'
for f in kegel_A_11 kegel_B_11 kegel_A_plus_11; do python3 kegel.py codes/$f.txt 11 | sed -n '1,2p'; done
echo "--- weitere Spalte: zerlegung.py (aufstieg.c) und gegenprobe_zerlegung.py (Python)"
for f in kegel_A_11 kegel_B_11 kegel_A_plus_11; do
  python3 $TZ/zerlegung.py codes/$f.txt 11
  python3 gegenprobe_zerlegung.py codes/$f.txt 11
done
python3 $TZ/zerlegung.py --probe codes/kegel_A_plus_11.txt 11 0 1 700

echo "=== 5. Kostenschaetzungen (Knuth)"
./translation 7 5 schaetz:20000:1 | tail -1
./translation 11 5 schaetz:1000:2 | tail -1
./translation 11 4 schaetz:1000:2 | tail -1
for h in zykel mul:3 mul:10; do ./untergruppe 11 $h schaetz:2000:1 | tail -1 | sed "s/^/$h: /"; done
./ohne_symmetrie 5 zaehl
./ohne_symmetrie 5 schaetz:20000:1
./ohne_symmetrie 7 schaetz:2000:1
./ohne_symmetrie 11 schaetz:200:1
./ohne_symmetrie 11 schaetz:200:2
rm -r $T
