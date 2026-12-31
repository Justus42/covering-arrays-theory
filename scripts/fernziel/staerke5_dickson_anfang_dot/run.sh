#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
export PYTHONSAFEPATH=1
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
sha256sum -c SHA256SUMS >/dev/null
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp "$ROOT"/*.cpp "$ROOT"/*.hpp "$ROOT"/*.py "$TMP"/
cd "$TMP"
cmpref() { cmp "$1" "$ROOT/ref/$2.txt"; printf '%s: identisch\n' "$2"; }
CXX=${CXX:-c++}
for f in fullcharts fold fullmatch meta charts qcharts abqfold typecounts orbitcount; do
 "$CXX" -O3 -std=c++17 "$f.cpp" -o "$f"
done
./fullcharts > fullchartsab.out
cmpref fullchartsab.out fullchartsab
./fullcharts arbitrary > fullchartsq.out
cmpref fullchartsq.out fullchartsq
./fold abfull.txt > foldfull.out
cmpref foldfull.out foldfull
./meta > metaab.out
cmpref metaab.out metaab
./meta q > metaq.out
cmpref metaq.out metaq
python3 control.py > control.out
cmpref control.out control
./fullmatch 93 0 > folded0.txt 2> full0.log & P=$!
./fullmatch 187 93 > folded1.txt 2> full1.log & Q=$!
wait "$P"
wait "$Q"
cmpref folded0.txt full0
cmpref folded1.txt full1
python3 caps.py > caps.out
cmpref caps.out caps
./charts > hiddenab.out
cmpref hiddenab.out hiddenab
./qcharts > hiddenq.out
cmpref hiddenq.out hiddenq
./fold paley-charts.txt > foldhidden.out
cmpref foldhidden.out foldhidden
./abqfold 71 0 > hiddenfold0.txt 2> hidden0.log & P=$!
./abqfold 142 71 > hiddenfold1.txt 2> hidden1.log & Q=$!
wait "$P"
wait "$Q"
cmpref hiddenfold0.txt hidden0
cmpref hiddenfold1.txt hidden1
./typecounts 0 > typecounts.out
./typecounts 0 arbitrary >> typecounts.out
./typecounts 1 >> typecounts.out
./typecounts 1 arbitrary >> typecounts.out
cmpref typecounts.out typecounts
./orbitcount > orbitcount.out
cmpref orbitcount.out orbitcount
printf '%s\n' 'Alle Referenzen identisch; Dickson-Dreisterntest negativ, ein CAP geometrisch ausgeschlossen.'
