#!/bin/sh
# Lemma Z, Kernstruktur (Opus): alle Pruefer, Vergleich mit ref/ (Ausgaben ohne Zeiten).
# Python 3 (nur Standardbibliothek), gcc (nur C-Standardbibliothek). Laufzeit etwa 10 Minuten.
set -eu
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
gcc -O2 -o "$tmp/anneal" anneal.c -lm
gcc -O2 -o "$tmp/wsuche" wsuche.c -lm
python3 -c "
import random, kern
r = random.Random(7)
for p in (5, 7, 11, 13, 17):
    for _ in range(30):
        f = [r.randrange(p) for _ in range(p)]
        assert sorted(kern.zset_graph(f, p)) == sorted(kern.zset_proj(kern.graph_K(f, p), p))
print('Selbsttest zset_graph = zset_proj: 150 Zufallsgraphen bestanden')" > "$tmp/selbsttest.txt"
python3 klein_exhaustiv.py > "$tmp/klein_exhaustiv.txt"
python3 familien.py > "$tmp/familien.txt"
python3 halbkegel.py > "$tmp/halbkegel.txt"
python3 kegel_clique.py > "$tmp/kegel_clique.txt"
python3 pruefe_kandidaten.py "$tmp/anneal" 300000 6 > "$tmp/kandidaten.txt"
python3 wschicht.py "$tmp/wsuche" 200000 6 > "$tmp/wschicht.txt"
for f in selbsttest klein_exhaustiv familien halbkegel kegel_clique kandidaten wschicht; do
    diff -u "ref/$f.txt" "$tmp/$f.txt"
    echo "$f: Referenz bestaetigt"
done
echo "Alle sieben Referenzvergleiche bestanden."
