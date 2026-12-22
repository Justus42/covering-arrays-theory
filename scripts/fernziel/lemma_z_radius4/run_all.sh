#!/usr/bin/env bash
# Lemma Z, Radius 4 bei q = 5, T = 2: vollstaendige Reproduktion (Bericht LEMMA_Z_RADIUS4_OPUS.md).
# Werkzeuge: CaDiCaL, drat-trim (lrat-check), lrat-trim zu festen Commits, nach $TOOLS.
# Laufzeit etwa 15 min mit JOBS=3 (4 Kerne, 16 GB); der laengste Lauf (r4q5-B2-s1) etwa 11 min.
set -euo pipefail
cd "$(dirname "$0")"
export TOOLS=${TOOLS:-$PWD/tools}
export OUT=${OUT:-$PWD/laeufe}
JOBS=${JOBS:-2}
mkdir -p "$TOOLS" "$OUT" faelle
holen() {  # name url commit
  if [ ! -d "$TOOLS/$1" ]; then git clone -q "$2" "$TOOLS/$1"; fi
  git -C "$TOOLS/$1" checkout -q "$3"
}
holen cadical   https://github.com/arminbiere/cadical.git   601d873c26b9061c6f35a5a39d59a18ed175010e
holen drat-trim https://github.com/marijnheule/drat-trim.git 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
holen lrat-trim https://github.com/arminbiere/lrat-trim.git 423194927df747528d5b7364806b5b77b2660c12
[ -x "$TOOLS/cadical/build/cadical" ] || (cd "$TOOLS/cadical" && ./configure >/dev/null && make -j4 >/dev/null)
[ -x "$TOOLS/drat-trim/lrat-check" ] || (cd "$TOOLS/drat-trim" && make >/dev/null)
[ -x "$TOOLS/lrat-trim/lrat-trim" ] || (cd "$TOOLS/lrat-trim" && ./configure >/dev/null && make >/dev/null)

sha256sum -c --quiet SHA256SUMS
ALT=../lemma_z_stapelhoehe/zeugen/erkundung
for k in s0 s3 s5 n5; do python3 zeuge_fix.py 5 $ALT/erk-r4q5-inf-$k.txt > faelle/erk-$k.fix; done
{
  echo "== Fallzerlegung des Stapelwuerfels {0,1,2} (q = 5, T = 2)"
  python3 wuerfel_faelle.py 5 --heavy 2,3 --T 2 --out faelle
  echo "== Laeufe (laeufe.txt, sortiert nach Lauf-ID): Gate 0 (g3-*, g5-*) und Hauptlaeufe (r4q5-*)"
  xargs -P "$JOBS" -L 1 python3 solve.py < laeufe.txt 2> zeiten.txt | LC_ALL=C sort -t '|' -k1,1
  echo "== k = 2: Zeuge k = 1 mit Spalten umbenannt (neue Spalte j = alte Spalte 0,6,4,5,1,2,3)"
  python3 zeuge_fix.py 5 zeugen/r4q5-B2-s1.txt --perm 0,6,4,5,1,2,3 > faelle/k2.fix
  python3 solve.py r4q5-B2-s2 5 --stack 2 --T 2 --mbound --heavy 2 --closure --fix faelle/k2.fix 2>> zeiten.txt
  echo "== k = 3, 4: Zeuge r4q5-B2-w4 (Stapel der Hoehe 4 ueber {0,6}) mit Spalten umbenannt (0,6,1,4,5,2,3)"
  python3 zeuge_fix.py 5 zeugen/r4q5-B2-w4.txt --perm 0,6,1,4,5,2,3 > faelle/k4.fix
  python3 solve.py r4q5-B2-s4 5 --stack 4 --T 2 --mbound --heavy 2 --closure --fix faelle/k4.fix 2>> zeiten.txt
  echo "Stapel 3 (monoton): $(python3 pruefe_zeuge.py 5 zeugen/r4q5-B2-s4.txt --stack 3 --T 2 --mbound --heavy 2 --radius 4 --closure | tail -1)"
  echo "== Ohne unbedeckte Punkte bis Abstand 2, k = 2: Zeuge r4q5-N2-s1 mit Spalten umbenannt (0,1,2,4,3,5,6)"
  python3 zeuge_fix.py 5 zeugen/r4q5-N2-s1.txt --perm 0,1,2,4,3,5,6 > faelle/n2k2.fix
  python3 solve.py r4q5-N2-s2 5 --stack 2 --T 2 --mbound --heavy 2 --closure --tmin 2 --fix faelle/n2k2.fix 2>> zeiten.txt
  echo "== Ohne unbedeckte Punkte bis Abstand 2, k = 3: Zeuge r4q5-N2-w3 (Stapel der Hoehe 3 ueber {0,6}) umbenannt (0,6,1,2,4,3,5)"
  python3 zeuge_fix.py 5 zeugen/r4q5-N2-w3.txt --perm 0,6,1,2,4,3,5 > faelle/n2k3.fix
  python3 solve.py r4q5-N2-s3 5 --stack 3 --T 2 --mbound --heavy 2 --closure --tmin 2 --fix faelle/n2k3.fix 2>> zeiten.txt
  echo "== Gate 0: Symmetriebrechung am Zeugen k = 0 (normiert erfuellbar, roh unerfuellbar)"
  python3 sb_test.py 5 zeugen/r4q5-B2-s0.txt sb > faelle/sb-norm.fix
  python3 sb_test.py 5 zeugen/r4q5-B2-s0.txt sb3col > faelle/sb3col-norm.fix
  python3 zeuge_fix.py 5 zeugen/r4q5-B2-s0.txt > faelle/sb-roh.fix
  for a in "gsb-norm-sb sb-norm --sb" "gsb-norm-sb3col sb3col-norm --sb3 --sbcol" "gsb-roh-sb sb-roh --sb" "gsb-roh-sb3col sb-roh --sb3 --sbcol"; do
    set -- $a; id=$1; f=$2; shift 2
    python3 solve.py $id 5 --stack 0 --T 2 --mbound --heavy 2 --closure "$@" --fix faelle/$f.fix 2>> zeiten.txt
  done
  echo "== Zeugen q = 5 auch in Lesart AB2 (g in {2,3}) und mit T = 3"
  for z in s0:0 s1:1 s2:2 s4:4; do
    k=${z#*:}; f=zeugen/r4q5-B2-${z%%:*}.txt
    echo "$f AB2: $(python3 pruefe_zeuge.py 5 $f --stack $k --T 2 --mbound --heavy 2,3 --radius 4 --closure | tail -1)"
    echo "$f T=3 (B3): $(python3 pruefe_zeuge.py 5 $f --stack $k --T 3 --heavy 2 --radius 4 --closure | tail -1)"
  done
  echo "== Kennzahlen der Zeugen q = 5 (r4q5-N3-*, r4q5-N2-*: t_w >= 1 bis Abstand 3 bzw. 2 verlangt)"
  for f in zeugen/r4q5-B2-s0.txt zeugen/r4q5-B2-s1.txt zeugen/r4q5-B2-s2.txt zeugen/r4q5-B2-s4.txt zeugen/r4q5-N3-s0.txt zeugen/r4q5-N2-s1.txt zeugen/r4q5-N2-s2.txt zeugen/r4q5-N2-s3.txt; do echo "$f"; python3 kennzahlen.py 5 $f; done
} > output.neu.txt
diff -u output.txt output.neu.txt && echo "output.txt bytegleich"
