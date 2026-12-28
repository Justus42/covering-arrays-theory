#!/bin/sh
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d)
trap 'rm -rf "$build"' 0 1 2 3 15
cp circles.py build.py support_probe.py arc_probe.py catalogue_subset.txt "$build"/
for n in support fourier match; do c++ -O3 -std=c++17 "$n.cpp" -o "$build/$n"; done
cd "$build"
python3 circles.py 7 > circles7.txt
for d in 27 28; do
 ./support "$d" < circles7.txt > "sup$d.txt" 2> "support$d.txt"
 DELTA="$d" python3 build.py > "build$d.txt"
 ./match > "match$d.txt"
done
./fourier > fourier.txt
python3 - <<'PY' > fourier-control.txt
p={tuple(map(int,l.split())) for l in open('phase-positive.txt')}
a={tuple(map(int,l.split())) for l in open('fourier-allowed.txt')}
assert p<=a
print('all',len(p),'positive supports among',len(a),'Fourier survivors')
PY
python3 support_probe.py > support-probes.txt
python3 arc_probe.py 5 > arc5.txt
python3 arc_probe.py 7 > arc7.txt
for n in support27 support28 build27 build28 match27 match28 fourier fourier-control support-probes arc5 arc7; do
 diff -u "$OLDPWD/ref/$n.txt" "$n.txt"
done
cat build27.txt build28.txt fourier-control.txt support-probes.txt arc5.txt arc7.txt
printf 'Structural reference comparison OK\n'
