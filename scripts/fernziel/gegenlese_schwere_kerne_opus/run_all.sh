#!/bin/sh
# Gegenlese Nachtrag 332 (Opus): alle Pruefer, Vergleich mit ref/ (ohne Zeiten).
# Python-Standardbibliothek und C99-Compiler, keine Fremdbibliotheken, feste Seeds.
set -eu
cd "$(dirname "$0")"
base=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
cd "$tmp"
python3 "$base/p17_zert.py" > p17_zert.txt
diff -u "$base/ref/p17_zert.txt" p17_zert.txt
diff -u "$base/ref/normals17.txt" normals17.txt
"${CC:-cc}" -O2 -std=c99 -Wall -Wextra "$base/quadrik17.c" -o quadrik17
./quadrik17 < normals17.txt > quadrik17.txt
diff -u "$base/ref/quadrik17.txt" quadrik17.txt
python3 "$base/kern_eps.py" > kern_eps.txt
diff -u "$base/ref/kern_eps.txt" kern_eps.txt
python3 "$base/kh_lemma.py" > kh_lemma.txt
diff -u "$base/ref/kh_lemma.txt" kh_lemma.txt
python3 "$base/vierstrahl.py" > vierstrahl.txt
diff -u "$base/ref/vierstrahl.txt" vierstrahl.txt
python3 "$base/dreistrahl.py" > dreistrahl.txt
diff -u "$base/ref/dreistrahl.txt" dreistrahl.txt
echo "Alle 7 Referenzvergleiche OK."
